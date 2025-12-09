import json


def get_stored_username():
    """this function store the user info"""
    filename = "username.json"
    try:
        with open(filename) as f_obj:
            username = json.load(f_obj)
    except FileNotFoundError:
        return None
    else:
        return username


def get_new_username():
    """provide new username"""
    username = input("What is your name?")
    filename = "username.json"
    with open(filename, "w") as f_obj:
        json.dump(username, f_obj)
    return username


def greet_user():
    """ask the user for name and response"""
    username = get_stored_username()
    if username:
        ver = input(f"Are you {username}('yes' or 'no'):")
    if ver == "yes":
        print(f"Welcome back {username}!")
    else:
        username = get_new_username()
        print(f"We will remember you when you come back {username}!")


greet_user()
