"""
Underwater Image Enhancement and Restoration System
Core image-processing functions used by the Streamlit application.
"""
import cv2
import numpy as np

def enhance_underwater(image_bgr, clip_limit=2.2, saturation=1.22, sharpen=1.35):
    """
    Enhance an underwater image using:
    1) Gray-world white balance
    2) CLAHE contrast enhancement on LAB luminance
    3) HSV saturation adjustment
    4) Unsharp-mask sharpening

    Args:
        image_bgr: OpenCV image in BGR format.
        clip_limit: CLAHE clip limit.
        saturation: Saturation multiplier.
        sharpen: Sharpening strength.
    Returns:
        Enhanced BGR image.
    """
    if image_bgr is None or image_bgr.size == 0:
        raise ValueError("Input image is empty or could not be read.")

    # 1. Gray-world white balance: balance average channel intensities.
    image = image_bgr.astype(np.float32)
    channel_means = image.mean(axis=(0, 1))
    target_mean = float(channel_means.mean())
    gains = target_mean / (channel_means + 1e-6)
    balanced = np.clip(image * gains, 0, 255).astype(np.uint8)

    # 2. CLAHE: improve local contrast without strongly amplifying noise.
    lab = cv2.cvtColor(balanced, cv2.COLOR_BGR2LAB)
    lightness, a_channel, b_channel = cv2.split(lab)
    clahe = cv2.createCLAHE(
        clipLimit=float(clip_limit),
        tileGridSize=(8, 8)
    )
    enhanced_lightness = clahe.apply(lightness)
    contrast = cv2.cvtColor(
        cv2.merge((enhanced_lightness, a_channel, b_channel)),
        cv2.COLOR_LAB2BGR
    )

    # 3. Saturation adjustment in HSV color space.
    hsv = cv2.cvtColor(contrast, cv2.COLOR_BGR2HSV)
    hue, sat, value = cv2.split(hsv)
    sat = np.clip(sat.astype(np.float32) * float(saturation), 0, 255)
    colored = cv2.cvtColor(
        cv2.merge((hue, sat.astype(np.uint8), value)),
        cv2.COLOR_HSV2BGR
    )

    # 4. Unsharp masking for clearer edges.
    blurred = cv2.GaussianBlur(colored, (0, 0), 1.2)
    sharpened = cv2.addWeighted(
        colored, float(sharpen), blurred, 1.0 - float(sharpen), 0
    )
    return np.clip(sharpened, 0, 255).astype(np.uint8)
