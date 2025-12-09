prompt = "Do you want to buy movie tickets?"
prompt += "\n Enter your age to know the price: "
active = True
while active:
    age = int(input(prompt))
    if age == 0:
        active = False
        break
    if age < 3:
        print("The ticket is free for you.")
    elif 3 <= age <= 12:
        print("The ticket price is $10.")
    else:
        print("The ticket price is $15.")
