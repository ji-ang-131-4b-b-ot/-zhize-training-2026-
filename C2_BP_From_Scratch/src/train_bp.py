from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt


# ==================================================
# 1. 准备数据
# ==================================================

# 在 -2 到 2 之间生成 100 个输入值
# reshape(-1, 1) 将数据整理为 100 行、1 列
x = np.linspace(-2, 2, 100).reshape(-1, 1)

# 根据 y = x² 计算真实值
y = x ** 2


# ==================================================
# 2. 初始化网络参数
# ==================================================

# 固定随机种子，方便重复实验
np.random.seed(42)

hidden_size = 16

# 输入层 → 隐藏层
w1 = np.random.randn(1, hidden_size) * 0.3
b1 = np.zeros((1, hidden_size))

# 隐藏层 → 输出层
w2 = np.random.randn(hidden_size, 1) * 0.3
b2 = np.zeros((1, 1))


# ==================================================
# 3. 设置训练参数
# ==================================================

learning_rate = 0.01
epochs = 8000

# 保存不同训练阶段的预测结果，用于画图
snapshot_steps = {0, 100, 1000, 8000}
snapshots = {}


# ==================================================
# 4. 开始训练
# ==================================================

for epoch in range(epochs + 1):

    # ---------- 前向传播 ----------

    # 输入层 → 隐藏层
    z1 = x @ w1 + b1

    # 非线性激活
    a1 = np.tanh(z1)

    # 隐藏层 → 输出层，得到预测值
    prediction = a1 @ w2 + b2

    # ---------- 计算损失 ----------

    error = prediction - y
    loss = np.mean(error ** 2)

    # 记录不同阶段的预测曲线
    if epoch in snapshot_steps:
        snapshots[epoch] = prediction.copy()

    if epoch % 1000 == 0:
        print(f"训练次数：{epoch:5d}，损失：{loss:.6f}")

    # 已经完成指定次数的参数更新，不再继续更新
    if epoch == epochs:
        break

    # ---------- 反向传播：手动计算梯度 ----------

    sample_count = len(x)

    # 损失对预测值的梯度
    grad_prediction = 2 * error / sample_count

    # 输出层参数的梯度
    grad_w2 = a1.T @ grad_prediction
    grad_b2 = np.sum(grad_prediction, axis=0, keepdims=True)

    # 将梯度继续传回隐藏层
    grad_a1 = grad_prediction @ w2.T

    # tanh 的导数：1 - tanh²(z1)
    grad_z1 = grad_a1 * (1 - a1 ** 2)

    # 隐藏层参数的梯度
    grad_w1 = x.T @ grad_z1
    grad_b1 = np.sum(grad_z1, axis=0, keepdims=True)

    # ---------- 根据梯度更新参数 ----------

    w1 -= learning_rate * grad_w1
    b1 -= learning_rate * grad_b1
    w2 -= learning_rate * grad_w2
    b2 -= learning_rate * grad_b2


# ==================================================
# 5. 绘制不同阶段的拟合结果
# ==================================================

images_dir = Path(__file__).resolve().parents[1] / "images"
images_dir.mkdir(parents=True, exist_ok=True)

plt.figure(figsize=(9, 6))

# 真实曲线
plt.plot(x[:, 0], y[:, 0], "k--", linewidth=2, label="True: y = x^2")

# 不同训练阶段的预测曲线
for step in sorted(snapshots):
    plt.plot(
        x[:, 0],
        snapshots[step][:, 0],
        label=f"Step {step}"
    )

plt.title("BP Neural Network: Curve Fitting")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.grid(True)

save_path = images_dir / "bp_fitting.png"
plt.savefig(save_path, dpi=150, bbox_inches="tight")
plt.close()

print("训练完成！")
print(f"拟合结果已保存到：{save_path}")