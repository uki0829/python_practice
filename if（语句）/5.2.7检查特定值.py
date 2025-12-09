banned_users = ["andrew", "carolina", "david"]
user = "marie"
if user not in banned_users:
    print(
        f"{user.title()}, you can post a response if you wish."
    )  # using not in to check if a value is not in a list
