# 函数 input()
message = input("Tell me something, and I will repeat it back to you:")
print(message)

name = input("Please enter your name:")
print(f"Hello, {name}!")

prompt = "If you tell us who you are,we can personalize the messages you see."
prompt += "\nWhat is your first name? "
name = input(prompt)
print(f"\nHello, {name}!")
