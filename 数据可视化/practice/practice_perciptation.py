import csv
from datetime import datetime
from pathlib import Path
import matplotlib.pyplot as plt

path = Path("数据可视化/sitka_weather_2021_full.csv")
lines = path.read_text().splitlines()

reader = csv.reader(lines)
header_row = next(reader)

for index, column_header in enumerate(header_row):
    print(index, column_header)
date, prcps = [], []
for row in reader:
    current_date = datetime.strptime(row[2], "%Y-%m-%d")
    try:
        prcp = float(row[5])
    except ValueError:
        print(f"Missing value in {current_date}")

    else:
        date.append(current_date)
        prcps.append(prcp)

plt.style.use("seaborn-v0_8")
fig, ax = plt.subplots()
ax.plot(date, prcps, color="blue", alpha=0.5)
ax.set_title("Sitka Precipitation graph", fontsize=20)
ax.set_xlabel("", fontsize=16)
ax.set_ylabel("Precipitation", fontsize=16)
fig.autofmt_xdate()
ax.tick_params(labelsize=16)
plt.show()
