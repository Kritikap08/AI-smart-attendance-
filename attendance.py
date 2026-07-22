import cv2
import csv
import os
from datetime import datetime

# -----------------------------
# Load Student Details
# -----------------------------
students = {}

if os.path.exists("students.csv"):
    with open("students.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            students[row["Roll"]] = {
                "name": row["Name"],
                "department": row["Department"]
            }

# -----------------------------
# Load Face Recognizer
# -----------------------------
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trainer.yml")

face_detector = cv2.CascadeClassifier(
    "haarcascade_frontalface_default.xml"
)

cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
if not cam.isOpened():
    print("Camera open nahi hua.")
    exit()

attendance_marked = []

while True:

    ret, frame = cam.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_detector.detectMultiScale(gray, 1.2, 5)

    for (x, y, w, h) in faces:

        student_id, confidence = recognizer.predict(gray[y:y+h, x:x+w])

        if confidence < 70:

            roll = str(student_id)

            if roll in students:
                student_name = students[roll]["name"]
                department = students[roll]["department"]
            else:
                student_name = "Unknown"
                department = ""

            cv2.putText(
                frame,
                f"{student_name} ({roll})",
                (x, y-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0,255,0),
                2
            )

            if roll not in attendance_marked:

                attendance_marked.append(roll)

                with open("attendance.csv", "a", newline="") as f:

                    writer = csv.writer(f)

                    writer.writerow([
                        roll,
                        student_name,
                        department,
                        datetime.now().strftime("%Y-%m-%d"),
                        datetime.now().strftime("%H:%M:%S")
                    ])

        cv2.rectangle(frame, (x,y), (x+w,y+h), (255,0,0), 2)

    cv2.imshow("Attendance", frame)

    if cv2.waitKey(1) == 27:
        break

cam.release()
cv2.destroyAllWindows()