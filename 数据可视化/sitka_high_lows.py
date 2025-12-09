from pathlib import Path
import csv
from datetime import datetime
import matplotlib.pyplot as plt

path = Path("数据可视化/sitka_weather_2021_simple.csv")
lines = path.read_text().splitlines()

reader = csv.reader(lines)
header_row = next(reader)
highs = []
dates = []
lows = []
for row in reader:
    high = int(row[4])
    low = int(row[5])
    highs.append(high)
    lows.append(low)
    current_date = datetime.strptime(row[2], "%Y-%m-%d")
    dates.append(current_date)

# plot the graph
plt.style.use("seaborn-v0_8")
fig, ax = plt.subplots()
ax.plot(dates, highs, color="red", alpha=0.5)
ax.plot(dates, lows, color="blue", alpha=0.5)
ax.set_title("Daily high and low temperatures, 2021", fontsize=24)
ax.set_xlabel("", fontsize=16)
fig.autofmt_xdate()
ax.set_ylabel("Temperature (F)", fontsize=16)
ax.tick_params(labelsize=16)
plt.fill_between(dates, highs, lows, facecolor="blue", alpha=0.1)
plt.show()
