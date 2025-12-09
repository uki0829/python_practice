age = 36
if age < 4:
    price = 0
elif age < 18:
    price = 5
elif age < 65:
    price = 10
elif age >= 65:  # you can also just use elif statement here, but elif need condition
    price = 5
print(f"Your admission cost is ${price}.")
