digits = []
for numbers in range(1, 21):
    digits.append(numbers)
print(digits)


# numbers = list(range(1, 100001))
# for number in numbers:
#     print(number)

# numbers = list(range(1, 1000001))
# print(min(numbers))
# print(max(numbers))
# print(sum(numbers))

numbers = list(range(1, 21, 2))

for number in numbers:
    print(number)

numbers = []
for number in range(1, 31):
    if number % 3 == 0:
        numbers.append(number)
print(numbers)

cube = []
for value in range(1, 11):
    cubeic = value**3
    cube.append(cubeic)
print(cube)


cube = [value**3 for value in range(1, 11)]
print(cube)
