# Face Detection App

A small Streamlit app: upload a photo, pick a detection method, and see the photo with the faces it finds marked.

## What it does

- Upload a `.png`, `.jpg` or `.jpeg` image.
- Choose `OpenCV` or `Mediapipe` from the dropdown.
- The app runs the chosen detector on the image and shows the result with the detected faces marked.

## Install

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
streamlit run face_detection_app.py
```

The app opens at `http://localhost:8501`.

## The two methods

- **OpenCV**: converts the image to grayscale and runs a Haar cascade face classifier (`haarcascade_frontalface_default.xml`, shipped with OpenCV), then draws a rectangle around every face it finds.
- **Mediapipe**: runs Mediapipe's face detector on the RGB image and draws its bounding box plus the six face keypoints (eyes, nose, mouth, ears).

## Note on the code

One change from the original notebook: `return img` moved out of the `for` loop in `detect_face_opencv`, so every detected face gets a box instead of only the first one.

## About the versions

The versions in `requirements.txt` are pinned to the combination this app was run with. Mediapipe is held at `0.10.21` because the `mp.solutions` API used here is not available in later releases.

## License

MIT, see [LICENSE](LICENSE).
