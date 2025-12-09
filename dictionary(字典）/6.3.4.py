favorite_language = {
    "uki": "python",
    "joanne": "java",
    "leo": "c+",
    "phil": "sql",
    "jude": "python",
}
print("The following languages has been mentioned")
for (
    language
) in favorite_language.values():  # this will return all the values from the dict
    print(language.title())

print("The following languages has been mentioned are unique")
for language in set(
    favorite_language.values()
):  # using the set() function this will return only the unique values within the dict
    print(language.title())

# 练习

dict = {
    "print": "print something",
    "list": "list of something",
    "del": "delete something",
    "sort": "sort something",
    "dictionary": "a collective of something",
}
new_dict = {"string": "a string of characters", "print": "print something"}
# for key,value in dict.items():
#     print(f"{key}: {value}")

dict["print"] = "print something"
dict["tuple"] = "is a tuple of something"
for key, value in sorted(dict.items()):
    print(f"{key.title()}: {value}")

world_r = {
    "nile": "egypt",
    "changjiang": "china",
    "yellowriver": "china",
}
for river, country in world_r.items():
    print(f"The {river.title()} river flow in {country.title()} .\n")

list_0 = ["uki", "joanne"]
favorite_language = {
    "uki": "python",
    "joanne": "java",
    "leo": "c+",
    "phil": "sql",
    "jude": "python",
}
for name in favorite_language.keys():
    if name in list_0:
        print(f"{name} is here")
    else:
        print(f"{name} not here")
