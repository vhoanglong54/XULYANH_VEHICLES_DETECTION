"""Xuất ảnh minh chứng theo path/hash đã ghi, không thay đổi dữ liệu nguồn."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import shutil
from pathlib import Path, PurePosixPath

from vehicle_classifier.labels import LABELS, by_id


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def source_metadata(root: Path) -> dict[str, tuple[str, int]]:
    records: dict[str, tuple[str, int]] = {}
    for split in ("train", "valid"):
        metadata = json.loads((root / f"{split}_meta.json").read_text(encoding="utf-8"))
        paths, labels = metadata["path"], metadata["label"]
        if len(paths) != len(labels):
            raise ValueError(f"Metadata {split} có số path và label khác nhau")
        for path, label_id in zip(paths, labels):
            if path in records:
                raise ValueError(f"Path lặp trong metadata nguồn: {path}")
            records[path] = (split, label_id)
    return records


def export_examples(root: Path, manifest: Path, out: Path) -> list[Path]:
    root, out = root.resolve(), out.resolve()
    if out == root or root in out.parents:
        raise ValueError("Thư mục xuất phải nằm ngoài dữ liệu nguồn")
    with manifest.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        required = {"label_id", "class", "source_split", "path", "sha256"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("Bảng minh chứng thiếu cột bắt buộc")
        rows = list(reader)
    if len(rows) != len(LABELS):
        raise ValueError("Cần đúng một ảnh cho mỗi nhãn")

    metadata = source_metadata(root)
    planned: list[tuple[Path, Path, str]] = []
    seen_ids: set[int] = set()
    for row in rows:
        try:
            label = by_id(int(row["label_id"]))
        except (TypeError, ValueError) as exc:
            raise ValueError(f"ID nhãn không hợp lệ: {row['label_id']!r}") from exc
        if label.id in seen_ids or row["class"] != label.name:
            raise ValueError("Nhãn trùng hoặc class không khớp ID")
        seen_ids.add(label.id)
        relative = PurePosixPath(row["path"])
        if relative.is_absolute() or len(relative.parts) != 2 or relative.parts[0] != label.name or ".." in relative.parts:
            raise ValueError(f"Path ảnh không hợp lệ: {row['path']!r}")
        source = root.joinpath(*relative.parts)
        if root not in source.resolve().parents or not source.is_file():
            raise ValueError(f"Ảnh không nằm trong nguồn: {row['path']!r}")
        if metadata.get(row["path"]) != (row["source_split"], label.vehicle10_id):
            raise ValueError(f"Path/split/nhãn nguồn không khớp metadata: {row['path']!r}")
        expected_hash = row["sha256"].lower()
        if len(expected_hash) != 64 or any(c not in "0123456789abcdef" for c in expected_hash):
            raise ValueError(f"SHA-256 không hợp lệ: {row['path']!r}")
        if sha256(source) != expected_hash:
            raise ValueError(f"Ảnh đã thay đổi so với bảng minh chứng: {row['path']!r}")
        destination = out / f"{label.id}_{label.name}{relative.suffix.lower()}"
        if destination.exists() and sha256(destination) != expected_hash:
            raise ValueError(f"File đích tồn tại với nội dung khác: {destination}")
        planned.append((source, destination, expected_hash))

    if seen_ids != {label.id for label in LABELS}:
        raise ValueError("Thiếu lớp trong bảng minh chứng")
    out.mkdir(parents=True, exist_ok=True)
    for source, destination, expected_hash in planned:
        shutil.copy2(source, destination)
        if sha256(destination) != expected_hash:
            raise OSError(f"File xuất không khớp SHA-256: {destination}")
    return [destination for _, destination, _ in planned]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("Vehicle-10/vehicle-10"))
    parser.add_argument("--manifest", type=Path, default=Path("docs/vehicle_examples.csv"))
    parser.add_argument("--out", type=Path, default=Path("runs/issue5-examples"))
    args = parser.parse_args()
    try:
        files = export_examples(args.root, args.manifest, args.out)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
    for file in files:
        print(file)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
