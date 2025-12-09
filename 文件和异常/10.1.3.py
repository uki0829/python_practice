file_name = "文件和异常/pi_digits.txt"
with open(file_name) as file_objects:
    for line in file_objects:
        print(line.rstrip())
