numbers = list(range(1, 5))  # using list() to altern range to a list of number
print(numbers)

numbers = list(
    range(2, 11, 2)
)  # with a third parameter the number will have a increment of 2
print(numbers)

squares = []
for value in range(1, 11):
    square = value**2
    squares.append(square)
print(squares)

squares = []
for value in range(1, 11):
    squares.append(value**2)
print(squares)
