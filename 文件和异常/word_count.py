def count_words(filename):
    """calculate how much words are in the book"""
    try:
        with open(filename) as f_obj:
            contents = f_obj.read()
    except FileNotFoundError:
        print(f"Sorry the file {filename} is not found")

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
