cars = ["audi", "bmw", "subaru", "toyota"]
for car in cars:
    if (
        car == "bmw"
    ):  # using if statement can filter the list every if statement is a True or Flase output
        print(car.upper())
    else:
        print(car.title())


car = "audi"
if car == "audi":
    print(True)
else:
    print(False)
