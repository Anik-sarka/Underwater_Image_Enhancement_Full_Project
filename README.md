# Underwater Image Enhancement and Restoration System

## Project overview
A BCA-level digital image processing project that improves underwater photographs by correcting colour imbalance, increasing local contrast, boosting colour saturation moderately, and sharpening details.

## Technology
- Python 3.10+
- OpenCV
- NumPy
- Streamlit
- Pillow

## Run the project
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. (Recommended) Create and activate a virtual environment.
4. Install dependencies:
   `pip install -r requirements.txt`
5. Start the app:
   `streamlit run app.py`
6. Open the local address shown in the terminal (usually http://localhost:8501).
7. Upload a JPG/PNG underwater image, adjust settings if required, and download the result.

## Main files
- `app.py` — user interface.
- `enhancement.py` — image enhancement algorithm.
- `sample_input.png` — synthetic demonstration input.
- `sample_output.png` — output produced by the algorithm.
- `outputs/before_after_comparison.png` — comparison image.

## Algorithm
1. Read the input image.
2. Apply gray-world white balance to reduce colour cast.
3. Convert to LAB and apply CLAHE to the L (lightness) channel.
4. Convert to HSV and moderately increase saturation.
5. Apply unsharp masking to improve edge clarity.
6. Display and allow download of the result.

## Limitations
This is a classical image-processing pipeline, not a learned underwater restoration model. It may not recover details that were never captured, and strong colour correction can make some scenes look unnatural. Adjust the sliders for different images.

## Demo note
The included sample is a computer-generated underwater-style illustration for demonstrating the program. Replace it with real underwater photographs when collecting project evaluation results.
