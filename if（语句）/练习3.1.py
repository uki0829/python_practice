# 练习
current_users = ["admin", "uki0829", "leo", "jojo", "chris66", "JOHN"]
new_users = ["lucky88", "leo", "jojo", "addd", "ss89", "JOJO", "John"]

# Build a lowercase set of current users
current_users_lower = [user.lower() for user in current_users]

for new_user in new_users:
    if new_user.lower() in current_users_lower:
        print(f"\n{new_user} - This user name has already been taken")
    else:
        print(f"\n{new_user} - This user name is available")

# 练习

numbers = list(range(1, 10))
for number in numbers:
    if number == 1:
        print("\n1st")
    if number == 2:
        print("2nd")
    if number == 3:
        print("3rd")
    else:
        print(str(number) + "th")
