import unittest
from employee import Employee


class TestEmployee(unittest.TestCase):
    def setUp(self):
        self.emp = Employee("John", "Doe", 50000)

    def test_give_default_raise(self):
        self.emp.give_raise()
        self.assertEqual(self.emp.salary, 55000)

    def test_give_custom_raise(self):
        self.emp.give_raise(8000)
        self.assertEqual(self.emp.salary, 58000)


unittest.main()
