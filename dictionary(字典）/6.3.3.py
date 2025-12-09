favorite_language = {
    "uki": "python",
    "joanne": "java",
    "leo": "c+",
    "phil": "sql",
}
for name in sorted(
    favorite_language.keys(), reverse=True
):  # sorted() function will sort the list in ascending order
    print(name.title() + " Thank you")
