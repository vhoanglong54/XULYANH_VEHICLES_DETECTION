"""Kiểm tra hợp đồng dự đoán giữa Model và App."""

from vehicle_classifier.labels import LABELS, by_id


def validate_metadata(metadata: dict) -> None:
    """Kiểm tra số lượng và thứ tự nhãn của mô hình."""

    if not isinstance(metadata, dict):
        raise TypeError("Metadata phải là Dictionary")

    expected_names = [label.name for label in LABELS]

    if metadata.get("num_classes") != len(LABELS):
        raise ValueError("Số lượng lớp không khớp")

    if metadata.get("class_names") != expected_names:
        raise ValueError("Thứ tự nhãn không khớp")


def validate_prediction(result: dict) -> None:
    """Kiểm tra tính hợp lệ của kết quả dự đoán."""

    # Kiểm tra kiểu dữ liệu
    if not isinstance(result, dict):
        raise TypeError("Kết quả phải là dict")

    # Kiểm tra các trường dữ liệu
    if set(result) != {"class_id", "label", "score"}:
        raise ValueError(
            "Kết quả phải có đúng class_id, label và score"
        )

    # Kiểm tra ID và nhãn
    expected = by_id(result["class_id"])

    if result["label"] != expected.name:
        raise ValueError("Nhãn không khớp với class_id")

    # Kiểm tra kiểu dữ liệu của score
    score = result["score"]

    if not isinstance(score, float):
        raise TypeError("Score phải là float")

    # Kiểm tra miền giá trị của score
    if not 0.0 <= score <= 1.0:
        raise ValueError(
            "Score phải nằm trong khoảng từ 0 đến 1"
        )