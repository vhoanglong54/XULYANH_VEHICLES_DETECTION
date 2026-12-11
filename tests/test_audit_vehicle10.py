"""Kiểm tra giải mã ảnh thật bằng fixture nhỏ, không cần Vehicle-10."""

import json
from pathlib import Path

import pytest
from PIL import Image

from scripts.audit_vehicle10 import SOURCE_CLASSES, audit, write_results


def make_fixture(root: Path) -> None:
    for name in ("motorcycle", "car", "truck", "bus", "taxi"):
        (root / name).mkdir()
    Image.new("RGB", (40, 50), "red").save(root / "motorcycle" / "good.jpg")
    Image.new("RGB", (16, 40), "blue").save(root / "car" / "small.png")
    (root / "truck" / "broken.jpg").write_bytes(b"not an image")
    Image.new("RGB", (40, 40), "green").save(root / "bus" / "png_in_jpg.jpg", format="PNG")
    Image.new("RGB", (50, 50), "white").save(root / "taxi" / "ignored.jpg")
    train = ["motorcycle/good.jpg", "car/small.png", "truck/broken.jpg", "taxi/ignored.jpg"]
    valid = ["bus/missing.jpg", "bus/png_in_jpg.jpg"]
    for split, paths in (("train", train), ("valid", valid)):
        (root / f"{split}_meta.json").write_text(json.dumps({
            "path": paths,
            "label": [SOURCE_CLASSES.index(path.split("/")[0]) for path in paths],
        }), encoding="utf-8")


def test_audit_decodes_only_four_classes_and_reports_filters(tmp_path: Path) -> None:
    make_fixture(tmp_path)

    summary, problems, dimensions = audit(tmp_path, min_side=32)

    assert summary["totals"] == {
        "candidates": 5, "nonempty": 4, "decoded": 3, "format_ok": 2, "accepted": 1,
    }
    assert summary["problem_counts"] == {
        "decode_error": 1, "format_mismatch": 1, "missing_file": 1, "too_small": 1,
    }
    assert {(p.path, p.reason) for p in problems} == {
        ("car/small.png", "too_small"),
        ("truck/broken.jpg", "decode_error"),
        ("bus/missing.jpg", "missing_file"),
        ("bus/png_in_jpg.jpg", "format_mismatch"),
    }
    assert {row["class"] for row in dimensions} == {"motorcycle", "car", "bus"}

    out = tmp_path / "results"
    write_results(out, summary, problems, dimensions)
    assert json.loads((out / "summary.json").read_text(encoding="utf-8"))["totals"] == summary["totals"]
    assert "truck/broken.jpg" in (out / "issues.csv").read_text(encoding="utf-8-sig")
    assert "motorcycle,40,50,1" in (out / "dimensions.csv").read_text(encoding="utf-8-sig")


def test_bad_label_and_duplicate_path_are_not_decoded_twice(tmp_path: Path) -> None:
    make_fixture(tmp_path)
    metadata = json.loads((tmp_path / "valid_meta.json").read_text(encoding="utf-8"))
    metadata["path"].extend(["motorcycle/good.jpg", "motorcycle/good.jpg"])
    metadata["label"].extend([SOURCE_CLASSES.index("truck"), SOURCE_CLASSES.index("motorcycle")])
    (tmp_path / "valid_meta.json").write_text(json.dumps(metadata), encoding="utf-8")

    summary, problems, _ = audit(tmp_path)

    assert summary["classes"]["motorcycle"]["candidates"] == 3
    assert summary["classes"]["motorcycle"]["decoded"] == 1
    assert {(p.path, p.reason) for p in problems if p.path == "motorcycle/good.jpg"} == {
        ("motorcycle/good.jpg", "invalid_metadata"),
        ("motorcycle/good.jpg", "duplicate_path"),
    }


def test_format_and_size_problems_are_reported_independently(tmp_path: Path) -> None:
    make_fixture(tmp_path)
    Image.new("RGB", (16, 20), "yellow").save(
        tmp_path / "bus" / "small_png_in_jpg.jpg", format="PNG"
    )
    metadata = json.loads((tmp_path / "valid_meta.json").read_text(encoding="utf-8"))
    metadata["path"].append("bus/small_png_in_jpg.jpg")
    metadata["label"].append(SOURCE_CLASSES.index("bus"))
    (tmp_path / "valid_meta.json").write_text(json.dumps(metadata), encoding="utf-8")

    summary, problems, _ = audit(tmp_path)

    reasons = {p.reason for p in problems if p.path == "bus/small_png_in_jpg.jpg"}
    assert reasons == {"format_mismatch", "too_small"}
    assert summary["classes"]["bus"]["accepted"] == 0


@pytest.mark.parametrize("paths,labels", [([], []), (["taxi/ignored.jpg"], [7])])
def test_empty_candidate_scope_is_not_a_successful_audit(tmp_path, paths, labels):
    for split in ("train", "valid"):
        (tmp_path / f"{split}_meta.json").write_text(
            json.dumps({"path": paths if split == "train" else [],
                        "label": labels if split == "train" else []}), encoding="utf-8")
    with pytest.raises(ValueError, match="Không có ảnh ứng viên"):
        audit(tmp_path)


def test_noncanonical_path_cannot_decode_an_image_twice(tmp_path):
    make_fixture(tmp_path)
    meta_path = tmp_path / "valid_meta.json"
    metadata = json.loads(meta_path.read_text(encoding="utf-8"))
    metadata["path"].append("motorcycle/./good.jpg")
    metadata["label"].append(SOURCE_CLASSES.index("motorcycle"))
    meta_path.write_text(json.dumps(metadata), encoding="utf-8")
    summary, problems, _ = audit(tmp_path)
    assert summary["classes"]["motorcycle"]["decoded"] == 1
    assert any(p.path == "motorcycle/./good.jpg" and p.reason == "invalid_metadata" for p in problems)


def test_dot_metadata_path_reports_a_value_error_instead_of_crashing(tmp_path):
    for split in ("train", "valid"):
        (tmp_path / f"{split}_meta.json").write_text(
            json.dumps({"path": ["."] if split == "train" else [],
                        "label": [0] if split == "train" else []}), encoding="utf-8")
    with pytest.raises(ValueError, match="Path không hợp lệ"):
        audit(tmp_path)
