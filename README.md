# 🎓 AI Smart Attendance Monitoring System

Artificial Intelligence is transforming many fields, including education. This project uses **Face Recognition** to automatically mark student attendance. The system captures a student's face, recognizes the registered person, and stores attendance along with the exact date and time—significantly reducing manual effort and preventing proxy attendance.

---

## 🛠️ Tech Stack & Technologies Used

* **Programming Language:** Python
* **Web Framework:** Flask
* **Computer Vision:** OpenCV
* **Face Detection:** Haar Cascade Algorithm (`haarcascade_frontalface_default.xml`)
* **Face Recognition:** LBPH (Local Binary Patterns Histograms) Algorithm
* **Frontend:** HTML / Templates
* **Data Storage:** CSV Files (`students.csv`, `attendance.csv`)

---

## 🔄 System Architecture & Workflow

```text
HTML Frontend
     │
     ▼
Flask Backend (app.py)
     │
     ▼
Capture Face (capture_face.py)  ──►  Dataset Folder
                                           │
                                           ▼
                                 Train Model (train_model.py)
                                           │
                                           ▼
                                      trainer.yml
                                           │
                                           ▼
                              Attendance Recognition (attendance.py)
                                           │
                                           ▼
                                    attendance.csv
