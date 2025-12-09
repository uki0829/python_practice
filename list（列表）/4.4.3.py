my_foods = ["pizza", "falafel", "carrot cake"]
friend_foods = my_foods[:]  # using [:] to replicate an existing list
my_foods.append("burger")
friend_foods.append("ice cream")
print("My favorite foods are:")
print(my_foods)
print("\nMy friend's favorite foods are:")
print(friend_foods)

my_foods = ["pizza", "falafel", "carrot cake"]
friend_foods = my_foods  # this way the two list are exactly the same even with new information added to the list
my_foods.append("burger")
friend_foods.append("ice cream")
print("My favorite foods are:")
print(my_foods)
print("\nMy friend's favorite foods are:")
print(friend_foods)
