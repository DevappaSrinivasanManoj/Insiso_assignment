from fastapi import FastAPI, UploadFile, File
from ultralytics import YOLO
from PIL import Image
import io

# Initialize FastAPI app
app = FastAPI(title="YOLOv8 Object Detection API")

# Load YOLOv8 model (nano version - light and CPU-friendly)
model = YOLO('yolov8n.pt')

@app.post("/detect")
async def detect(file: UploadFile = File(...)):
    # Read image bytes
    contents = await file.read()
    image = Image.open(io.BytesIO(contents)).convert("RGB")

    # Run inference (force CPU to be safe)
    results = model.predict(image, device='cpu')

    detections = []
    for r in results:
        boxes = r.boxes
        for box in boxes:
            cls_id = int(box.cls[0])
            conf = float(box.conf[0])
            xyxy = box.xyxy[0].tolist()
            detections.append({
                "class": model.names[cls_id],
                "confidence": round(conf, 3),
                "bbox": [round(x, 2) for x in xyxy]
            })
    return {"detections": detections}