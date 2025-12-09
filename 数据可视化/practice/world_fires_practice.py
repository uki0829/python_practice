import plotly.express as px
from pathlib import Path
import csv
import pandas as pd

path = Path("数据可视化/eq_data/world_fires_1_day.csv")
try:
    contents = path.read_text().splitlines()
except:
    contents = path.read_text(encoding="utf-8")

reader = csv.reader(contents)
header_row = next(reader)
for row, col in enumerate(header_row):
    print(row, col)
brightness, lons, lats = [], [], []

for row in reader:
    try:
        bn = float(row[2])
        lon = float(row[1])
        lat = float(row[0])
    except ValueError:
        print("Missing value")
    brightness.append(bn)
    lons.append(lon)
    lats.append(lat)
print(brightness[:2])
print(lats[:5])
print(lons[:10])

data = pd.DataFrame(
    data=zip(lats, lons, brightness), columns=["latitude", "longtitude", "brightness"]
)
data.head()

fig = px.scatter(
    data,
    x="longtitude",
    y="latitude",
    range_x=[-200, 200],
    range_y=[-90, 90],
    width=800,
    height=800,
    title="全球火灾散点图",
    size="brightness",
    size_max=10,
    color="brightness",
    color_continuous_scale="hot",
    hover_name="brightness",
)
fig.write_html("global_fires.html")
fig.show()
