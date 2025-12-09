alien_color = ["red", "yellow", "green"]
input = input("Please input your gamer color:").lower()
if input == "green":
    print("You get 5 points")
elif input == "yellow":
    print("You get 10 points")
elif input == "red":
    print("You get 15 points")
else:
    print("You get 0 points")

# 练习2

age = 22

if age < 2:
    print("You are a baby")
elif age < 4:
    print("You are a toddler")
elif age < 13:
    print("You are a kid")
elif age < 20:
    print("You are a teenager")
elif age < 65:
    print("You are an adult")
else:
    print("You are an elder")

# 练习3

favorite_fruits = ["apple", "banana", "orange"]
if "apple" in favorite_fruits:
    print("You really like apple!")
if "banana" in favorite_fruits:
    print("You really like banana!")
if "orange" in favorite_fruits:
    print("You really like orange!")
if "tomato" in favorite_fruits:
    print("You really like tomato!")
if "penapple" in favorite_fruits:
    print("You really like penapple!")
