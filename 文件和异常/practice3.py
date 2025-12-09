filename = "guest_book.txt"
with open(filename, "w") as file_object:
    while True:
        guest_name = input("Please enter your name (or 'q' to quit): ")
        if guest_name.lower() == "q":
            break
        file_object.write(guest_name.title() + "\n")
        print(
            f"Hello, {guest_name.title()}! Your name has been added to the guest book.\n"
        )
