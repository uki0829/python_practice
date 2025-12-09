from pathlib import Path
import csv
import matplotlib.pyplot as plt
from datetime import datetime

path = Path("数据可视化/death_valley_2021_simple.csv")
lines = path.read_text().splitlines()  # this will read the file and create a list
reader = csv.reader(lines)
header_row = next(reader)

# for index, column_header in enumerate(header_row):
#     print(index, column_header)

dates, highs, lows = [], [], []
for row in reader:
    current_date = datetime.strptime(row[2], "%Y-%m-%d")
    """use this code block to filter error"""
    try:
        high = int(row[3])
        low = int(row[4])
    except ValueError:
        print(f"Missing data for {current_date}")
    else:
        dates.append(current_date)
        highs.append(high)
        lows.append(low)
plt.style.use("seaborn-v0_8")
fig, ax = plt.subplots()
ax.plot(dates, highs, color="red", alpha=0.5)
ax.plot(dates, lows, color="blue", alpha=0.5)
title = "Daily High and Low Temperature, 2021 Death Valley"
ax.set_title(title, fontsize=20)
ax.set_xlabel("", fontsize=16)
plt.fill_between(dates, highs, lows, facecolor="blue", alpha=0.1)
plt.show()
