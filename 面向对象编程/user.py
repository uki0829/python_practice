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


class Admin(User):

    def __init__(self, first, last, job, salary, privileges):
        super().__init__(first, last, job, salary)
        self.privileges = privileges

    def show_privileges(self):
        """display the privileges that the Admin have"""
        print("Here are the ability that Admin can do:")
        for privilege in self.privileges:
            print(f"The admin {privilege}")
