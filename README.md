#  AI-Based Accident Detection and Emergency Alert System

##  Overview

This project was developed as a **college mini project** by a team of three members. It aims to improve emergency response time by detecting accidents from traffic videos, recognizing vehicle information, and generating emergency alerts.

The system combines computer vision and OCR techniques using **YOLOv8, OpenCV, and EasyOCR** to create a prototype intelligent accident response system.

---

##  Objectives

- Detect vehicles from traffic videos.
- Identify collision scenarios.
- Recognize vehicle number plates using OCR.
- Retrieve owner information from a database.
- Generate emergency alerts for faster response.

---

##  Features

-  Vehicle Detection using YOLOv8
-  Video Processing using OpenCV
-  Accident Detection
-  Number Plate Recognition using EasyOCR
-  Vehicle Database Matching
- Emergency Alert Generation

---

##  Technologies Used

- Python
- OpenCV
- YOLOv8
- EasyOCR
- Pandas
- NumPy
- PyTorch

---

##  Project Workflow

```
Traffic Video
      ↓
Vehicle Detection
      ↓
Accident Detection
      ↓
Number Plate Recognition
      ↓
Database Matching
      ↓
Emergency Alert Generation
```

---

##  Project Structure

```
AI-Accident-Detection-System
│
├── main.py
├── requirements.txt
├── vehicle_database.csv
├── plate.jpg
├── README.md
│
├── videos
│     └── accident1.mp4
│
├── images
│     ├── output1.png
│     ├── output2.png
│     └── architecture.png
│
└── docs
      └── project_report.pdf
```

---

##  Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/AI-Accident-Detection-System.git

cd AI-Accident-Detection-System
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python main.py
```

---

##  Output

- Vehicle detection with bounding boxes
- Collision detection
- OCR-based number plate recognition
- Owner details retrieval
- Emergency alert generation

---

##  Team Members

- **Ashok Kumar Reddy**
- **Member 2**
- **Member 3**

---

##  My Contributions

- Vehicle detection using YOLOv8
- Video processing with OpenCV
- Number plate recognition using EasyOCR
- Vehicle database matching
- Emergency alert generation
- Module integration and testing

---

##  Current Prototype Status

### Successfully Implemented

- Vehicle Detection Module
- Accident Detection Module
- OCR Module (tested independently)
- Database Matching Module
- Alert Generation Module

### Future Enhancements

- Real-time number plate extraction from accident videos
- Email and SMS notifications
- GPS-based location tracking
- Integration with hospitals and police stations
- Live CCTV monitoring
- Cloud deployment

---

##  Academic Information

**Project Type:** Mini Project

**Domain:** Computer Vision | Artificial Intelligence | Deep Learning

**Year:** 2026

---

## ⭐ If you found this project interesting, please give it a star!
