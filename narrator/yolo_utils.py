from ultralytics import YOLO

model = YOLO("yolov8m.pt")  # better accuracy

def detect_objects(image_path):
    results = model(image_path)

    objects = []

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            label = model.names[cls]
            objects.append(label)

    return list(set(objects))