filename = "programming.txt"
with open(
    filename, "w"
) as file_object:  # in this case the it takes two argument for the open function 'w' represent writes
    file_object.write("I love programming\n")
    file_object.write("I love creating things\n")
    # make sure you don't 'w' when a file is already exist it will override the file
