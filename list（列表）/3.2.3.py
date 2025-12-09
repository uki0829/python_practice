motorcycles = ["honda", "yamaha", "suzuki"]
print(motorcycles)
del motorcycles[0]  # using del to delete the elements
print(motorcycles)


motorcycles = ["honda", "yamaha", "suzuki"]
print(motorcycles)
popped_motorcycle = motorcycles.pop()
print(motorcycles)
print(
    popped_motorcycle
)  # using pop() to pop the last element in the list and stored it in a new variable


motorcycle = ["honda", "yamaha", "suzuki"]
last_owned = motorcycle.pop()
message = "My last motorcycles that I owned was " + last_owned.title() + "."
print(message)

motorcycle = ["honda", "yamaha", "suzuki"]
last_owned = motorcycle.pop(
    0
)  # you can use pop() to pop any elements just have to specify the index
message = "My last motorcycles that I owned was " + last_owned.title() + "."
print(message)

motorcycle = ["honda", "yamaha", "suzuki", "ducati"]
motorcycle.remove("ducati")  # we can also use remove to delete a elements
print(motorcycle)

motorcycle = ["honda", "yamaha", "suzuki", "ducati"]
print(motorcycle)
to_expensive = "ducati"  # we use varible to tell the list that is removed but is still stored in our varible
motorcycle.remove(to_expensive)
print(motorcycle)
print("\nA " + to_expensive.title() + " is to expensive for me!")
