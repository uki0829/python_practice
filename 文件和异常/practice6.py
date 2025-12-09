import json


def get_stored_number():
    """Get stored number if available."""
    filename = "favorite_number.json"
    try:
        with open(filename) as f_obj:
            number = json.load(f_obj)
        return number
    except FileNotFoundError:
        return None


def get_new_number():
    """Ask for a new number."""
    number = input("What is your favorite number? ")
    filename = "favorite_number.json"
    with open(filename, "w") as f_obj:
        json.dump(number, f_obj)
    return number


def get_favorite_number():
    """Get the favorite number - stored or new."""
    number = get_stored_number()
    if number:
        print(f"I know your favorite number! It's {number}")
    else:
        number = get_new_number()
        print(f"I'll remember your favorite number: {number}")


# Run the program
get_favorite_number()
