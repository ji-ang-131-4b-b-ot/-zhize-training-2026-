
from ultralytics import YOLO

# 加载 YOLOv8 预训练模型
model = YOLO("yolov8n.pt")

# 开始训练行人检测模型
model.train(
    data="Person-Only-Dataset/data.yaml",
    epochs=50,
    imgsz=640,
    batch=8,
    workers=4,
    device=0,
    project="runs/person",
    name="person_v1"
)

print("行人检测模型训练完成！")
