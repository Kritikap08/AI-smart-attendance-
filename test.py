import cv2

cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
face_detector = cv2.CascadeClassifier(cascade_path)
print("Empty?", face_detector.empty())
print("Path:", cascade_path)

cam = cv2.VideoCapture(0)
ret, frame = cam.read()
print("Frame received?", ret)

if ret:
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_detector.detectMultiScale(gray, 1.1, 4)
    print("Faces:", len(faces))
    cv2.imwrite("test_frame.jpg", frame)
    print("test_frame.jpg saved - isko khol ke dekho kaisi dikhti hai")

cam.release()