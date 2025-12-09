animals = ["dog", "cat", "bunny", "lion", "tiger", "bear", "bird"]
print("The first three items in the list are:")
for animal in animals[:3]:
    print(animal)
print(("The items from the middle of the list are:"))
for animal in animals[2:5]:
    print(animal)
print("The last three items from the list are:")
for animal in animals[-3:]:
    print(animal)

pizzas = ["pesto", "cheese", "peperonni"]
friend_pizza = pizzas[:]
pizzas.append("plain")
friend_pizza.append("spicy")

print("My favorite pizza are:")
for pizza in pizzas:
    print(pizza)

print("My friend's favorite pizza are:")
for pizza in friend_pizza:
    print(pizza)

foods = ["pizza", "burger", "sushi"]
drinks = ["cola", "juice"]

for food in foods:
    for drink in drinks:
        print(f"You can have {food} with {drink}")
