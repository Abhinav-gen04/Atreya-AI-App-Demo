import cv2
import numpy as np
from typing import Tuple


def preprocess_image(image_bytes: bytes) -> Tuple[np.ndarray, np.ndarray]:
    """
    Preprocesses a raw selfie image for facial analysis.

    Args:
        image_bytes: Image file bytes (uploaded via API or file read).

    Returns:
        Tuple of:
            - RGB image (256x256, np.ndarray)
            - Contrast-enhanced grayscale image (np.ndarray)
    """
    # Decode from bytes → NumPy array
    np_img = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(np_img, cv2.IMREAD_COLOR)

    if img is None:
        raise ValueError("Invalid image input")

    # Convert BGR → RGB
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Resize to fixed size (helps models handle uniform input)
    img_rgb = cv2.resize(img_rgb, (256, 256))

    # Convert to grayscale
    gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY)

    # Histogram equalization with CLAHE (improves contrast)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    gray_eq = clahe.apply(gray)

    return img_rgb, gray_eq
    print(cv2.__version__)
