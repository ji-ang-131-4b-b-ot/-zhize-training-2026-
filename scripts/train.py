
from ultralytics import YOLO

# 加载 YOLOv8n 预训练模型
model = YOLO("yolov8n.pt")

# 使用 NVIDIA GPU 开始训练
model.train(
    data="B2-YOLO-dataset/data.yaml",
    epochs=30,
    imgsz=640,
    batch=8,
    workers=4,
    device=0,
    project="runs",
    name="B2_first_train"
)

print("YOLOv8 训练完成！")
