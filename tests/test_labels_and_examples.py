"""Kiểm tra mapping và phép xuất minh chứng trên fixture nhỏ."""

import csv
import hashlib
import json
from pathlib import Path

import pytest

from scripts.export_examples import export_examples
from vehicle_classifier.labels import LABELS, by_id, by_name


def make_fixture(root: Path, manifest: Path) -> None:
    rows = []
    paths = []
    source_ids = []
    for label in LABELS:
        (root / label.name).mkdir(parents=True)
        relative = f"{label.name}/sample.jpg"
        content = f"fixture-{label.name}".encode()
        (root / relative).write_bytes(content)
        rows.append({
            "label_id": label.id, "class": label.name, "source_split": "train",
            "path": relative, "sha256": hashlib.sha256(content).hexdigest(),
        })
        paths.append(relative)
        source_ids.append(label.vehicle10_id)
    (root / "train_meta.json").write_text(
        json.dumps({"path": paths, "label": source_ids}), encoding="utf-8"
    )
    (root / "valid_meta.json").write_text(
        json.dumps({"path": [], "label": []}), encoding="utf-8"
    )
    with manifest.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def test_four_label_mapping_is_bijective_and_rejects_other_classes() -> None:
    assert [(x.id, x.name, x.display_vi, x.vehicle10_id) for x in LABELS] == [
        (0, "motorcycle", "xe máy", 6),
        (1, "car", "ô tô", 3),
        (2, "truck", "xe tải", 9),
        (3, "bus", "xe buýt", 2),
    ]
    assert all(by_id(label.id) == by_name(label.name) for label in LABELS)
    with pytest.raises(ValueError):
        by_name("taxi")
    with pytest.raises(ValueError):
        by_id(True)


def test_export_checks_hash_and_metadata_before_copy(tmp_path: Path) -> None:
    root = tmp_path / "source"
    root.mkdir()
    manifest = tmp_path / "examples.csv"
    out = tmp_path / "output"
    make_fixture(root, manifest)

    files = export_examples(root, manifest, out)
    assert {p.name for p in files} == {
        "0_motorcycle.jpg", "1_car.jpg", "2_truck.jpg", "3_bus.jpg"
    }
    assert len(list(out.iterdir())) == 4

    (root / "car" / "sample.jpg").write_bytes(b"changed")
    second_out = tmp_path / "second-output"
    with pytest.raises(ValueError, match="đã thay đổi"):
        export_examples(root, manifest, second_out)
    assert not second_out.exists()


def test_export_never_writes_inside_source(tmp_path: Path) -> None:
    root = tmp_path / "source"
    root.mkdir()
    manifest = tmp_path / "examples.csv"
    make_fixture(root, manifest)
    with pytest.raises(ValueError, match="ngoài dữ liệu nguồn"):
        export_examples(root, manifest, root / "copies")
