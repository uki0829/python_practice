# default value
def describe_pet(
    pet_name, animal_type="dog"
):  # give a default value to the parameter animal_type, the default value has be ordered last
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")


describe_pet(pet_name="willie")
