print("give me two numbers, and I'll divide them.")
print("Enter 'q' to .")
while True:
    first_number = input("\n First number:")
    if first_number.lower() == "q":
        break
    second_number = input("\n Second number:")
    if second_number.lower() == "q":
        break

    try:
        answer = float(first_number) / float(second_number)
        print(answer)
    except ZeroDivisionError:
        print("\terror".upper())
