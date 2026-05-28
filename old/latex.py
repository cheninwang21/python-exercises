import matplotlib.pyplot as plt

# 提供的 P-R 数据
TP = [1, 2, 2, 3, 4, 4, 5, 5, 5, 5]  # 真阳性数
P = [1, 2, 2/3, 3/4, 4/5, 2/3, 5/7, 5/8, 5/9, 1/2]  # 查准率
R = [1/5, 2/5, 2/5, 3/5, 4/5, 4/5, 1, 1, 1, 1]  # 查全率

# 绘制 P-R 曲线
plt.figure(figsize=(8, 6))
plt.plot(P, R, marker='o', linestyle='-', color='blue')
plt.title('Precision-Recall Curve')
plt.xlabel('Precision')
plt.ylabel('Recall')
plt.xlim(0, 1)
plt.ylim(0, 1)
plt.grid(True)
plt.axhline(y=0, color='k', linestyle='--', lw=0.5)
plt.axvline(x=0, color='k', linestyle='--', lw=0.5)

# 添加每个点的标签
for i in range(len(P)):
    plt.text(P[i], R[i], f'({P[i]:.2f}, {R[i]:.2f})')

plt.show()
