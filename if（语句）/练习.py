animal = "cat"
print("Is animal == 'cat'? I predict True.")
print(animal == "cat")
print("\nIs animal == 'dog'? I predict False.")
print(animal == "dog")

number_range = range(1, 5)
for i in number_range:
    if i <= 3:
        print(f"{i} this is True")
    else:
        print(f"{i} this is False")


number_0 = 30
number_1 = 100
if number_0 == number_1:
    print("They are equal")
elif number_0 >= 1000 or number_1 >= 1000:
    print("One of them is greater than or equal to 1000")
else:
    print("They are not equal and both are less than 1000")

name = "Alice"
if name.lower() == "alice":
    print("Hello, Alice! Welcome back.")
else:
    print(name == name.lower())

name_1 = "leo"
name_2 = "LEO"
print(name_2.lower() == name_1.title())

food_list = ["pizza", "burger", "sushi"]
if "cheesecake" in food_list:
    print("Cheesecake is in the list.")
elif "pizza" not in food_list:
    print("Pizza is not in the list.")
else:
    print("Sorry an erorr occurred.")
