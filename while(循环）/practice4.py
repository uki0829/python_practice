sandwich_orders = ["pastrami", "chicken", "tuna"]
finished_sandwiches = []
print("The pastrami sandwich is sold out.")
print(f"The following sandwiches have been made:")
while "pastrami" in sandwich_orders:
    sandwich_orders.remove("pastrami")
while sandwich_orders:
    current_sandwich = sandwich_orders.pop()
    print(f"I made your {current_sandwich} sandwich.")
    finished_sandwiches.append(current_sandwich)
