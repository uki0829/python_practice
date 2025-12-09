from die import Die
import matplotlib.pyplot as plt

die_1 = Die()
die_2 = Die()

# 掷骰子 1000 次
results = [die_1.roll() + die_2.roll() for _ in range(1000)]

# 分析结果频率
max_result = die_1.num_sides + die_2.num_sides
x_values = range(2, max_result + 1)
frequencies = [results.count(value) for value in x_values]

# 可视化
plt.style.use("seaborn-v0_8")
plt.bar(x_values, frequencies)

plt.title("Rolling two D6 dice 1000 times", fontsize=14)
plt.xlabel("Result", fontsize=12)
plt.ylabel("Frequency", fontsize=12)

plt.show()
