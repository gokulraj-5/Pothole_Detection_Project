# 🚧 Pothole Detection and Tracking System using YOLOv8

## 📌 Project Overview

Poor road conditions and potholes are a major cause of road accidents and vehicle damage.  
This project focuses on **automatically detecting and tracking potholes** from **road images and videos** using **deep learning and computer vision** techniques.

The system leverages the **YOLOv8 object detection model** to identify potholes and provides a **Streamlit-based interactive web interface** for easy usage and visualization.

---

## 🎯 Objectives

- Detect potholes from road images  
- Detect potholes from road videos  
- Track potholes across consecutive video frames  
- Display results through an interactive web interface  
- Provide a practical AI-based solution for road safety monitoring  

---

## 🧠 Technologies Used

- Python  
- YOLOv8 (Ultralytics)  
- Computer Vision  
- Streamlit  
- OpenCV  
- FFmpeg  
- ByteTrack (for object tracking)  

---

## 🏗️ Project Architecture

pothole_detection_project/
│
├── models/
│ └── best.pt # Trained YOLOv8 model
│
├── data/
│ ├── images/ # Input images
│ └── videos/ # Input videos
│
├── outputs/
│ ├── images/ # Detected image outputs
│ └── videos/ # Detected & tracked video outputs
│
├── streamlit_app.py # Streamlit-based user interface
├── main.py # Core detection and tracking logic
├── requirements.txt # Project dependencies
└── README.md # Project documentation

---

## ⚙️ Features

- Image-based pothole detection  
- Video-based pothole detection  
- Pothole tracking with unique IDs across frames  
- Browser-playable output videos  
- Simple and interactive Streamlit UI  
- Real-time processing feedback  

---

## 🚀 How to Run the Project

### 1️⃣ Clone the Repository

    git clone https://github.com/your-username/pothole-detection-project.git
    cd pothole-detection-project

### 2️⃣ Create Virtual Environment

    python -m venv .venv
    .venv\Scripts\activate   # Windows

### 3️⃣ Install Dependencies

    pip install -r requirements.txt

### 4️⃣ Run the Streamlit Application

    streamlit run streamlit_app.py

---

### 🖼️ Usage

🔹 Image Detection

    Upload a road image through the UI

    The model detects potholes and saves the output image

🔹 Video Detection

    Upload a road video

    The model performs frame-by-frame pothole detection

🔹 Video Tracking

    Each pothole is tracked with a unique ID

    Useful for severity estimation and road condition monitoring

---

### 📊 Output Results

    Bounding boxes around detected potholes

    Detection confidence scores

    Tracked pothole IDs in videos

    Browser-compatible MP4 output videos

---

### 🚧 Limitations

    Detection accuracy depends on lighting and camera angle

    Not yet deployed on cloud platforms

    GPU recommended for faster inference (CPU supported)

---

### 🔮 Future Enhancements

    Pothole severity classification (Low / Medium / High)

    GPS-based pothole mapping

    Cloud and edge deployment

    Mobile application integration

    Real-time CCTV feed analysis

---

### 👨‍💻 Author

    Gokulraj V
    AI & ML Enthusiast

---

### 📜 License

    This project is intended for educational and research purposes only.
