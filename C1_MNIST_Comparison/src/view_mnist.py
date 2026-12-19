
import matplotlib.pyplot as plt
from torchvision import datasets, transforms

dataset = datasets.MNIST(
    root="./C1_MNIST_Comparison/data",
    train=True,
    download=False,
    transform=transforms.ToTensor()
)

# 取出前9张图片
fig, axes = plt.subplots(3, 3, figsize=(6, 6))

for i, ax in enumerate(axes.flat):
    image, label = dataset[i]

    ax.imshow(image.squeeze(), cmap="gray")
    ax.set_title(f"Label: {label}")
    ax.axis("off")

plt.tight_layout()
plt.show()
