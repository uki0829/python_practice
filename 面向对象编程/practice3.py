class User:

    def __init__(self, first, last, job, salary):
        self.first = first
        self.last = last
        self.job = job
        self.salary = salary
        self.login_attempts = 0

    def describe_user(self):
        print(f"First name: {self.first.title()}\nLast name: {self.last.title()}")
        print(f"Job title: {self.job}\nSalary: {str(self.salary)}")

    def greet_user(self):
        print(f"Hello how are you {self.first.title()} {self.last.title()}")

    def increment_login_attempt(self):
        self.login_attempts += 1
        print(f"Login attempts: {str(self.login_attempts)}")

    def reset_login_attempt(self):
        old_attempts = self.login_attempts
        self.login_attempts = 0
        print(
            f"Your login attempts is reset from {str(old_attempts)} to {str(self.login_attempts)}"
        )


my_user = User("leo", "zhang", "data scientist", 20000)
my_user.describe_user()
my_user.greet_user()
for i in range(10):
    my_user.increment_login_attempt()

my_user.reset_login_attempt()
