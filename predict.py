from ultralytics import YOLO  # for YOLOv8-style usage


model = YOLO(r"C:\Users\HP\Desktop\yolo111\runs\detect\train\weights\best.pt")

result=model.predict(r"C:\Users\HP\Desktop\yolo111\dataset\images\train\43.jpg",conf=0.25)
