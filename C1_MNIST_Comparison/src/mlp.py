import torch
from torch import nn

model = nn.Sequential(
    nn.Flatten(),
    nn.Linear(784, 128),
    nn.ReLU(),
    nn.Linear(128, 10)
)

print(model)

x = torch.rand(1, 1, 28, 28)
output = model(x)

print("输入形状：", x.shape)
print("输出形状：", output.shape)
print("输出结果：", output)