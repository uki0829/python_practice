age_0 = 22
age_1 = 18
print(age_0 >= 21 and age_1 >= 21)
age_0 = 22
age_1 = 20
print(
    age_0 >= 21 and age_1 >= 20
)  # using and operator you can check multiple conditions at the same time

age_0 = 22
age_1 = 18
print(age_0 >= 21 or age_1 >= 21)
age_0 = 18
print(
    age_0 >= 21 or age_1 >= 21
)  # using or operator if only one condition is true the whole expression is true
