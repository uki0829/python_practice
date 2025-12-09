with open(
    "文件和异常/pi_digits.txt"
) as file_object:  # using the open() function that has one parameter
    contents = file_object.read()
    print(contents.rstrip())
