from random import randint

x = randint(1, 100)


class Die:
    """creating a model of die"""

    def __init__(self, sides):
        self.sides = 6

    def roll_die(self):
        roll = randint(1, self.sides)
        print(f"Here is the number: {roll}")


my_die = Die(6)
my_die.roll_die()
