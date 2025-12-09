import plotly.express as px
from pathlib import Path
import json
import pandas as pd

# this line will tell you the variety of color palatte
px.colors.named_colorscales()
# converting info to strings
path = Path("数据可视化/eq_data/eq_data_30_day_m1.geojson")
try:
    contents = path.read_text()
except:
    contents = path.read_text(encoding="utf-8")

all_eq_data = json.loads(contents)
all_eq_dicts = all_eq_data["features"]
print(len(all_eq_dicts))
mags, titles, lons, lats = [], [], [], []
for eq_dict in all_eq_dicts:
    # find the key and value pair
    mag = eq_dict["properties"]["mag"]
    title = eq_dict["properties"]["title"]
    lon = eq_dict["geometry"]["coordinates"][0]
    lat = eq_dict["geometry"]["coordinates"][1]
    mags.append(mag)
    titles.append(title)
    lons.append(lon)
    lats.append(lat)
print(mags[:10])
print(titles[:2])
print(lons[:5])
print(lats[:5])
# use pandas dataframe function to bind every things together into table
data = pd.DataFrame(
    data=zip(lons, lats, titles, mags),
    columns=["longtitude", "latitude", "location", "magnitude"],
)

data.head()
# converting info to a readable format
path = Path("数据可视化/eq_data/eq_data_1_day_m1.geojson")
readable_contents = json.dumps(all_eq_data, indent=4)
path.write_text(readable_contents)
fig = px.scatter(
    data,
    x="longtitude",
    y="latitude",
    range_x=[-200, 200],
    range_y=[-90, 90],
    width=800,
    height=800,
    title="全球地震散点图",
    size="magnitude",
    size_max=10,
    color="magnitude",
    color_continuous_scale="agsunset",
    hover_name="location",
)
# fig = px.scatter(x=lons,y = lats,labels={'x':'经度','y':'纬度'},range_x = [-200, 200], range_y = [-90, 90],width=800,height=800,title='全球地震散点图')
fig.write_html("global_earthquakes.html")
fig.show()
