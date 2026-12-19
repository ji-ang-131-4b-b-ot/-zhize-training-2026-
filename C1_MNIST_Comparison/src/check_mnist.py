
import torch
from torchvision import datasets, transforms

# 1. 设置图片转换方式
transform = transforms.ToTensor()

# 2. 下载并读取 MNIST 训练集
train_dataset = datasets.MNIST(
    root="./C1_MNIST_Comparison/data",
    train=True,
    download=True,
    transform=transform
)

# 3. 下载并读取 MNIST 测试集
test_dataset = datasets.MNIST(
    root="./C1_MNIST_Comparison/data",
    train=False,
    download=True,
    transform=transform
)

# 4. 查看数据集信息
print("MNIST 数据集加载成功！")
print("训练集数量：", len(train_dataset))
print("测试集数量：", len(test_dataset))

# 5. 查看一张图片
image, label = train_dataset[0]

print("图片形状：", image.shape)
print("数字标签：", label)
print("像素最小值：", image.min().item())
print("像素最大值：", image.max().item())
