users = {
    "uki0829": {
        "first": "hefeng",
        "last": "zhang",
        "location": "beijing",
    }
}

for username, user_info in users.items():
    print(f"Username: {username.title()}")
    full_name = user_info["first"] + user_info["last"]
    address = user_info["location"]
    print(f"\t  Fullname {full_name.title()}")
    print(f"\t  Address {address.title()}")
