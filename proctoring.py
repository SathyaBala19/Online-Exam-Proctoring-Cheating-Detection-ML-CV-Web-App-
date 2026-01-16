import cv2
import mediapipe as mp
import time

mp_face = mp.solutions.face_detection
face_detector = mp_face.FaceDetection(min_detection_confidence=0.7)

cap = cv2.VideoCapture(0)

start_time = time.time()
no_face_count = 0
multi_face_count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_detector.process(rgb)

    face_count = 0
    if results.detections:
        face_count = len(results.detections)
        for detection in results.detections:
            bbox = detection.location_data.relative_bounding_box
            h, w, _ = frame.shape
            x, y, bw, bh = (
                int(bbox.xmin * w),
                int(bbox.ymin * h),
                int(bbox.width * w),
                int(bbox.height * h),
            )
            cv2.rectangle(frame, (x,y), (x+bw,y+bh), (0,255,0), 2)

    # Cheating rules
    if face_count == 0:
        no_face_count += 1
        status = "❌ No Face Detected (Cheating)"
        color = (0,0,255)

    elif face_count > 1:
        multi_face_count += 1
        status = "❌ Multiple Faces Detected (Cheating)"
        color = (0,0,255)

    else:
        status = "✅ Normal"
        color = (0,255,0)

    cv2.putText(frame, status, (20,40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

    cv2.imshow("Exam Proctoring", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()