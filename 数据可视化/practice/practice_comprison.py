import csv
from datetime import datetime
import matplotlib.pyplot as plt


# 定义一个读取天气数据的函数，以减少重复代码
def get_weather_data(filename, dates_idx, high_idx, low_idx):
    """从CSV文件中获取日期、最高温和最低温"""
    dates, highs, lows = [], [], []

    with open(filename) as f:
        reader = csv.reader(f)
        header_row = next(reader)

        for row in reader:
            current_date = datetime.strptime(row[dates_idx], "%Y-%m-%d")
            try:
                high = int(row[high_idx])
                low = int(row[low_idx])
            except ValueError:
                print(f"Missing data for {current_date}")
            else:
                dates.append(current_date)
                highs.append(high)
                lows.append(low)
    return dates, highs, lows


file_dv = "数据可视化/death_valley_2021_simple.csv"
file_sk = "数据可视化/sitka_weather_2021_full.csv"

dates_sitka, highs_sitka, lows_sitka = get_weather_data(file_sk, 2, 7, 8)
dates_dv, highs_dv, lows_dv = get_weather_data(file_dv, 2, 4, 5)

all_temps = highs_sitka + lows_sitka + highs_dv + lows_dv
y_min = min(all_temps) - 10  # 留出一点下边距
y_max = max(all_temps) + 10  # 留出一点上边距

plt.style.use("seaborn-v0_8")  # 或者使用 'seaborn'
fig, ax = plt.subplots(2, 1, figsize=(10, 12))  # 创建2行1列的子图
# 绘制锡特卡数据 (在第一个子图 ax[0])
ax[0].plot(dates_sitka, highs_sitka, c="red", alpha=0.5)
ax[0].plot(dates_sitka, lows_sitka, c="blue", alpha=0.5)
ax[0].fill_between(dates_sitka, highs_sitka, lows_sitka, facecolor="blue", alpha=0.1)
ax[0].set_title(f"Sitka, AK - 2018", fontsize=20)
ax[0].set_ylabel("Temperature (F)", fontsize=14)
# 绘制死亡谷数据 (在第二个子图 ax[1])
ax[1].plot(dates_dv, highs_dv, c="red", alpha=0.5)
ax[1].plot(dates_dv, lows_dv, c="blue", alpha=0.5)
ax[1].fill_between(dates_dv, highs_dv, lows_dv, facecolor="blue", alpha=0.1)
ax[1].set_title(f"Death Valley, CA - 2018", fontsize=20)
ax[1].set_ylabel("Temperature (F)", fontsize=14)
ax[1].set_xlabel("", fontsize=16)

# ---------------- 应用统一的 Y 轴刻度 ----------------
ax[0].set_ylim(y_min, y_max)
ax[1].set_ylim(y_min, y_max)

# 格式化日期显示
fig.autofmt_xdate()

plt.show()
