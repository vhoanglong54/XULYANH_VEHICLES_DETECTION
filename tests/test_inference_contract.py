import unittest
from io import BytesIO

from PIL import Image

from vehicle_classifier.labels import LABELS, by_id
from vehicle_classifier.mock_model import predict

from vehicle_classifier.inference_contract import (
    validate_metadata,
    validate_prediction,
)


class TestMockModel(unittest.TestCase):

    def setUp(self):
        self.image = Image.new("RGB", (64, 64), "white")
        self.addCleanup(self.image.close)

    def test_valid_image(self):
        result = predict(self.image)
        expected = by_id(1)

        self.assertEqual(result, {
            "class_id": expected.id,
            "label": expected.name,
            "score": 0.95,
        })

    def test_wrong_type(self):
        with self.assertRaises(TypeError):
            predict("xin chào")

    def test_zero_width(self):
        with Image.new("RGB", (0, 64)) as image:
            with self.assertRaises(ValueError):
                predict(image)

    def test_corrupt_image(self):
        buffer = BytesIO()
        self.image.save(buffer, format="BMP")

        data = buffer.getvalue()[:-100]

        with Image.open(BytesIO(data)) as image:
            with self.assertRaises(ValueError):
                predict(image)
class TestMetadata(unittest.TestCase):

    def setUp(self):
        self.metadata = {
            "num_classes": len(LABELS),
            "class_names": [label.name for label in LABELS]
        }

    def test_valid_metadata(self):
        validate_metadata(self.metadata)

    def test_wrong_num_classes(self):
        self.metadata["num_classes"] = 5

        with self.assertRaises(ValueError):
            validate_metadata(self.metadata)

    def test_wrong_class_order(self):
        self.metadata["class_names"] = [
            "car",
            "motorcycle",
            "truck",
            "bus"
        ]

        with self.assertRaises(ValueError):
            validate_metadata(self.metadata)

    def test_wrong_metadata_type(self):
        with self.assertRaises(TypeError):
            validate_metadata("metadata")

class TestPrediction(unittest.TestCase):

    def setUp(self):
        label = by_id(1)

        self.result = {
            "class_id": label.id,
            "label": label.name,
            "score": 0.95
        }

    def test_valid_prediction(self):
        for label in LABELS:
            for score in (0.0, 0.95, 1.0):
                with self.subTest(label=label.name, score=score):
                    result = {
                        "class_id": label.id,
                        "label": label.name,
                        "score": score
                    }

                    validate_prediction(result)

    def test_invalid_fields(self):
        del self.result["score"]

        with self.assertRaises(ValueError):
            validate_prediction(self.result)

        self.result["score"] = 0.95
        self.result["extra"] = "abc"

        with self.assertRaises(ValueError):
            validate_prediction(self.result)

    def test_invalid_class_id(self):
        self.result["class_id"] = 10

        with self.assertRaises(ValueError):
            validate_prediction(self.result)

    def test_mismatched_label(self):
        self.result["label"] = by_id(3).name

        with self.assertRaises(ValueError):
            validate_prediction(self.result)

    def test_wrong_score_type(self):
        self.result["score"] = "0.95"

        with self.assertRaises(TypeError):
            validate_prediction(self.result)

    def test_invalid_score_range(self):
        for score in (-0.1, 1.5, float("nan"), float("inf")):
            with self.subTest(score=score):
                self.result["score"] = score

                with self.assertRaises(ValueError):
                    validate_prediction(self.result)