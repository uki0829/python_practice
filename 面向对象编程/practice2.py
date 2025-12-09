class User:

    def __init__(self, first, last, job, salary):
        self.first = first
        self.last = last
        self.job = job
        self.salary = salary

    def describe_user(self):
        print(f"First name: {self.first.title()}\nLast name: {self.last.title()}")
        print(f"Job title: {self.job}\nSalary: {str(self.salary)}")

    def greet_user(self):
        print(f"Hello how are you {self.first.title()} {self.last.title()}")


my_user = User("Hefeng", "Zhang", "scientist", 200000)
your_user = User("joanne", "shi", "banker", 1000000)
my_user.describe_user()
my_user.greet_user()
your_user.describe_user()
your_user.greet_user()
