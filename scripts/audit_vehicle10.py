"""Giải mã bốn lớp ứng viên Vehicle-10 và xuất thống kê tái tạo được."""

from __future__ import annotations

import argparse
import csv
import json
import warnings
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

from PIL import Image, UnidentifiedImageError


# ID ở metadata nguồn, chưa phải ID nhãn của đồ án.
SOURCE_CLASSES = (
    "bicycle", "boat", "bus", "car", "helicopter", "minibus",
    "motorcycle", "taxi", "train", "truck",
)
TARGET_CLASSES = ("motorcycle", "car", "truck", "bus")
EXPECTED_FORMAT = {".jpg": "JPEG", ".jpeg": "JPEG", ".png": "PNG"}


@dataclass(frozen=True)
class Candidate:
    split: str
    class_name: str
    path: str
    label_id: int


@dataclass(frozen=True)
class Problem:
    split: str
    class_name: str
    path: str
    reason: str
    detail: str


def load_candidates(root: Path) -> list[Candidate]:
    """Đọc metadata nguồn; lỗi schema làm dừng kiểm định thay vì bỏ sót ảnh."""
    candidates: list[Candidate] = []
    for split in ("train", "valid"):
        metadata_file = root / f"{split}_meta.json"
        data = json.loads(metadata_file.read_text(encoding="utf-8"))
        if (
            not isinstance(data, dict)
            or not isinstance(data.get("path"), list)
            or not isinstance(data.get("label"), list)
            or len(data["path"]) != len(data["label"])
        ):
            raise ValueError(f"Metadata không hợp lệ: {metadata_file}")
        for index, (raw_path, label_id) in enumerate(zip(data["path"], data["label"])):
            if not isinstance(raw_path, str):
                raise ValueError(f"Path không phải chuỗi: {metadata_file}, dòng {index}")
            parts = PurePosixPath(raw_path).parts
            if not parts:
                raise ValueError(f"Path không hợp lệ: {metadata_file}, dòng {index}: {raw_path!r}")
            class_name = parts[0]
            if class_name in TARGET_CLASSES:
                candidates.append(Candidate(split, class_name, raw_path, label_id))
    if not candidates:
        raise ValueError("Không có ảnh ứng viên thuộc bốn lớp trong metadata nguồn")
    return candidates


def audit(root: Path, min_side: int = 32) -> tuple[dict, list[Problem], list[dict]]:
    """Đọc toàn bộ pixel; không sửa ảnh hoặc metadata nguồn."""
    if min_side < 1:
        raise ValueError("min_side phải >= 1")
    root = root.resolve()
    candidates = load_candidates(root)
    counts = {name: Counter() for name in TARGET_CLASSES}
    formats = {name: Counter() for name in TARGET_CLASSES}
    sizes: dict[tuple[str, int, int], int] = defaultdict(int)
    problems: list[Problem] = []
    seen: set[str] = set()

    for item in candidates:
        count = counts[item.class_name]
        count["candidates"] += 1
        count[f"source_{item.split}"] += 1
        relative = PurePosixPath(item.path)
        parts = relative.parts
        if (
            relative.is_absolute()
            or relative.as_posix() != item.path
            or "\\" in item.path or ":" in item.path
            or len(parts) != 2
            or parts[0] != item.class_name
            or any(part in (".", "..") for part in parts)
            or relative.suffix.lower() not in EXPECTED_FORMAT
            or type(item.label_id) is not int
            or item.label_id != SOURCE_CLASSES.index(item.class_name)
        ):
            problems.append(Problem(item.split, item.class_name, item.path,
                                    "invalid_metadata", "Path, phần mở rộng hoặc ID nhãn không hợp lệ"))
            continue
        if item.path in seen:
            problems.append(Problem(item.split, item.class_name, item.path,
                                    "duplicate_path", "Path xuất hiện nhiều lần trong metadata"))
            continue
        seen.add(item.path)
        path = root.joinpath(*parts)
        if not path.is_file():
            problems.append(Problem(item.split, item.class_name, item.path,
                                    "missing_file", "Không tìm thấy file"))
            continue
        if root not in path.resolve().parents:
            problems.append(Problem(item.split, item.class_name, item.path,
                                    "outside_root", "Symlink dẫn ra ngoài thư mục dữ liệu"))
            continue
        try:
            if path.stat().st_size == 0:
                problems.append(Problem(item.split, item.class_name, item.path,
                                        "empty_file", "File 0 byte"))
                continue
            count["nonempty"] += 1
            with warnings.catch_warnings():
                warnings.simplefilter("error", Image.DecompressionBombWarning)
                with Image.open(path) as image:
                    image.load()
                    image_format = image.format or "UNKNOWN"
                    width, height = image.size
        except (OSError, ValueError, UnidentifiedImageError,
                Image.DecompressionBombWarning, Image.DecompressionBombError) as exc:
            problems.append(Problem(item.split, item.class_name, item.path,
                                    "decode_error", f"{type(exc).__name__}: {exc}"))
            continue
        count["decoded"] += 1
        formats[item.class_name][image_format] += 1
        sizes[item.class_name, width, height] += 1
        format_ok = image_format == EXPECTED_FORMAT[relative.suffix.lower()]
        size_ok = min(width, height) >= min_side
        if format_ok:
            count["format_ok"] += 1
        else:
            problems.append(Problem(item.split, item.class_name, item.path,
                                    "format_mismatch", f"Định dạng thật: {image_format}"))
        if not size_ok:
            problems.append(Problem(item.split, item.class_name, item.path,
                                    "too_small", f"{width}x{height}; ngưỡng {min_side}px mỗi cạnh"))
        if format_ok and size_ok:
            count["accepted"] += 1

    summary = {
        "source": "Vehicle-10 train_meta.json + valid_meta.json",
        "scope": list(TARGET_CLASSES),
        "method": "Pillow Image.open + load toàn bộ pixel; kích thước gốc, chưa xoay EXIF",
        "min_side": min_side,
        "classes": {
            name: {
                **{key: counts[name][key] for key in (
                    "candidates", "source_train", "source_valid", "nonempty",
                    "decoded", "format_ok", "accepted")},
                "formats": dict(sorted(formats[name].items())),
            }
            for name in TARGET_CLASSES
        },
        "totals": {
            key: sum(counts[name][key] for name in TARGET_CLASSES)
            for key in ("candidates", "nonempty", "decoded", "format_ok", "accepted")
        },
        "problem_counts": dict(sorted(Counter(p.reason for p in problems).items())),
    }
    dimensions = [
        {"class": name, "width": width, "height": height, "count": count}
        for (name, width, height), count in sorted(sizes.items())
    ]
    return summary, problems, dimensions


def write_results(out: Path, summary: dict, problems: list[Problem], dimensions: list[dict]) -> None:
    out.mkdir(parents=True, exist_ok=True)
    (out / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    with (out / "issues.csv").open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(("split", "class", "path", "reason", "detail"))
        for p in problems:
            writer.writerow((p.split, p.class_name, p.path, p.reason, p.detail))
    with (out / "dimensions.csv").open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=("class", "width", "height", "count"))
        writer.writeheader()
        writer.writerows(dimensions)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("Vehicle-10/vehicle-10"))
    parser.add_argument("--out", type=Path, default=Path("runs/data-audit"))
    parser.add_argument("--min-side", type=int, default=32)
    args = parser.parse_args()
    root, out = args.root.resolve(), args.out.resolve()
    if not root.is_dir():
        parser.error(f"Không tìm thấy thư mục dữ liệu: {root}")
    if out == root or root in out.parents:
        parser.error("Thư mục kết quả phải nằm ngoài dữ liệu nguồn")
    try:
        summary, problems, dimensions = audit(root, args.min_side)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
    write_results(out, summary, problems, dimensions)
    print(json.dumps({"totals": summary["totals"],
                      "problem_counts": summary["problem_counts"],
                      "output": str(out)}, ensure_ascii=False, indent=2))
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
