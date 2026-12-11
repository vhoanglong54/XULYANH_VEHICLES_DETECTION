"""Create reproducible splits from reviewed Vehicle-10 decisions only."""

from __future__ import annotations

import csv
import hashlib
import io
import json
import math
import random
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath

from vehicle_classifier.labels import LABELS, by_name

SPLITS = ("train", "validation", "test")
NAMES = tuple(label.name for label in LABELS)
INVENTORY_FIELDS = (
    "path", "source_split", "original_label", "label", "group_id", "sha256",
    "decision", "reason", "reviewer", "review_reference", "review_status",
)
MANIFEST_FIELDS = (
    "path", "source", "source_split", "original_label", "label", "label_id",
    "group_id", "sha256", "split",
)


def digest(path: Path) -> str:
    result = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            result.update(chunk)
    return result.hexdigest()


def relative_path(raw: str, original_label: str) -> PurePosixPath:
    path = PurePosixPath(raw)
    if (not raw or "\\" in raw or ":" in raw or path.as_posix() != raw
            or path.is_absolute() or len(path.parts) != 2
            or ".." in path.parts or path.parts[0] != original_label
            or original_label not in NAMES):
        raise ValueError(f"Invalid source path: {raw!r}")
    return path


def source_records(root: Path) -> dict[str, tuple[str, str]]:
    records = {}
    for split in ("train", "valid"):
        data = json.loads((root / f"{split}_meta.json").read_text(encoding="utf-8"))
        if (not isinstance(data, dict) or not isinstance(data.get("path"), list)
                or not isinstance(data.get("label"), list)
                or len(data["path"]) != len(data["label"])):
            raise ValueError(f"Invalid source metadata: {split}")
        for raw, label_id in zip(data["path"], data["label"]):
            if not isinstance(raw, str):
                raise ValueError("Source path must be a string")
            name = raw.split("/", 1)[0]
            if name not in NAMES:
                continue
            relative_path(raw, name)
            if type(label_id) is not int or label_id != by_name(name).vehicle10_id:
                raise ValueError(f"Source label mismatch: {raw}")
            if raw in records:
                raise ValueError(f"Repeated source path: {raw}")
            records[raw] = (split, name)
    if not records:
        raise ValueError("No four-class candidates in source metadata")
    return records


def read_csv(path: Path, fields: tuple[str, ...]) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if (reader.fieldnames is None or len(set(reader.fieldnames)) != len(reader.fieldnames)
                or not set(fields).issubset(reader.fieldnames)):
            raise ValueError(f"Missing or repeated CSV columns: {path}")
        rows = list(reader)
    if any(None in row or any(row[field] is None for field in fields) for row in rows):
        raise ValueError(f"Malformed CSV row: {path}")
    return rows


def csv_bytes(rows: list[dict], fields: tuple[str, ...]) -> bytes:
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(sorted(rows, key=lambda row: row["path"]))
    return stream.getvalue().encode("utf-8")


def outside_source(root: Path, output: Path) -> None:
    root, output = root.resolve(), output.resolve()
    if output == root or root in output.parents:
        raise ValueError("Output must be outside the source dataset")


def prepare_inventory(root: Path, output: Path) -> int:
    """Metadata-only inventory; never infer or mark human approval."""
    outside_source(root, output)
    rows = []
    for path, (split, name) in sorted(source_records(root).items()):
        row = dict.fromkeys(INVENTORY_FIELDS, "")
        row.update(path=path, source_split=split, original_label=name,
                   label=name, decision="needs_review", review_status="pending")
        rows.append(row)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("xb") as stream:
        stream.write(csv_bytes(rows, INVENTORY_FIELDS))
    return len(rows)


def checked_file(root: Path, row: dict) -> str:
    relative = relative_path(row["path"], row["original_label"])
    path = root.joinpath(*relative.parts)
    if root.resolve() not in path.resolve().parents or not path.is_file():
        raise ValueError(f"Missing or outside-source file: {row['path']}")
    if not path.stat().st_size:
        raise ValueError(f"Empty file: {row['path']}")
    actual = digest(path)
    if row["sha256"] != actual:
        raise ValueError(f"SHA-256 changed or missing: {row['path']}")
    return actual


def reviewed_rows(root: Path, inventory: Path) -> list[dict]:
    metadata = source_records(root)
    rows = read_csv(inventory, INVENTORY_FIELDS)
    paths = [row["path"] for row in rows]
    if len(set(paths)) != len(paths) or set(paths) != set(metadata):
        raise ValueError("Inventory must cover each source candidate exactly once, including exclusions")
    accepted = []
    for row in rows:
        if (row["source_split"], row["original_label"]) != metadata[row["path"]]:
            raise ValueError(f"Source metadata mismatch: {row['path']}")
        if (row["review_status"] != "approved" or not row["reviewer"].strip()
                or not row["review_reference"].strip()):
            raise ValueError(f"Pending review or missing evidence: {row['path']}")
        if row["decision"] not in ("keep", "exclude", "relabel"):
            raise ValueError(f"Unresolved decision: {row['path']}")
        if row["decision"] in ("exclude", "relabel") and not row["reason"].strip():
            raise ValueError(f"Decision requires reason: {row['path']}")
        if row["decision"] == "exclude":
            continue
        label = by_name(row["label"])
        changed = label.name != row["original_label"]
        if changed != (row["decision"] == "relabel"):
            raise ValueError(f"Decision and label disagree: {row['path']}")
        if not row["group_id"].strip():
            raise ValueError(f"Missing reviewed group: {row['path']}")
        checked_file(root, row)
        accepted.append({
            key: row[key] for key in ("path", "source_split", "original_label", "label", "group_id", "sha256")
        } | {"source": "Vehicle-10", "label_id": label.id})
    by_hash = {}
    for row in accepted:
        identity = (row["group_id"], row["label"])
        previous = by_hash.setdefault(row["sha256"], identity)
        if previous != identity:
            raise ValueError("Identical bytes need the same reviewed group and final label")
    return accepted


def assign_splits(rows: list[dict], ratios: tuple[float, ...], seed: int) -> list[dict]:
    """Greedy class balancing on whole groups; reserve coverage of rare classes."""
    if (len(ratios) != 3 or any(not math.isfinite(x) or x <= 0 for x in ratios)
            or not math.isclose(sum(ratios), 1.0, abs_tol=1e-9, rel_tol=0)):
        raise ValueError("Three positive, finite split ratios must sum to 1")
    groups = defaultdict(list)
    for row in rows:
        groups[row["group_id"]].append(row)
    vectors = {group: Counter(row["label"] for row in values) for group, values in groups.items()}
    totals = Counter(row["label"] for row in rows)
    group_counts = Counter(name for counts in vectors.values() for name in counts)
    if any(group_counts[name] < 3 for name in NAMES):
        raise ValueError("Each class needs at least three independent reviewed groups")
    targets = {split: {name: totals[name] * ratio for name in NAMES}
               for split, ratio in zip(SPLITS, ratios)}
    # Retries only resolve coverage conflicts between mixed-label scene groups.
    for attempt in range(16):
        order = sorted(groups)
        random.Random(seed + attempt).shuffle(order)
        order.sort(key=lambda group: -len(groups[group]))
        counts = {split: Counter() for split in SPLITS}
        remaining = group_counts.copy()
        allocation = {}
        for group in order:
            vector = vectors[group]
            allowed = list(SPLITS)
            for name in vector:
                missing = [split for split in SPLITS if counts[split][name] == 0]
                if remaining[name] <= len(missing):
                    allowed = [split for split in allowed if split in missing]
            if not allowed:
                break
            def cost(split: str) -> float:
                return sum(((counts[split][name] + amount - targets[split][name]) ** 2
                            - (counts[split][name] - targets[split][name]) ** 2)
                           / targets[split][name] for name, amount in sorted(vector.items()))
            split = min(allowed, key=cost)
            allocation[group] = split
            counts[split].update(vector)
            remaining.subtract(vector.keys())
        else:
            if all(counts[split][name] for split in SPLITS for name in NAMES):
                return sorted([row | {"split": allocation[row["group_id"]]} for row in rows],
                              key=lambda row: row["path"])
    raise ValueError("Could not cover all four classes in every split; review group structure/ratios")


def validate_rows(root: Path, rows: list[dict]) -> dict:
    metadata = source_records(root)
    paths, groups, hashes = set(), {}, {}
    counts = {split: Counter() for split in SPLITS}
    for row in rows:
        if row["path"] in paths:
            raise ValueError(f"Repeated manifest path: {row['path']}")
        paths.add(row["path"])
        if metadata.get(row["path"]) != (row["source_split"], row["original_label"]):
            raise ValueError(f"Source metadata mismatch: {row['path']}")
        label = by_name(row["label"])
        if row["source"] != "Vehicle-10" or str(row["label_id"]) != str(label.id):
            raise ValueError(f"Source/label ID mismatch: {row['path']}")
        split = row["split"]
        if split not in SPLITS or not row["group_id"].strip():
            raise ValueError(f"Invalid split/group: {row['path']}")
        if groups.setdefault(row["group_id"], split) != split:
            raise ValueError("Group leakage between splits")
        actual = checked_file(root, row)
        if hashes.setdefault(actual, (split, label.id)) != (split, label.id):
            raise ValueError("Identical bytes leak across splits or disagree on label")
        counts[split][label.name] += 1
    if any(counts[split][name] == 0 for split in SPLITS for name in NAMES):
        raise ValueError("Each split must contain all four classes")
    return {split: {name: counts[split][name] for name in NAMES} for split in SPLITS}


def build_manifest(root: Path, inventory: Path, out: Path,
                   ratios: tuple[float, ...] = (0.70, 0.15, 0.15), seed: int = 2026) -> dict:
    outside_source(root, out)
    if out.exists():
        raise ValueError("Output already exists; use a new directory to preserve the locked split")
    inventory_hash = digest(inventory)
    accepted = reviewed_rows(root, inventory)
    if digest(inventory) != inventory_hash:
        raise ValueError("Inventory changed during validation")
    rows = assign_splits(accepted, ratios, seed)
    counts = validate_rows(root, rows)
    content = csv_bytes(rows, MANIFEST_FIELDS)
    test_content = csv_bytes([row for row in rows if row["split"] == "test"], MANIFEST_FIELDS)
    summary = {
        "schema_version": 1, "seed": seed, "target_ratios": dict(zip(SPLITS, ratios)),
        "actual_ratios": {split: sum(counts[split].values()) / len(rows) for split in SPLITS},
        "class_counts": counts, "accepted": len(rows), "groups": len({row['group_id'] for row in rows}),
        "inventory_sha256": inventory_hash, "manifest_sha256": hashlib.sha256(content).hexdigest(),
        "test_manifest_sha256": hashlib.sha256(test_content).hexdigest(),
        "label_mapping": {label.name: label.id for label in LABELS},
    }
    out.mkdir(parents=True, exist_ok=False)
    (out / "manifest.csv").write_bytes(content)
    (out / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return summary


def validate_manifest(root: Path, directory: Path) -> dict:
    summary = json.loads((directory / "summary.json").read_text(encoding="utf-8"))
    manifest = directory / "manifest.csv"
    if digest(manifest) != summary["manifest_sha256"]:
        raise ValueError("Locked manifest checksum changed")
    rows = read_csv(manifest, MANIFEST_FIELDS)
    counts = validate_rows(root, rows)
    actual_ratios = {split: sum(counts[split].values()) / len(rows) for split in SPLITS}
    if summary["actual_ratios"] != actual_ratios:
        raise ValueError("Reported actual split ratios do not match manifest")
    test_content = csv_bytes([row for row in rows if row["split"] == "test"], MANIFEST_FIELDS)
    if (summary["schema_version"] != 1 or counts != summary["class_counts"]
            or len(rows) != summary["accepted"]
            or len({row["group_id"] for row in rows}) != summary["groups"]
            or hashlib.sha256(test_content).hexdigest() != summary["test_manifest_sha256"]
            or summary["label_mapping"] != {label.name: label.id for label in LABELS}):
        raise ValueError("Locked summary/test checksum does not match manifest")
    return summary
