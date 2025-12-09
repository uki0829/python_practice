import requests
import plotly.express as px

# excecute API to get info
url = "https://api.github.com/search/repositories"
url += "?q=language:python+sort:stars+stars:>10000"

headers = {"Accept": "application/vnd.github.vs+json"}
r = requests.get(url, headers=headers)
print(f"Status code: {r.status_code}")
response_dict = r.json()
print(f"Complete results: {not response_dict['incomplete_results']}")
repo_links, stars, hover_texts = [], [], []
for repo_dict in response_dict["items"]:
    lang = repo_dict["language"]
    repo_names = repo_dict["name"]
    repo_url = repo_dict["html_url"]
    repo_links.append(f"<a href='{repo_url}'>{repo_names}</a>")
    stars.append(repo_dict["stargazers_count"])
    # creating hover text
    owner = repo_dict["owner"]["login"]
    description = repo_dict["description"]
    hover_text = f"{owner}<br />{description}<br />Language: {lang}"
    hover_texts.append(hover_text)
# make visualization
fig = px.bar(
    x=repo_links,
    y=stars,
    labels={"x": "Repository", "y": "Stars"},
    title="Most-Starred Python Projects on GitHub",
    hover_name=hover_texts,
)
fig.update_layout(xaxis_tickangle=-45, title_font_size=24)
fig.update_traces(marker_color="SteelBlue", marker_opacity=0.6)
fig.show()
