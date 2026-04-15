from ultralytics import YOLO
import cv2

model = YOLO("yolo26n.pt")
results = model.predict(source="0", show=True)