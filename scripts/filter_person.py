
from pathlib import Path
import shutil

# 原始数据集
SOURCE = Path("B2-YOLO-new dataest")

# 新数据集，不覆盖原始数据
OUTPUT = Path("Person-Only-Dataset")

# Pedestrian、Person、person 对应的原始类别编号
PERSON_IDS = {11, 12, 32}

IMAGE_EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".bmp", ".webp"
}

if OUTPUT.exists():
    raise FileExistsError(
        f"{OUTPUT} 已存在。请先检查旧结果，不要直接覆盖。"
    )

total_images = 0
total_person_boxes = 0

for split in ["train", "valid", "test"]:

    image_dir = SOURCE / split / "images"
    label_dir = SOURCE / split / "labels"

    new_image_dir = OUTPUT / split / "images"
    new_label_dir = OUTPUT / split / "labels"

    new_image_dir.mkdir(parents=True)
    new_label_dir.mkdir(parents=True)

    image_count = 0
    person_count = 0

    for image_path in image_dir.iterdir():

        if image_path.suffix.lower() not in IMAGE_EXTENSIONS:
            continue

        # 复制原始图片
        shutil.copy2(image_path, new_image_dir / image_path.name)
        image_count += 1

        old_label = label_dir / f"{image_path.stem}.txt"
        new_label = new_label_dir / f"{image_path.stem}.txt"

        new_lines = []

        if old_label.exists():
            for line in old_label.read_text(
                encoding="utf-8"
            ).splitlines():

                parts = line.split()

                if len(parts) < 5:
                    continue

                class_id = int(float(parts[0]))

                if class_id in PERSON_IDS:
                    # 统一为 person，类别编号改为 0
                    parts[0] = "0"
                    new_lines.append(" ".join(parts))
                    person_count += 1

        # 没有人的图片也保留，生成空标签文件
        new_label.write_text(
            "\n".join(new_lines),
            encoding="utf-8"
        )

    total_images += image_count
    total_person_boxes += person_count

    print(
        f"{split}: {image_count} 张图片，"
        f"{person_count} 个行人标注框"
    )

# 生成新的 YOLO 配置
yaml_content = """path: .
train: train/images
val: valid/images
test: test/images

nc: 1
names: ['person']
"""

(OUTPUT / "data.yaml").write_text(
    yaml_content,
    encoding="utf-8"
)

print("\n===== 整理完成 =====")
print("总图片数：", total_images)
print("总行人标注框：", total_person_boxes)
print("新数据集位置：", OUTPUT.resolve())
print("类别：person")
