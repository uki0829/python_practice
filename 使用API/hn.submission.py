from operator import itemgetter
import requests
import plotly.express as px

# Execute API to get data
url = "https://hacker-news.firebaseio.com/v0/topstories.json"
r = requests.get(url)
print(f"Status code: {r.status_code}")
# Process info for each submission
submission_ids = r.json()
submission_dicts = []
for submission_id in submission_ids[:30]:
    # Execute API for each submission
    url = f"https://hacker-news.firebaseio.com/v0/item/{submission_id}.json"
    r = requests.get(url)
    # print(f"{submission_id} Status code: {r.status_code}")
    response_dict = r.json()
    # Create a dictionary for each submission
    submission_dict = {
        "title": response_dict["title"],
        "link": f"https://news.ycombinator.com/item?id={submission_id}",
        "comments": response_dict.get("descendants", 0),
    }
    submission_dicts.append(submission_dict)
    submission_dicts = sorted(
        submission_dicts, key=itemgetter("comments"), reverse=True
    )
# Display the top 5 submissions
for submission_dict in submission_dicts:
    print("\nTitle:", submission_dict["title"])
    print("Discussion link:", submission_dict["link"])
    print("Comments:", submission_dict["comments"])

# Mkake visualization
submission_links, comments = [], []
for submission_dict in submission_dicts:
    submission_title = submission_dict["title"]
    submission_link = submission_dict["link"]
    submission_links.append(f"<a href='{submission_link}'>{submission_title}</a>")
    comments.append(submission_dict["comments"])
fig = px.line(
    x=submission_links,
    y=comments,
    labels={"x": "Submission", "y": "Comments"},
    title="Top 5 Hacker News Submissions by Comments",
)
fig.update_layout(xaxis_tickangle=-45, title_font_size=24)
fig.update_traces(marker_color="DarkOrange", marker_opacity=0.6)
fig.show()
