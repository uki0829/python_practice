import csv
from datetime import datetime
import matplotlib.pyplot as plt


def get_weather_data(filename):
    """
    读取CSV文件,自动获取索引,并返回日期、最高温、最低温和气象站名称。
    """
    with open(filename) as f:
        reader = csv.reader(f)
        header_row = next(reader)

        # --- 1. 自动获取索引 (不再硬编码) ---
        try:
            date_index = header_row.index("DATE")
            high_index = header_row.index("TMAX")
            low_index = header_row.index("TMIN")
            name_index = header_row.index("NAME")
        except ValueError:
            print(f"Error: Missing expected column in {filename}")
            return None

        dates, highs, lows = [], [], []
        station_name = ""

        for row in reader:
            # --- 2. 自动获取气象站名称 ---
            if not station_name:
                station_name = row[name_index]

            current_date = datetime.strptime(row[date_index], "%Y-%m-%d")
            try:
                high = int(row[high_index])
                low = int(row[low_index])
            except ValueError:
                print(f"Missing data for {current_date}")
            else:
                dates.append(current_date)
                highs.append(high)
                lows.append(low)

    return {"dates": dates, "highs": highs, "lows": lows, "name": station_name}


# ---------------- 主程序部分 ----------------

# 文件列表
filenames = [
    "数据可视化/death_valley_2021_simple.csv",
    "数据可视化/sitka_weather_2021_full.csv",
]

# 存储处理后的数据
data_list = []

# 循环处理每个文件
for filename in filenames:
    data = get_weather_data(filename)
    if data:
        data_list.append(data)

# --- 3. 计算统一的 Y 轴范围 ---
# 将所有地点的所有温度放在一个列表中，找出全局最大和最小值
all_temps = []
for data in data_list:
    all_temps.extend(data["highs"])
    all_temps.extend(data["lows"])

# 设置 Y 轴限制 (上下各留一点空间)
y_min = min(all_temps) - 10
y_max = max(all_temps) + 10

# --- 绘图 ---
plt.style.use("seaborn-v0_8")
# 根据文件数量创建子图 (这里是2个文件，所以是2行1列)
fig, axs = plt.subplots(len(data_list), 1, figsize=(10, 12), sharex=True)

for i, data in enumerate(data_list):
    ax = axs[i]

    # 绘制最高温和最低温
    ax.plot(data["dates"], data["highs"], c="red", alpha=0.5)
    ax.plot(data["dates"], data["lows"], c="blue", alpha=0.5)
    ax.fill_between(
        data["dates"], data["highs"], data["lows"], facecolor="blue", alpha=0.1
    )

    # --- 4. 使用自动获取的名称作为标题 ---
    ax.set_title(data["name"].lower().title(), fontsize=20)

    ax.set_ylabel("Temperature (F)", fontsize=14)

    # --- 关键：应用统一的 Y 轴刻度 ---
    ax.set_ylim(y_min, y_max)

# 通用设置
plt.xlabel("", fontsize=16)
fig.autofmt_xdate()

plt.show()
