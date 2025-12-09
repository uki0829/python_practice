import unittest
from name_function import get_formatted_name


class NamesTestCase(unittest.TestCase):
    """test name_function.py"""

    def test_first_last_name(self):
        formatted_name = get_formatted_name("hefeng", "zhang")
        self.assertEqual(formatted_name, "Hefeng Zhang")

    def test_first_last_middle_name(self):
        """it can rightly process the middle name"""
        formatted_name = get_formatted_name("joanne", "shi", "sarah")
        self.assertEqual(formatted_name, "Joanne Sarah Shi")


unittest.main()

# we import the unittest module to test the function we defined
# the class object must inherite unittest.TestCase class
# the assertEqual method will make sure the value is equal
