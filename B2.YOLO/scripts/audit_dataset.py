
from pathlib import Path
import csv

ROOT = Path("Person-Only-Dataset")
SPLITS = ["train", "valid", "test"]

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

report = []

for split in SPLITS:
    image_dir = ROOT / split / "images"
    label_dir = ROOT / split / "labels"

    if not image_dir.exists() or not label_dir.exists():
        print(f"[缺少目录] {split}")
        continue

    images = {
        p.stem: p for p in image_dir.iterdir()
        if p.suffix.lower() in IMAGE_EXTENSIONS
    }

    labels = {
        p.stem: p for p in label_dir.glob("*.txt")
    }

    for name, image_path in images.items():
        label_path = labels.get(name)

        if label_path is None:
            report.append([split, name, "缺少TXT"])
            continue

        content = label_path.read_text(
            encoding="utf-8"
        ).strip()

        if not content:
            report.append([split, name, "空标注"])
            continue

        for line_number, line in enumerate(
            content.splitlines(), 1
        ):
            parts = line.split()

            if len(parts) != 5:
                report.append([
                    split, name,
                    f"第{line_number}行格式错误"
                ])
                continue

            try:
                cls = int(parts[0])
                x, y, w, h = map(float, parts[1:])
            except ValueError:
                report.append([
                    split, name,
                    f"第{line_number}行存在非数字"
                ])
                continue

            if cls != 0:
                report.append([
                    split, name,
                    f"第{line_number}行类别不是0"
                ])

            if not all(0 <= v <= 1 for v in [x, y, w, h]):
                report.append([
                    split, name,
                    f"第{line_number}行坐标超出范围"
                ])

    for name in labels.keys() - images.keys():
        report.append([split, name, "TXT没有对应图片"])

output = Path("dataset_audit_report.csv")

with output.open("w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["数据集", "文件名", "检查结果"])
    writer.writerows(report)

print("\n========== 数据集检查完成 ==========")
print("问题总数：", len(report))
print("检查报告：", output.resolve())

for split in SPLITS:
    count = sum(1 for item in report if item[0] == split)
    print(f"{split}: {count} 个待检查问题")
