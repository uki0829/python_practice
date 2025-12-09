person_1 = {"uki": {"first": "hefeng", "last": "zhang"}}
person_2 = {"jojo": {"first": "joanne", "last": "shi"}}
person_3 = {"jude": {"first": "juju", "last": "yoyo"}}

peoples = [person_1, person_2, person_3]

for people in peoples:
    for name, info in people.items():
        print(f"The Username is : {name}")
        print(f"There Fullname is {info['first'].title()+info['last'].title()}")

# practice 2

pet_0 = {"type": "dog", "name": "leo", "owner": "uki"}
pet_1 = {"type": "cat", "name": "piggy", "owner": "uki"}
pet_2 = {"type": "cat", "name": "luppy", "owner": "joanne"}

pets = [pet_0, pet_1, pet_2]

for pet in pets:
    for key, value in pet.items():
        print(f"{key.title()}: {value}")
    print("\n")

# practice 3
favorite_places = {
    "uki": ["beijing", "losangles", "shanghai"],
    "joanne": ["newyork", "tokyo", "beijing"],
    "phil": ["chicago", "seattle", "sandiago"],
}
for key, value in favorite_places.items():
    print(f"{key.title()}'s favorite places are:")
    for palce in value:
        print(f"{palce.title()}")
# practice 4

people_num = {"uki": [2, 5, 6], "joanne": [3, 4], "phil": [1, 8, 9]}

for key, value in people_num.items():
    print(f"{key.title()}'s favorite numbers are:")
    for num in value:
        print(f"{num}")

# practice 5
cities = {
    "beijing": {"country": "china", "population": 21, "fact": "capital of china"},
    "newyork": {"country": "usa", "population": 8, "fact": "the largest city in usa"},
    "tokyo": {
        "country": "japan",
        "population": 14,
        "fact": "the largest city in japan",
    },
}
for city, info in cities.items():
    print(f"{city.title()} is in {info['country'].title()}.")
    print(f"It has a population of {info['population']} million people.")
    print(f"Fun fact: {info['fact']}.")
