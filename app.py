import streamlit as st
import cv2
import mediapipe as mp
import numpy as np

st.set_page_config(page_title="Online Exam Proctoring")

st.title("🎓 AI Exam Proctoring System")

run = st.checkbox("Start Proctoring")

mp_face = mp.solutions.face_detection
face_detector = mp_face.FaceDetection(0.7)

frame_window = st.image([])

cap = cv2.VideoCapture(0)

while run:
    ret, frame = cap.read()
    if not ret:
        st.error("Camera not accessible")
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_detector.process(rgb)

    face_count = 0
    if results.detections:
        face_count = len(results.detections)
        for detection in results.detections:
            bbox = detection.location_data.relative_bounding_box
            h, w, _ = frame.shape
            x = int(bbox.xmin * w)
            y = int(bbox.ymin * h)
            bw = int(bbox.width * w)
            bh = int(bbox.height * h)
            cv2.rectangle(frame, (x,y), (x+bw,y+bh), (0,255,0), 2)

    if face_count == 0:
        status = "❌ No Face Detected"
        color = (0,0,255)
    elif face_count > 1:
        status = "❌ Multiple Faces Detected"
        color = (0,0,255)
    else:
        status = "✅ Normal"

    cv2.putText(frame, status, (20,40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

    frame_window.image(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

cap.release()