import requests
import cv2
import numpy as np
from io import BytesIO
from PIL import Image
import os

def download_image(path_or_url):
    """
    Download an image from a URL or read from local path.
    Returns OpenCV BGR image.
    """
    try:
        # ----- If it's a URL -----
        if path_or_url.startswith("http"):
            response = requests.get(path_or_url, timeout=10, allow_redirects=True)
            response.raise_for_status()  # Raise error if status != 200
            image_data = BytesIO(response.content)
            pil_image = Image.open(image_data).convert("RGB")

        # ----- If it's a local file -----
        else:
            if not os.path.exists(path_or_url):
                print(f"[ERROR] File not found: {path_or_url}")
                return None
            pil_image = Image.open(path_or_url).convert("RGB")

        # ----- Convert PIL to OpenCV BGR -----
        open_cv_image = np.array(pil_image)
        return cv2.cvtColor(open_cv_image, cv2.COLOR_RGB2BGR)

    except Exception as e:
        print(f"[ERROR] Failed to download/read image: {e}")
        return None

def extract_text(image):
    """
    Extract text from image using EasyOCR.
    Returns concatenated string of detected text.
    """
    import easyocr
    reader = easyocr.Reader(['en'])  # English OCR
    if image is None:
        return ""
    try:
        results = reader.readtext(image)
        # Join all detected text into a single string
        text = " ".join([r[1] for r in results])
        return text
    except Exception as e:
        print(f"[ERROR] OCR failed: {e}")
        return ""
