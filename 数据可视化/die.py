from random import randint


class Die:
    """this is a class die"""

    def __init__(self, num_sides=6):
        """die with default 6 sides"""
        self.num_sides = num_sides

    def roll(self):
        """return a number between 1 - 6"""
        return randint(1, self.num_sides)
