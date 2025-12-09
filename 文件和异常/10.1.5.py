file_name = "文件和异常/pi_digits.txt"
with open(file_name) as file_objects:
    lines = file_objects.readlines()
pi_string = ""
for line in lines:
    pi_string += line.strip()
print(pi_string)
print(len(pi_string))
