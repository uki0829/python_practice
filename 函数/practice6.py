def show_magicians(magicians):
    for magician in magicians:
        print(f"Here is your magicians {magician.title()}")
    return print(magicians)


def make_great(magicians):
    for magician in magicians:
        magician = magician + " the Great"
        print(f"Here is your great magician {magician.title()}")


magicians_name = ["rod", "mike", "leon"]
show_magicians(magicians_name[:])
make_great(magicians_name[:])
