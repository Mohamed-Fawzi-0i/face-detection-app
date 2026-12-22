import mediapipe
import cv2
import numpy as np
import streamlit as st
from PIL import Image
import mediapipe as mp

st.title('Face Detection Application')
upload = st.file_uploader('Choose an Image...', type = ['png', 'jpeg', 'jpg'])
options = st.selectbox('Choose Face Detection Method:', ('OpenCV', 'Mediapipe'))

def detect_face_opencv(img):
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray)
    for x, y, w, h  in faces:
        cv2.rectangle(img, (x, y), (x + w, y+ h), (255, 0, 0), 3)
    return img

def detect_face_mediapipe(img):
    mp_face_detection = mp.solutions.face_detection
    mp_drwaing = mp.solutions.drawing_utils
    with mp_face_detection.FaceDetection() as face_detection:
        results = face_detection.process(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
        if results.detections:
            for i in results.detections:
                mp_drwaing.draw_detection(img, i)
    return img

if upload is not None:
    image = Image.open(upload)
    image = np.array(image)
    image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
    if options == 'OpenCV':
        result = detect_face_opencv(image)
    elif options == 'Mediapipe':
        result = detect_face_mediapipe(image)
    else:
        st.write('Please, Choose a deetction Method')
    st.image(result, channels = 'BGR', use_container_width= True)
