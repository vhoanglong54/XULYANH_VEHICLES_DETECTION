"""Exercise review gates, deterministic splitting and actual leakage failures."""

import csv
import json
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

import pytest
from PIL import Image

from vehicle_classifier.data.manifest import (
    INVENTORY_FIELDS, MANIFEST_FIELDS, NAMES, SPLITS, assign_splits, build_manifest,
    csv_bytes, digest, prepare_inventory, read_csv, validate_manifest, validate_rows,
)
from vehicle_classifier.labels import LABELS


def fixture(tmp_path: Path, per_class: int = 12):
    root = tmp_path / "source"
    root.mkdir()
    rows = []
    metadata = {split: {"path": [], "label": []} for split in ("train", "valid")}
    for label in LABELS:
        (root / label.name).mkdir()
        for index in range(per_class):
            path = f"{label.name}/{index:03}.png"
            Image.new("RGB", (40, 40), (label.id * 50, index * 10, 123)).save(root / path)
            split = "valid" if index % 4 == 0 else "train"
            metadata[split]["path"].append(path)
            metadata[split]["label"].append(label.vehicle10_id)
            rows.append(dict(path=path, source_split=split, original_label=label.name,
                             label=label.name, group_id=f"{label.name}-{index}",
                             sha256=digest(root / path), decision="keep", reason="",
                             reviewer="fixture-reviewer", review_reference="fixture-only",
                             review_status="approved"))
    for split, values in metadata.items():
        (root / f"{split}_meta.json").write_text(json.dumps(values), encoding="utf-8")
    inventory = tmp_path / "inventory.csv"
    inventory.write_bytes(csv_bytes(rows, INVENTORY_FIELDS))
    return root, inventory, rows


def test_build_keeps_byte_duplicates_and_mixed_label_scenes_together(tmp_path):
    root, inventory, rows = fixture(tmp_path)
    (root / rows[1]["path"]).write_bytes((root / rows[0]["path"]).read_bytes())
    rows[1].update(sha256=rows[0]["sha256"], group_id=rows[0]["group_id"])
    for index in (2, 14, 26, 38):
        rows[index]["group_id"] = "shared-scene"
    inventory.write_bytes(csv_bytes(rows, INVENTORY_FIELDS))
    before = {row["path"]: digest(root / row["path"]) for row in rows}
    out = tmp_path / "v1"
    summary = build_manifest(root, inventory, out)
    assert validate_manifest(root, out) == summary
    manifest = read_csv(out / "manifest.csv", MANIFEST_FIELDS)
    for group in (rows[0]["group_id"], "shared-scene"):
        assert len({row["split"] for row in manifest if row["group_id"] == group}) == 1
    assert summary["accepted"] == 48
    assert all(summary["class_counts"][split][name] > 0 for split in SPLITS for name in NAMES)
    assert before == {row["path"]: digest(root / row["path"]) for row in rows}
    # Input order does not affect assignments or the frozen test membership.
    with inventory.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=INVENTORY_FIELDS)
        writer.writeheader()
        writer.writerows(reversed(rows))
    second = build_manifest(root, inventory, tmp_path / "v2")
    assert (out / "manifest.csv").read_bytes() == (tmp_path / "v2/manifest.csv").read_bytes()
    assert summary["test_manifest_sha256"] == second["test_manifest_sha256"]


def test_small_dataset_still_has_four_classes_per_split(tmp_path):
    root, inventory, _ = fixture(tmp_path, per_class=3)
    summary = build_manifest(root, inventory, tmp_path / "out")
    assert all(value == 1 for counts in summary["class_counts"].values() for value in counts.values())


def test_stratification_reaches_target_for_independent_equal_groups():
    rows = [{"path": f"{name}/{index}", "label": name, "group_id": f"{name}/{index}"}
            for name in NAMES for index in range(100)]
    result = assign_splits(rows, (0.7, 0.15, 0.15), 2026)
    counts = Counter((row["label"], row["split"]) for row in result)
    assert all(counts[name, split] == expected for name in NAMES
               for split, expected in zip(SPLITS, (70, 15, 15)))


@pytest.mark.parametrize("changes,match", [
    ({"review_status": "pending"}, "Pending review"),
    ({"reviewer": ""}, "Pending review"),
    ({"review_reference": ""}, "Pending review"),
    ({"decision": "needs_review"}, "Unresolved decision"),
    ({"decision": "exclude"}, "requires reason"),
    ({"label": "taxi"}, "Nhãn ngoài"),
    ({"label": "car"}, "Decision and label"),
    ({"group_id": ""}, "Missing reviewed group"),
    ({"sha256": "0" * 64}, "SHA-256 changed"),
])
def test_build_rejects_unreviewed_or_inconsistent_inventory(tmp_path, changes, match):
    root, inventory, rows = fixture(tmp_path)
    rows[0].update(changes)
    inventory.write_bytes(csv_bytes(rows, INVENTORY_FIELDS))
    out = tmp_path / "must-not-exist"
    with pytest.raises(ValueError, match=match):
        build_manifest(root, inventory, out)
    assert not out.exists()


def test_exclusions_and_relabels_keep_original_provenance(tmp_path):
    root, inventory, rows = fixture(tmp_path)
    rows[0].update(decision="exclude", reason="fixture unrecognizable vehicle")
    rows[1].update(decision="relabel", label="car", reason="fixture corrected class")
    inventory.write_bytes(csv_bytes(rows, INVENTORY_FIELDS))
    summary = build_manifest(root, inventory, tmp_path / "out")
    manifest = read_csv(tmp_path / "out/manifest.csv", MANIFEST_FIELDS)
    assert summary["accepted"] == 47
    assert rows[0]["path"] not in {row["path"] for row in manifest}
    corrected = next(row for row in manifest if row["path"] == rows[1]["path"])
    assert (corrected["original_label"], corrected["label"], corrected["label_id"]) == ("motorcycle", "car", "1")


def test_inventory_cannot_omit_candidates_or_duplicate_rows(tmp_path):
    root, inventory, rows = fixture(tmp_path)
    for invalid in (rows[1:], rows + [rows[0]]):
        inventory.write_bytes(csv_bytes(invalid, INVENTORY_FIELDS))
        with pytest.raises(ValueError, match="exactly once"):
            build_manifest(root, inventory, tmp_path / "out")


def test_identical_bytes_in_different_groups_are_rejected(tmp_path):
    root, inventory, rows = fixture(tmp_path)
    (root / rows[1]["path"]).write_bytes((root / rows[0]["path"]).read_bytes())
    rows[1]["sha256"] = rows[0]["sha256"]
    inventory.write_bytes(csv_bytes(rows, INVENTORY_FIELDS))
    with pytest.raises(ValueError, match="Identical bytes"):
        build_manifest(root, inventory, tmp_path / "out")


def test_validator_detects_group_leakage_and_changed_source(tmp_path):
    root, inventory, rows = fixture(tmp_path)
    rows[1]["group_id"] = rows[0]["group_id"]
    inventory.write_bytes(csv_bytes(rows, INVENTORY_FIELDS))
    out = tmp_path / "out"
    build_manifest(root, inventory, out)
    manifest = read_csv(out / "manifest.csv", MANIFEST_FIELDS)
    members = [row for row in manifest if row["group_id"] == rows[0]["group_id"]]
    members[0]["split"] = next(split for split in SPLITS if split != members[1]["split"])
    with pytest.raises(ValueError, match="Group leakage"):
        validate_rows(root, manifest)
    (root / rows[0]["path"]).write_bytes(b"changed source")
    with pytest.raises(ValueError, match="SHA-256 changed"):
        validate_manifest(root, out)


def test_locked_manifest_and_existing_output_are_protected(tmp_path):
    root, inventory, _ = fixture(tmp_path)
    out = tmp_path / "out"
    build_manifest(root, inventory, out)
    with pytest.raises(ValueError, match="already exists"):
        build_manifest(root, inventory, out)
    with (out / "manifest.csv").open("ab") as stream:
        stream.write(b"\n")
    with pytest.raises(ValueError, match="checksum changed"):
        validate_manifest(root, out)
    with pytest.raises(ValueError, match="outside the source"):
        build_manifest(root, inventory, root / "results")


def test_validator_checks_reported_actual_ratios(tmp_path):
    root, inventory, _ = fixture(tmp_path)
    out = tmp_path / "out"
    build_manifest(root, inventory, out)
    summary_path = out / "summary.json"
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    summary["actual_ratios"] = {"train": 0.98, "validation": 0.01, "test": 0.01}
    summary_path.write_text(json.dumps(summary), encoding="utf-8")
    with pytest.raises(ValueError, match="ratios"):
        validate_manifest(root, out)


def test_validator_detects_byte_leakage_even_if_group_id_is_changed(tmp_path):
    root, inventory, rows = fixture(tmp_path)
    (root / rows[1]["path"]).write_bytes((root / rows[0]["path"]).read_bytes())
    rows[1].update(sha256=rows[0]["sha256"], group_id=rows[0]["group_id"])
    inventory.write_bytes(csv_bytes(rows, INVENTORY_FIELDS))
    out = tmp_path / "out"
    build_manifest(root, inventory, out)
    manifest = read_csv(out / "manifest.csv", MANIFEST_FIELDS)
    members = [row for row in manifest if row["group_id"] == rows[0]["group_id"]]
    members[0]["group_id"] = "wrongly-separated"
    members[0]["split"] = next(split for split in SPLITS if split != members[1]["split"])
    with pytest.raises(ValueError, match="Identical bytes leak"):
        validate_rows(root, manifest)


def test_missing_retained_image_cannot_enter_manifest(tmp_path):
    root, inventory, rows = fixture(tmp_path)
    (root / rows[0]["path"]).unlink()
    with pytest.raises(ValueError, match="Missing or outside-source"):
        build_manifest(root, inventory, tmp_path / "out")


def test_noncanonical_metadata_path_is_rejected_before_prepare(tmp_path):
    root, _, _ = fixture(tmp_path)
    metadata_path = root / "train_meta.json"
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    metadata["path"][0] = "motorcycle/../outside.png"
    metadata_path.write_text(json.dumps(metadata), encoding="utf-8")
    with pytest.raises(ValueError, match="Invalid source path"):
        prepare_inventory(root, tmp_path / "must-not-exist.csv")
    assert not (tmp_path / "must-not-exist.csv").exists()


def test_prepare_is_pending_and_does_not_overwrite_decisions(tmp_path):
    root, _, _ = fixture(tmp_path)
    out = tmp_path / "pending.csv"
    assert prepare_inventory(root, out) == 48
    pending = read_csv(out, INVENTORY_FIELDS)
    assert all(row["review_status"] == "pending" and row["reviewer"] == ""
               and row["sha256"] == "" for row in pending)
    with pytest.raises(ValueError, match="Pending review"):
        build_manifest(root, out, tmp_path / "must-not-exist")
    with pytest.raises(FileExistsError):
        prepare_inventory(root, out)


@pytest.mark.parametrize("ratios", [(0.8, 0.15, 0.15), (1, 0, 0), (float('nan'), 0.15, 0.15)])
def test_invalid_ratios_are_rejected(tmp_path, ratios):
    root, inventory, _ = fixture(tmp_path)
    with pytest.raises(ValueError, match="split ratios"):
        build_manifest(root, inventory, tmp_path / "out", ratios=ratios)


def test_too_few_independent_groups_is_an_error(tmp_path):
    root, inventory, _ = fixture(tmp_path, per_class=2)
    with pytest.raises(ValueError, match="three independent"):
        build_manifest(root, inventory, tmp_path / "out")


def test_cli_pending_inventory_cannot_generate_a_training_split(tmp_path):
    root, _, _ = fixture(tmp_path)
    pending = tmp_path / "pending.csv"
    env = os.environ | {"PYTHONPATH": str(Path(__file__).resolve().parents[1] / "src")}
    command = [sys.executable, "-m", "scripts.build_manifest"]
    prepared = subprocess.run(command + ["prepare", "--root", str(root), "--out", str(pending)],
                              env=env, capture_output=True, text=True)
    assert prepared.returncode == 0, prepared.stderr
    failed = subprocess.run(command + ["build", "--root", str(root), "--inventory", str(pending),
                                      "--out", str(tmp_path / "blocked")],
                            env=env, capture_output=True, text=True)
    assert failed.returncode == 2
    assert "Pending review" in failed.stderr
    assert not (tmp_path / "blocked").exists()
