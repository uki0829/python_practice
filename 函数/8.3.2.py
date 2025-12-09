def get_fromatted_name(first, last, middle=""):
    """返回整洁的姓名"""
    if middle:
        full_name = first + " " + middle + " " + last
    else:
        full_name = first + " " + last
    return full_name.title()


musician = get_fromatted_name("jimi", "hendrix", "lee")
print(musician)
musician = get_fromatted_name("jimi", "hendrix", "")
print(musician)
