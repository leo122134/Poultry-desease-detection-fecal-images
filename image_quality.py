import cv2
import numpy as np
from PIL import Image

BLUR_THRESHOLD = 100
BRIGHTNESS_MIN = 50
BRIGHTNESS_MAX = 200
MIN_RESOLUTION = (100, 100)

def check_blur(img_array):
    gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
    score = cv2.Laplacian(gray, cv2.CV_64F).var()
    return round(score, 2), score >= BLUR_THRESHOLD

def check_brightness(img_array):
    gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
    brightness = np.mean(gray)
    ok = BRIGHTNESS_MIN <= brightness <= BRIGHTNESS_MAX
    return round(brightness, 2), ok

def check_resolution(image: Image.Image):
    w, h = image.size
    ok = w >= MIN_RESOLUTION[0] and h >= MIN_RESOLUTION[1]
    return (w, h), ok

def check_overexposure(img_array):
    gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
    overexposed_pixels = np.sum(gray > 240)
    total_pixels = gray.size
    ratio = overexposed_pixels / total_pixels
    ok = ratio < 0.3
    return round(ratio * 100, 2), ok

def analyze_image_quality(image: Image.Image):
    img_array = np.array(image.convert("RGB"))

    blur_score, blur_ok = check_blur(img_array)
    brightness, brightness_ok = check_brightness(img_array)
    resolution, resolution_ok = check_resolution(image)
    overexposed_pct, overexpose_ok = check_overexposure(img_array)

    issues = []
    if not blur_ok:
        issues.append("Image is too blurry. Please retake with a steady hand.")
    if not brightness_ok:
        issues.append("Image brightness is not optimal. Ensure proper lighting.")
    if not resolution_ok:
        issues.append("Image resolution is too low. Use a better camera.")
    if not overexpose_ok:
        issues.append("Image is overexposed. Avoid direct bright light.")

    passed = len(issues) == 0

    return {
        "passed": passed,
        "issues": issues,
        "blur_score": blur_score,
        "brightness": brightness,
        "resolution": resolution,
        "overexposed_pct": overexposed_pct,
        "blur_ok": blur_ok,
        "brightness_ok": brightness_ok,
        "resolution_ok": resolution_ok,
        "overexpose_ok": overexpose_ok
    }
