def describe_pets(pet_name, animal_type="dog"):
    return print(
        f"\nI have a {animal_type}.\nMy {animal_type}'s name is {pet_name.title()}."
    )


describe_pets(pet_name="willie")
describe_pets("lucy", "cat")
describe_pets(pet_name="little leo")
describe_pets(pet_name="piggy", animal_type="cat")
