import requests


# excecute API to get info
def get_python_repos():
    url = "https://api.github.com/search/repositories"
    url += "?q=language:python+sort:stars+stars:>10000"

    headers = {"Accept": "application/vnd.github.vs+json"}
    r = requests.get(url, headers=headers)
    return r


# print(f"Status code: {r.status_code}")

# Turn requests into dict object
response_dict = get_python_repos().json()
print(response_dict.keys())
print(f"Total repositories: {response_dict['total_count']}")
print(f"Complete results: {not response_dict['incomplete_results']}")
print(f"Repositories returned: {len(response_dict['items'])}")
## check repos related info
repo_dicts = response_dict["items"]
# print(f"Repositories returned: {len(response_dict['items'])}")
##Explore information about the first repository
# repo_dict = response_dict['items'][0]
# print("\nKeys:", len(repo_dict))
# for key in sorted(repo_dict.keys()):
#     print(key)
repo_dict = repo_dicts[0]
print("\nSelected information about each repository:")
for repo_dict in repo_dicts:
    print(f"Name: {repo_dict['name']}")
    print(f"Owner: {repo_dict['owner']['login']}")
    print(f"Stars: {repo_dict['stargazers_count']}")
    print(f"Repository: {repo_dict['html_url']}")
    print(f"Created: {repo_dict['created_at']}")
    print(f"Updated: {repo_dict['updated_at']}")
    print(f"Description: {repo_dict['description']}")
