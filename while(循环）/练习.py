prompt = "What is some pizza toppings you would like to add?"
prompt += "\n you can enter here: "
toppings = []
while True:
    topping = input(prompt)
    toppings.append(topping)
    if topping == "quit":
        break
    else:
        print(f"I will add {toppings} to your pizza.")
