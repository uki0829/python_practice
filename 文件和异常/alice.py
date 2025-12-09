def count_word(filename, search_word):
    try:
        with open(filename) as file_object:
            contents = file_object.read()
    except FileNotFoundError:
        print(f"Sorry, the file {filename} does not exist")
        return 0
    else:
        # Count how many times the search_word appears in the contents
        word_count = contents.lower().count(search_word.lower())
        print(f"The word '{search_word}' appears {word_count} times in {filename}")
        return word_count


# Example usage
filename = "文件和异常/alice.txt"
word_to_search = input("Enter the word you want to search for: ")
count_word(filename, word_to_search)
