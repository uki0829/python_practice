from pathlib import Path
import json

# converting info to strings
path = Path("数据可视化/eq_data/eq_data_1_day_m1.geojson")
contents = path.read_text()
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
# converting info to a readable format
path = Path("数据可视化/eq_data/eq_data_1_day_m1.geojson")
readable_contents = json.dumps(all_eq_data, indent=4)
path.write_text(readable_contents)
