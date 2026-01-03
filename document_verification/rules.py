import cv2
import numpy as np

def check_blur(image):
    """Detect blur using Laplacian variance"""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    variance = cv2.Laplacian(gray, cv2.CV_64F).var()
    return variance < 100

def check_exposure(image):
    """Detect overexposed or underexposed images"""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    mean_intensity = gray.mean()

    if mean_intensity < 40:
        return "underexposed"
    if mean_intensity > 220:
        return "overexposed"

    return None

def detect_edge_noise(image):
    """Simple edge noise / tampering detection"""
    edges = cv2.Canny(image, 100, 200)
    edge_density = edges.mean()
    return edge_density > 20
