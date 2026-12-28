import numpy as np

# 在 -2 到 2 之间，包含两端，均匀取 5 个数
x = np.linspace(-2, 2, 5)

# 对每个 x 求平方，得到对应的正确答案
y = x ** 2

print("输入 x：", x)
print("真实 y：", y)