import requests
import json

# Execute API to get data
url = "https://hacker-news.firebaseio.com/v0/item/31353677.json"
r = requests.get(url)
print(f"Status code: {r.status_code}")

# Process the data structure
response_dict = r.json()
response_string = json.dumps(response_dict, indent=4)
print(response_string)
