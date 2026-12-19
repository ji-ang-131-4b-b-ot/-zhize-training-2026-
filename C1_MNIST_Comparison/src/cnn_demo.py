import torch
from torch import nn

# 模拟一批 64 张 MNIST 图片
images = torch.rand(64, 1, 28, 28)

# 输入 1 个通道，输出 16 个通道
conv = nn.Conv2d(
    in_channels=1,
    out_channels=16,
    kernel_size=3,
    padding=1
)

outputs = conv(images)

print("输入形状：", images.shape)
print("卷积后形状：", outputs.shape)
pool = nn.MaxPool2d(kernel_size=2, stride=2)

pooled_outputs = pool(outputs)

print("池化后形状：", pooled_outputs.shape)
# 展平：保留批次维度，把每张图的特征排成一行
flatten = nn.Flatten()
flat_outputs = flatten(pooled_outputs)

print("展平后形状：", flat_outputs.shape)

# 全连接层：每张图输出 10 个类别分数
classifier = nn.Linear(16 * 14 * 14, 10)
scores = classifier(flat_outputs)

print("分类分数形状：", scores.shape)
print("卷积核参数形状：", conv.weight.shape)
print("第 1 个卷积核的参数：")
print(conv.weight[0, 0])