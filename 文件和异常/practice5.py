def number():
    while True:
        try:
            user_input = input("Enter a number here(enter 'q' to quit): ")
            if user_input.lower() == "q":
                break
            num1 = int(user_input)  # Try to convert first input immediately

            user_input2 = input("Enter you second number here(enter 'q' to quit):")
            if user_input2.lower() == "q":
                break
            else:
                cal = num1 + int(user_input2)
                print(cal)
            num = int(cal)
            print(f"You entered: {num}")
        except ValueError:
            print("You are not typing a number!")


number()
