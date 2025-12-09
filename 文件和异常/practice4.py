filename = "user_answers.txt"

with open(filename, "a") as file_object:
    while True:
        user_input = input("Tell me about why you like programming(type 'q' to quit:)")
        if user_input.lower() == "q":
            break
        else:
            file_object.write(user_input + "\n")
