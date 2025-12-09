dream_place = {}

polling_active = True

while polling_active:
    name = input("\nWhat is your name? ")
    place = input("If you could visit one place in the world, where would you go? ")

    dream_place[name] = place
    if input("Would you like to let another person respond? (yes/no) ") == "no":
        polling_active = False
for name, place in dream_place.items():
    print(f"{name.title()} would like to visit {place.title()}.")
