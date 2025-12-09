# keyword arguments


def describe_pet(pet_name, animal_type):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")


describe_pet(
    pet_name="little leo", animal_type="dog"
)  # using keyword arguments to call the function directly without worrying about the order of the arguments

describe_pet(
    animal_type="cat", pet_name="kitty"
)  # the order of the arguments can be changed when using keyword arguments
