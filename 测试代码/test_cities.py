from city_functions import get_city_country
import unittest


class CityCountryTestCase(unittest.TestCase):
    def test_city_country(self):
        formatted_country = get_city_country("santiago", "chile")
        self.assertEqual(formatted_country, "Santiago,Chile")

    def test_city_country_population(self):
        formatted_country = get_city_country("santiago", "chile", 5000000)
        self.assertEqual(formatted_country, "Santiago,Chile - Population 5000000")


unittest.main()
