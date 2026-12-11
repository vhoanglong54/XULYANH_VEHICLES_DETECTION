"""Kiểm tra cấu trúc Vehicle-10 mà không đọc toàn bộ nội dung ảnh."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path, PurePosixPath


# ID gốc trong metadata Vehicle-10, không phải ID bốn nhãn của đồ án.
SOURCE_CLASSES = (
    "bicycle",
    "boat",
    "bus",
    "car",
    "helicopter",
    "minibus",
    "motorcycle",
    "taxi",
    "train",
    "truck",
)
TARGET_CLASSES = ("motorcycle", "car", "truck", "bus")
IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png"}


def inspect_source(root: Path) -> tuple[Counter[str], list[str]]:
    counts: Counter[str] = Counter()
    issues: list[str] = []
    metadata_paths: set[str] = set()

    for split in ("train", "valid"):
        metadata_file = root / f"{split}_meta.json"
        if not metadata_file.is_file():
            issues.append(f"Thiếu metadata: {metadata_file}")
            continue

        try:
            metadata = json.loads(metadata_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            issues.append(f"Không đọc được {metadata_file}: {exc}")
            continue

        paths = metadata.get("path") if isinstance(metadata, dict) else None
        labels = metadata.get("label") if isinstance(metadata, dict) else None
        if not isinstance(paths, list) or not isinstance(labels, list):
            issues.append(f"{metadata_file}: cần hai danh sách 'path' và 'label'")
            continue
        if len(paths) != len(labels):
            issues.append(f"{metadata_file}: số path và label khác nhau")
            continue

        for index, (raw_path, label_id) in enumerate(zip(paths, labels)):
            if not isinstance(raw_path, str):
                issues.append(f"{metadata_file} mục {index}: path không phải chuỗi")
                continue
            relative = PurePosixPath(raw_path)
            parts = relative.parts
            if (
                relative.is_absolute()
                or len(parts) != 2
                or parts[0] not in SOURCE_CLASSES
                or any(part in (".", "..") for part in parts)
            ):
                issues.append(f"{metadata_file} mục {index}: path không hợp lệ {raw_path!r}")
                continue
            if relative.suffix.lower() not in IMAGE_SUFFIXES:
                issues.append(f"{metadata_file} mục {index}: định dạng ngoài JPG/PNG")
            if type(label_id) is not int or label_id != SOURCE_CLASSES.index(parts[0]):
                issues.append(f"{metadata_file} mục {index}: label không khớp thư mục")
            if raw_path in metadata_paths:
                issues.append(f"Path lặp trong metadata: {raw_path}")
            metadata_paths.add(raw_path)
            counts[f"{split}:{parts[0]}"] += 1

    disk_paths: set[str] = set()
    for class_name in SOURCE_CLASSES:
        class_dir = root / class_name
        if not class_dir.is_dir():
            issues.append(f"Thiếu thư mục lớp: {class_dir}")
            continue
        for file in class_dir.rglob("*"):
            if not file.is_file():
                continue
            relative = file.relative_to(root).as_posix()
            disk_paths.add(relative)
            if file.stat().st_size == 0:
                issues.append(f"File rỗng: {relative}")
            if len(PurePosixPath(relative).parts) != 2:
                issues.append(f"File nằm sai cấp thư mục: {relative}")

    for relative in sorted(metadata_paths - disk_paths):
        issues.append(f"Metadata có nhưng đĩa thiếu: {relative}")
    for relative in sorted(disk_paths - metadata_paths):
        issues.append(f"Đĩa có nhưng metadata thiếu: {relative}")

    counts["metadata_total"] = len(metadata_paths)
    counts["disk_total"] = len(disk_paths)
    return counts, issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path("Vehicle-10/vehicle-10"),
        help="Thư mục chứa 10 lớp và hai file metadata",
    )
    args = parser.parse_args()
    root = args.root.resolve()
    if not root.is_dir():
        parser.error(f"Không tìm thấy thư mục dữ liệu: {root}")

    counts, issues = inspect_source(root)
    print(f"Nguồn: {root}")
    print(f"Metadata: {counts['metadata_total']:,} ảnh; trên đĩa: {counts['disk_total']:,} ảnh")
    print("Bốn lớp ứng viên của đề tài:")
    for class_name in TARGET_CLASSES:
        train = counts[f"train:{class_name}"]
        valid = counts[f"valid:{class_name}"]
        print(f"  {class_name:11s} train={train:5d} valid={valid:5d} tổng={train + valid:5d}")
    print(f"Vấn đề cấu trúc: {len(issues)}")
    for issue in issues[:20]:
        print(f"  - {issue}")
    if len(issues) > 20:
        print(f"  ... còn {len(issues) - 20} vấn đề")
    print("Lưu ý: chưa kiểm tra byte ảnh, nhãn ngữ nghĩa hoặc ảnh gần trùng.")
    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
