"""Mô hình dự đoán giả phục vụ phát triển và kiểm thử ứng dụng."""

from PIL import Image

from vehicle_classifier.labels import by_id
from vehicle_classifier.inference_contract import validate_prediction


def predict(image: Image.Image) -> dict:
    """Kiểm tra ảnh đầu vào và trả về kết quả dự đoán giả."""

    # Kiểm tra kiểu dữ liệu
    if not isinstance(image, Image.Image):
        raise TypeError("Đầu vào phải là đối tượng ảnh Pillow")

    # Kiểm tra kích thước ảnh
    if image.width <= 0 or image.height <= 0:
        raise ValueError("Kích thước ảnh không hợp lệ")

    # Kiểm tra khả năng đọc dữ liệu ảnh
    try:
        image.load()
    except (OSError, ValueError) as e:
        raise ValueError("Không thể đọc dữ liệu ảnh") from e

    # Giả lập kết quả dự đoán
    label = by_id(1)
    score = 0.95

    # Tạo kết quả dự đoán
    result = {
        "class_id": label.id,
        "label": label.name,
        "score": score
    }

    # Kiểm tra kết quả
    validate_prediction(result)

    return result