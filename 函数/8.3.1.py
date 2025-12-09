def get_fromatted_name(first, last):
    """返回整洁的姓名"""
    full_name = first + "" + last
    return full_name.title()


musician = get_fromatted_name("jimi", "hendrix")
print(musician)
