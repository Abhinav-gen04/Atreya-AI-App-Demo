import pytest
from src.vision.preprocess import preprocess_image

def test_preprocess_image():
    # Load a sample image (replace with path to a test image)
    with open("tests/sample_face.jpg", "rb") as f:
        image_bytes = f.read()

    rgb, gray = preprocess_image(image_bytes)

    assert rgb.shape == (256, 256, 3)
    assert gray.shape == (256, 256)
    assert rgb.dtype == "uint8"
    assert gray.dtype == "uint8"
