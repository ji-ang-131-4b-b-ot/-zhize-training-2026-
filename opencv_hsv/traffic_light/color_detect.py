
import cv2
import numpy as np
from pathlib import Path

# =====================================
# 1. 路径配置
# =====================================

BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "images"
OUTPUT_DIR = BASE_DIR / "results"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# =====================================
# 2. 设置 HSV 颜色范围
# =====================================

# 红色范围（红色分布在 HSV 色相两端）
lower_red1 = np.array([0, 80, 80])
upper_red1 = np.array([10, 255, 255])

lower_red2 = np.array([170, 80, 80])
upper_red2 = np.array([179, 255, 255])

# 黄色范围
lower_yellow = np.array([15, 60, 60])
upper_yellow = np.array([35, 255, 255])

# 绿色范围
lower_green = np.array([35, 60, 60])
upper_green = np.array([90, 255, 255])

# =====================================
# 3. 设置几何筛选参数
# =====================================

MIN_AREA = 500
MIN_RATIO = 0.65
MAX_RATIO = 1.5
MIN_CIRCULARITY = 0.55

# 形态学处理卷积核
kernel = np.ones((5, 5), np.uint8)


# =====================================
# 4. 轮廓提取与几何筛选
# =====================================

def detect_contours(mask):

    contours, _ = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    filtered = []

    for c in contours:

        # 计算轮廓面积
        area = cv2.contourArea(c)

        if area < MIN_AREA:
            continue

        # 获取外接矩形
        x, y, w, h = cv2.boundingRect(c)

        if h == 0:
            continue

        # 计算宽高比
        ratio = w / h

        if not (MIN_RATIO <= ratio <= MAX_RATIO):
            continue

        # 计算周长
        perimeter = cv2.arcLength(c, True)

        if perimeter == 0:
            continue

        # 计算圆形度
        circularity = (
            4 * np.pi * area / (perimeter ** 2)
        )

        if circularity < MIN_CIRCULARITY:
            continue

        filtered.append(c)

    return filtered


# =====================================
# 5. 绘制检测框
# =====================================

def draw_boxes(result, contours, label, color):

    for c in contours:

        x, y, w, h = cv2.boundingRect(c)

        # 绘制矩形框
        cv2.rectangle(
            result,
            (x, y),
            (x + w, y + h),
            color,
            3
        )

        # 添加颜色标签
        cv2.putText(
            result,
            label,
            (x, max(y - 10, 20)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            color,
            2
        )


# =====================================
# 6. 单张图片检测
# =====================================

def process_image(image_path):

    # 读取图片
    img = cv2.imread(str(image_path))

    if img is None:
        print(f"图片读取失败：{image_path}")
        return

    # 创建独立结果文件夹
    image_output = OUTPUT_DIR / image_path.stem
    image_output.mkdir(parents=True, exist_ok=True)

    # BGR 转换为 HSV
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # =================================
    # 6.1 提取红色
    # =================================

    red_mask1 = cv2.inRange(
        hsv, lower_red1, upper_red1
    )

    red_mask2 = cv2.inRange(
        hsv, lower_red2, upper_red2
    )

    red_mask = cv2.bitwise_or(
        red_mask1, red_mask2
    )

    # =================================
    # 6.2 提取黄色
    # =================================

    yellow_mask = cv2.inRange(
        hsv, lower_yellow, upper_yellow
    )

    # =================================
    # 6.3 提取绿色
    # =================================

    green_mask = cv2.inRange(
        hsv, lower_green, upper_green
    )

    # =================================
    # 6.4 形态学处理
    # =================================

    red_mask = cv2.morphologyEx(
        red_mask, cv2.MORPH_OPEN, kernel
    )

    red_mask = cv2.morphologyEx(
        red_mask, cv2.MORPH_CLOSE, kernel
    )

    yellow_mask = cv2.morphologyEx(
        yellow_mask, cv2.MORPH_OPEN, kernel
    )

    yellow_mask = cv2.morphologyEx(
        yellow_mask, cv2.MORPH_CLOSE, kernel
    )

    green_mask = cv2.morphologyEx(
        green_mask, cv2.MORPH_OPEN, kernel
    )

    green_mask = cv2.morphologyEx(
        green_mask, cv2.MORPH_CLOSE, kernel
    )

    # =================================
    # 6.5 保存三种颜色掩膜
    # =================================

    cv2.imwrite(
        str(image_output / "red_mask.jpg"),
        red_mask
    )

    cv2.imwrite(
        str(image_output / "yellow_mask.jpg"),
        yellow_mask
    )

    cv2.imwrite(
        str(image_output / "green_mask.jpg"),
        green_mask
    )

    # =================================
    # 6.6 提取并筛选轮廓
    # =================================

    red_contours = detect_contours(red_mask)

    yellow_contours = detect_contours(yellow_mask)

    green_contours = detect_contours(green_mask)

    # =================================
    # 6.7 保存三种颜色轮廓图
    # =================================

    red_contour_img = img.copy()
    yellow_contour_img = img.copy()
    green_contour_img = img.copy()

    cv2.drawContours(
        red_contour_img,
        red_contours,
        -1,
        (0, 0, 255),
        2
    )

    cv2.drawContours(
        yellow_contour_img,
        yellow_contours,
        -1,
        (0, 255, 255),
        2
    )

    cv2.drawContours(
        green_contour_img,
        green_contours,
        -1,
        (0, 255, 0),
        2
    )

    cv2.imwrite(
        str(image_output / "red_contours.jpg"),
        red_contour_img
    )

    cv2.imwrite(
        str(image_output / "yellow_contours.jpg"),
        yellow_contour_img
    )

    cv2.imwrite(
        str(image_output / "green_contours.jpg"),
        green_contour_img
    )

    # =================================
    # 6.8 绘制最终检测框
    # =================================

    result = img.copy()

    draw_boxes(
        result,
        red_contours,
        "RED",
        (0, 0, 255)
    )

    draw_boxes(
        result,
        yellow_contours,
        "YELLOW",
        (0, 255, 255)
    )

    draw_boxes(
        result,
        green_contours,
        "GREEN",
        (0, 255, 0)
    )

    # =================================
    # 6.9 保存最终结果
    # =================================

    cv2.imwrite(
        str(image_output / "original.jpg"),
        img
    )

    cv2.imwrite(
        str(image_output / "final_result.jpg"),
        result
    )

    # =================================
    # 6.10 输出检测信息
    # =================================

    print(f"\n图片：{image_path.name}")

    print(f"红色区域数量：{len(red_contours)}")

    print(f"黄色区域数量：{len(yellow_contours)}")

    print(f"绿色区域数量：{len(green_contours)}")

    print(f"结果位置：{image_output}")


# =====================================
# 7. 批量处理图片
# =====================================

image_extensions = [
    "*.jpg",
    "*.jpeg",
    "*.png",
    "*.bmp"
]

image_paths = []

for extension in image_extensions:

    image_paths.extend(
        IMAGE_DIR.glob(extension)
    )

# 排序，方便查看处理顺序
image_paths = sorted(image_paths)

if not image_paths:
    raise FileNotFoundError(
        "images 文件夹中没有找到图片！"
    )

print(f"共找到 {len(image_paths)} 张图片")

for image_path in image_paths:

    process_image(image_path)

print("\n全部图片检测完成！")

