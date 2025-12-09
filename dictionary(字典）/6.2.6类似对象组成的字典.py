favorite_language = {
    "uki": "python",
    "joanne": "java",
    "leo": "c+",
    "phil": "sql",
}
print(f"uki's favorite language is {favorite_language['uki']}".title())

# 练习

profile = {
    "first_name": "uki",
    "last_name": "zhang",
    "age": 18,
    "city": "NewYork",
}
print(profile)

favorite_num = {
    "uki": 6,
    "joanne": 7,
    "leo": 18,
    "wen": 10,
}
print(favorite_num)

python_vocab = {
    "if": "if statement allow us to filter informations",
    "list": "list objects allow us to store multiple information into a single variable",
    "tuple": "tuple is similiar like a list but immutable to changes",
    "dictionary": "dictionary is a data strucuture that stores key-value pairs",
    "string": "string is a sequence of characters",
}
for vocab, definition in python_vocab.items():
    print(f"{vocab.title()}: {definition}\n")
