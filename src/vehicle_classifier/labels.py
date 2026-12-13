"""Bốn nhãn classification của đề tài và thứ tự ID đề xuất cho manifest/demo."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class VehicleLabel:
    id: int
    name: str
    display_vi: str
    vehicle10_id: int


LABELS: tuple[VehicleLabel, ...] = (
    VehicleLabel(0, "motorcycle", "xe máy", 6),
    VehicleLabel(1, "car", "ô tô", 3),
    VehicleLabel(2, "truck", "xe tải", 9),
    VehicleLabel(3, "bus", "xe buýt", 2),
)


def by_id(label_id: int) -> VehicleLabel:
    if type(label_id) is not int or not 0 <= label_id < len(LABELS):
        raise ValueError(f"ID nhãn ngoài bốn lớp: {label_id!r}")
    return LABELS[label_id]


def by_name(name: str) -> VehicleLabel:
    for label in LABELS:
        if label.name == name:
            return label
    raise ValueError(f"Nhãn ngoài bốn lớp: {name!r}")
