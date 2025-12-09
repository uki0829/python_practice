file_name = "文件和异常/learning_python.txt"
with open(file_name) as file_object:
    lines = file_object.readlines()
for line in lines:
    print(line.replace("Python", "c++").strip())
line_list = []
for line in lines:
    line_list.append(line)
print(line_list)
