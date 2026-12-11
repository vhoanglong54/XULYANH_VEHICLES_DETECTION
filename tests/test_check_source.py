"""Kiểm tra bộ kiểm định metadata bằng dữ liệu giả nhỏ, không cần Vehicle-10."""

import json
from pathlib import Path

from scripts.check_source import SOURCE_CLASSES, inspect_source


def make_source(root: Path) -> None:
    for class_name in SOURCE_CLASSES:
        (root / class_name).mkdir(parents=True)

    (root / "motorcycle" / "one.jpg").write_bytes(b"image-placeholder")
    (root / "car" / "two.png").write_bytes(b"image-placeholder")
    (root / "train_meta.json").write_text(
        json.dumps({"path": ["motorcycle/one.jpg"], "label": [SOURCE_CLASSES.index("motorcycle")]}),
        encoding="utf-8",
    )
    (root / "valid_meta.json").write_text(
        json.dumps({"path": ["car/two.png"], "label": [SOURCE_CLASSES.index("car")]}),
        encoding="utf-8",
    )


def test_complete_source_has_no_structural_issue(tmp_path: Path) -> None:
    make_source(tmp_path)

    counts, issues = inspect_source(tmp_path)

    assert issues == []
    assert counts["metadata_total"] == 2
    assert counts["disk_total"] == 2
    assert counts["train:motorcycle"] == 1
    assert counts["valid:car"] == 1


def test_duplicate_across_splits_is_reported(tmp_path: Path) -> None:
    make_source(tmp_path)
    (tmp_path / "valid_meta.json").write_text(
        json.dumps({"path": ["motorcycle/one.jpg"], "label": [SOURCE_CLASSES.index("motorcycle")]}),
        encoding="utf-8",
    )

    _, issues = inspect_source(tmp_path)

    assert any("Path lặp trong metadata" in issue for issue in issues)
    assert any("Đĩa có nhưng metadata thiếu: car/two.png" in issue for issue in issues)


def test_missing_file_and_wrong_label_are_reported(tmp_path: Path) -> None:
    make_source(tmp_path)
    (tmp_path / "valid_meta.json").write_text(
        json.dumps({"path": ["car/missing.png"], "label": [SOURCE_CLASSES.index("truck")]}),
        encoding="utf-8",
    )

    _, issues = inspect_source(tmp_path)

    assert any("label không khớp thư mục" in issue for issue in issues)
    assert any("Metadata có nhưng đĩa thiếu: car/missing.png" in issue for issue in issues)
