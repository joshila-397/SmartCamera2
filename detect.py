from ultralytics import YOLO
model = YOLO("yolov8n.pt")
results = model("josh1.jpg")
results[0].save("result.jpg")