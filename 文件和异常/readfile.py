def readfile(filename):
    try:
        with open(filename) as f_obj:
            contents = f_obj.read()
    except FileNotFoundError:
        pass
        # print(f"Sorry the file {filename} is not in the directory")
    else:
        print(contents)


filenames = ["文件和异常/dogs.txt", "文件和异常/cats.txt", "rabbit.txt"]
for filename in filenames:
    readfile(filename)
