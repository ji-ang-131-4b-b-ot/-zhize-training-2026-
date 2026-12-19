import torch
from torch import nn
from torchvision import datasets, transforms
from torch.utils.data import DataLoader
from pathlib import Path

# 找到 C1_MNIST_Comparison 文件夹下的 data 目录
data_dir = Path(__file__).resolve().parents[1] / "data"

# 加载训练集
train_data = datasets.MNIST(
    root=data_dir,
    train=True,
    download=False,
    transform=transforms.ToTensor()
)

train_loader = DataLoader(
    train_data,
    batch_size=64,
    shuffle=True
)

# 加载测试集
test_data = datasets.MNIST(
    root=data_dir,
    train=False,
    download=False,
    transform=transforms.ToTensor()
)

test_loader = DataLoader(
    test_data,
    batch_size=64,
    shuffle=False
)

# 搭建 MLP 模型
model = nn.Sequential(
    nn.Conv2d(1, 32, kernel_size=3, padding=1),
    nn.ReLU(),
    nn.MaxPool2d(2),

    nn.Conv2d(32, 64, kernel_size=3, padding=1),
    nn.ReLU(),
    nn.MaxPool2d(2),

    nn.Flatten(),
    nn.Linear(64 * 7 * 7, 128),
    nn.ReLU(),
    nn.Linear(128, 10)
)

# 定义损失函数和优化器
loss_fn = nn.CrossEntropyLoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.1)

# 用于记录每一轮的平均训练损失
loss_history = []

# 训练 5 轮
epochs = 5

for epoch in range(epochs):
    model.train()

    total_loss = 0.0
    total_samples = 0

    for images, labels in train_loader:
        # 前向传播
        outputs = model(images)

        # 计算损失
        loss = loss_fn(outputs, labels)

        # 清除旧梯度、反向传播、更新参数
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        # 累计损失
        batch_size = labels.size(0)
        total_loss += loss.item() * batch_size
        total_samples += batch_size

    # 计算并记录这一轮的平均损失
    avg_loss = total_loss / total_samples
    loss_history.append(avg_loss)

    print(f"第 {epoch + 1} 轮，平均训练损失：{avg_loss:.4f}")

print("训练完成！")

# 使用测试集评估模型
model.eval()

correct = 0
total = 0

with torch.no_grad():
    for images, labels in test_loader:
        outputs = model(images)
        predictions = outputs.argmax(dim=1)

        correct += (predictions == labels).sum().item()
        total += labels.size(0)

accuracy = correct / total * 100

print(f"测试图片总数：{total}")
print(f"预测正确数量：{correct}")
print(f"测试准确率：{accuracy:.2f}%")
print("各轮训练损失：", loss_history)
import matplotlib.pyplot as plt

# 创建保存图片的文件夹
images_dir = Path(__file__).resolve().parents[1] / "images"
images_dir.mkdir(parents=True, exist_ok=True)

# 绘制每一轮的平均训练损失
plt.figure(figsize=(8, 5))
plt.plot(range(1, epochs + 1), loss_history, marker="o")
plt.title("CNN Training Loss")
plt.xlabel("Epoch")
plt.ylabel("Average Loss")
plt.xticks(range(1, epochs + 1))
plt.grid(True)

# 保存曲线图片
save_path = images_dir / "cnn_loss.png"
plt.savefig(save_path, dpi=150, bbox_inches="tight")
plt.close()

print(f"损失曲线已保存到：{save_path}")