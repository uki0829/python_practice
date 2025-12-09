favorite_language = {
    "uki": "python",
    "joanne": "java",
    "leo": "c+",
    "phil": "sql",
}
friends = ["uki", "leo"]
for (
    name
) in (
    favorite_language.keys()
):  # I can use keys() or values() to specify the value I want
    print(name.title())
    if name in friends:
        print(
            " Hi "
            + name.title()
            + ",I see your favorite language is "
            + favorite_language[name].title()
            + "!"
        )

if "billy" not in favorite_language.keys():
    print("billy you got to keep up")
