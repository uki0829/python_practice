avaliable_toppings = (
    "mushrooms",
    "olives",
    "green peppers",
    "pepperoni",
    "pineapple",
    "extra cheese",
)
requested_toppings = ["mushrooms", "french fries", "extra cheese", "tomato"]
for requested_topping in requested_toppings:
    if requested_topping in avaliable_toppings:
        print(f"Adding {requested_topping}.")
    else:
        print(f"Sorry, we don't have {requested_topping}.")
print(
    "\nFinished making your pizza!"
)  # We have two seperate list to evaluate, we check if the second list contains elements not in the first list.
