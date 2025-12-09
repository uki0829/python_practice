user_names = ["admin", "uki0829", "leo", "jojo", "chris66"]
input = input("Please input your user name:").lower()
if input == "":
    print("We need to find some other users")
if input == "admin":
    print("\nHello admin, would like to see a status report?")
elif input in user_names:
    print(f"\nHello {input} welcome back!")
else:
    print("Sorry you have not sign up")
