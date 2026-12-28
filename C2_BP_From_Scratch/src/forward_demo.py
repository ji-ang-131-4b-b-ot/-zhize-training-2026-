import numpy as np

x = np.array([-2, -1, 0, 1, 2])

# 暂时手动指定参数
w = 0.5
b = 1.0

# 前向计算：得到模型的预测值
prediction = x * w + b

# 真实值
target = x ** 2

print("输入 x：", x)
print("模型预测：", prediction)
print("真实答案：", target)
# 计算每个预测值与真实值的差
error = prediction - target

# 对差值平方，再求平均
loss = np.mean(error ** 2)

print("预测误差：", error)
print("均方误差：", loss)

# 计算当前参数对应的梯度
grad_w = 2 * np.mean(error * x)
grad_b = 2 * np.mean(error)

print("w 的梯度：", grad_w)
print("b 的梯度：", grad_b)

# 按照梯度更新参数
learning_rate = 0.1

w = w - learning_rate * grad_w
b = b - learning_rate * grad_b

print("更新后的 w：", w)
print("更新后的 b：", b)

# 使用新参数重新预测并计算损失
new_prediction = x * w + b
new_loss = np.mean((new_prediction - target) ** 2)

print("更新后的预测：", new_prediction)
print("更新后的损失：", new_loss)