number = input("Tell me a number, and I will tell you if it's even or odd: ")
number = int(number)

if number % 2 == 0:
    print(f"The number {number} is even.")
else:
    print(f"The number {number} is odd.")

# practice

car_rental = input("What kind of rental car you would like?")
print(f"Let me see If I can find you a {car_rental.title()}")
