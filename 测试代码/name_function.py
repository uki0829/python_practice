def get_formatted_name(first, last, middle=""):
    """generated a nearly formatted name"""
    if middle:
        fullname = first + " " + middle + " " + last
    else:
        fullname = first + " " + last
    return fullname.title()
