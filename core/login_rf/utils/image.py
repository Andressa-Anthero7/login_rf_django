import base64
import cv2
import numpy as np


def decode_base64_image(data):
    try:
        _, encoded = data.split(",", 1)
        img_bytes = base64.b64decode(encoded)
        arr = np.frombuffer(img_bytes, np.uint8)
        return cv2.imdecode(arr, cv2.IMREAD_COLOR)
    except Exception:
        return None
