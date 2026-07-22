import cv2
import os

def capture_faces(student_id):

    if not os.path.exists("dataset"):
        os.makedirs("dataset")

    cam = cv2.VideoCapture(0)

    face_detector = cv2.CascadeClassifier(
        "haarcascade_frontalface_default.xml"
    )

    count = 0

    while True:

        ret, frame = cam.read()

        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = face_detector.detectMultiScale(
            gray,
            1.3,
            5
        )

        for (x, y, w, h) in faces:

            count += 1

            cv2.imwrite(
                f"dataset/User.{student_id}.{count}.jpg",
                gray[y:y+h, x:x+w]
            )

            cv2.rectangle(
                frame,
                (x, y),
                (x+w, y+h),
                (255, 0, 0),
                2
            )

        cv2.imshow("Capture Face", frame)

        if count >= 5:
            break

        if cv2.waitKey(1) == 27:
            break

    cam.release()
    cv2.destroyAllWindows()