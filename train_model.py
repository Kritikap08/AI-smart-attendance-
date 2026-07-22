import cv2
import os
import numpy as np
from PIL import Image

# LBPH Face Recognizer
recognizer = cv2.face.LBPHFaceRecognizer_create()

dataset_path = "dataset"

face_samples = []
ids = []

for image_name in os.listdir(dataset_path):

    image_path = os.path.join(dataset_path, image_name)

    gray_img = Image.open(image_path).convert("L")
    img_numpy = np.array(gray_img, "uint8")

    student_id = int(image_name.split(".")[1])

    face_samples.append(img_numpy)
    ids.append(student_id)

print("Training Started...")

recognizer.train(face_samples, np.array(ids))

recognizer.write("trainer.yml")

print("Training Completed Successfully!")