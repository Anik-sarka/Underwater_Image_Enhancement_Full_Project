import streamlit as st
import cv2
import numpy as np
from PIL import Image
from enhancement import enhance_underwater

st.set_page_config(page_title="Underwater Image Enhancement", page_icon="🌊", layout="wide")
st.title("🌊 Underwater Image Enhancement and Restoration System")
st.write("Upload an underwater image, improve its colour and contrast, and download the enhanced result.")

uploaded = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png", "bmp"])
with st.sidebar:
    st.header("Enhancement settings")
    clip = st.slider("CLAHE contrast limit", 1.0, 4.0, 2.2, 0.1)
    saturation = st.slider("Colour saturation", 0.8, 1.8, 1.22, 0.05)
    sharpen = st.slider("Sharpening strength", 1.0, 2.0, 1.35, 0.05)
    st.caption("Tip: use moderate values to avoid over-enhancement.")

if uploaded:
    pil_image = Image.open(uploaded).convert("RGB")
    rgb = np.array(pil_image)
    bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    try:
        result_bgr = enhance_underwater(bgr, clip, saturation, sharpen)
        result_rgb = cv2.cvtColor(result_bgr, cv2.COLOR_BGR2RGB)
        left, right = st.columns(2)
        with left:
            st.subheader("Original image")
            st.image(rgb, use_container_width=True)
        with right:
            st.subheader("Enhanced image")
            st.image(result_rgb, use_container_width=True)
        ok, encoded = cv2.imencode(".png", result_bgr)
        if ok:
            st.download_button(
                "Download enhanced image",
                data=encoded.tobytes(),
                file_name="enhanced_underwater.png",
                mime="image/png"
            )
    except Exception as exc:
        st.error(f"Could not process this image: {exc}")
else:
    st.info("Upload an image to begin. A sample before-and-after image is included in the project folder.")
    st.image("outputs/before_after_comparison.png", caption="Sample demonstration (synthetic underwater-style input)", use_container_width=True)

st.markdown("---")
st.caption("Academic demonstration project. Results depend on image quality and scene conditions.")
