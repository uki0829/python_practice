# using int()
age = input("How old are you? ")
age = int(age)
if age >= 18:
    print("You are old enough to vote!")

height = input("How tall are you, meters?")
height = float(height)
if height >= 1.5:
    print("You are allow to ride!")
else:
    print("You are too short to ride.")
