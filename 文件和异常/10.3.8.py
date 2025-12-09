def count_words(filename):
    try:
        with open(filename) as f_obj:
            contents = f_obj.read()
    except FileNotFoundError:
        pass  # this pass will allow python to do nothing
    else:
        words = contents.split()
        num_words = len(words)
        print(f"In the file {filename} there is {str(num_words)} words.")


filenames = [
    "文件和异常/little_women.txt",
    "文件和异常/moby_dick.txt",
    "文件和异常/alice.txt",
    "book.txt",
]
for filename in filenames:
    count_words(filename)
