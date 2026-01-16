# 🎓 Online Exam Proctoring System using AI

## 📌 Project Overview

With the rise of online examinations, maintaining exam integrity has become a major challenge.
This project presents an **AI-based Online Exam Proctoring System** that monitors candidates in real time using a webcam and detects suspicious or cheating behavior using **Computer Vision and Machine Learning techniques**.

The system automatically flags activities such as **absence of face**, **multiple faces**, and **abnormal behavior**, helping institutions conduct secure online examinations.

---

## 🎯 Objectives

* To monitor students during online exams using webcam feed
* To detect cheating behaviors automatically
* To reduce the need for human invigilators
* To ensure fairness and integrity in online examinations

---

## 🧠 Features

* ✅ Real-time face detection
* ✅ Detection of multiple persons in frame
* ✅ Detection of candidate absence
* ✅ Live status display (Normal / Cheating)
* ✅ Web-based interface using Streamlit
* ✅ Lightweight and fast processing

---

## 🛠️ Technologies Used

* **Python**
* **OpenCV** – image processing
* **MediaPipe** – face detection
* **Streamlit** – web application
* **NumPy** – numerical operations

---

## 📂 Project Structure

```
exam-proctoring/
│
├── app.py              # Streamlit web application
├── proctoring.py       # Core cheating detection logic
├── requirements.txt    # Required libraries
└── README.md           # Project documentation
```

---

## 📥 Installation

Make sure Python (3.8+) is installed.

Install required packages:

```bash
pip install opencv-python mediapipe streamlit numpy
```

---

## ▶️ How to Run the Project

### 🔹 Run Standalone Proctoring (OpenCV Window)

```bash
python proctoring.py
```

Press **Q** to stop the camera.

---

### 🔹 Run Web Application

```bash
streamlit run app.py
```

* A browser window will open automatically
* Click **Start Proctoring**
* Allow webcam access

---

## 🧪 How It Works

1. The webcam captures live video frames
2. Face detection is performed using MediaPipe
3. The system counts the number of faces
4. Cheating is flagged when:

   * No face is detected
   * More than one face is detected
5. Live alerts are shown on the screen

---

## 📊 Cheating Detection Rules

| Condition                   | Status   |
| --------------------------- | -------- |
| One face detected           | Normal   |
| No face detected            | Cheating |
| More than one face detected | Cheating |

---

## 🎓 Applications

* Online examinations
* Remote assessments
* University entrance tests
* Certification exams
* Corporate online training tests

---

## 🚀 Future Enhancements

* Eye gaze tracking
* Head movement detection
* Mobile phone detection
* Audio-based cheating detection
* Activity logging and reports
* Cloud deployment

---

## 📝 Conclusion

The AI-based Online Exam Proctoring System provides an efficient, scalable, and automated solution for monitoring online exams. By leveraging computer vision and machine learning, it significantly reduces cheating and improves exam credibility.

---

## 👤 Author
Sathya Bala