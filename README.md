# -zhize-training-2026-
 A.1 文件统计脚本

源码位置：`A1_Base_and_AI_Tool/src/count_files.py`

功能：递归统计仓库内的文件数量，跳过 `.git`、`.venv` 和 `__pycache__` 目录。

环境：Ubuntu 22.04、Python 3.10、uv。脚本仅使用 Python 标准库。

运行方法

首次使用时，在仓库根目录执行 `uv venv --python 3.10` 创建虚拟环境。

每次重新打开终端后，进入仓库根目录，依次执行：

1. `source .venv/bin/activate`
2. `python A1_Base_and_AI_Tool/src/count_files.py`

程序会输出统计目录和文件总数。
 B.2 YOLO 行人检测项目
1. 项目目标
使用 YOLOv8 训练行人检测模型，
实现图片中的行人识别和目标框定位。
2. 数据集
- B2-YOLO-dataset：原始数据集
- B2-YOLO-new dataest：整理后的数据集
- Person-Only-Dataset：筛选后的行人数据集
- my_test_images：自定义测试图片
3. 主要代码
- scripts/train_person.py：行人检测模型训练
- scripts/train.py：模型训练
- scripts/filter_person.py：行人类别筛选
- scripts/audit_dataset.py：数据集检查
 4. 模型
YOLOv8n 预训练模型
5. 实验内容
- 数据集整理与检查
- YOLO 模型训练
- 模型验证
- 自定义图片预测
- 置信度阈值对比
- IoU 与 NMS 原理学习
- 混淆矩阵和性能曲线分析
 6. 实验结果
已完成行人检测模型训练与预测。
通过调整图片分辨率和置信度阈值，
比较不同参数下的检测效果。

验证结果中，mAP50 为 0.805。