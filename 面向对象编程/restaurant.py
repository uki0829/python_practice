class Restaurant:
    """A simple attempt to model a restaruant."""

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_serve = 0

    def describe_restaurant(self):
        """Describe the restaurant."""
        print(f"The restaurant name is {self.restaurant_name}.")
        print(f"The cuisine type is {self.cuisine_type}.")

    def open_restaurant(self):
        """Simulate opening the restaurant."""
        print(f"{self.restaurant_name} is now open!")

    def read_number(self):
        if self.number_serve == 0:
            print("There are no people on the waitlist")
        else:
            print(f"There is {self.number_serve} person on the waitlist")

    def update_num(self, num):
        """this will update the number of people on the waitlist"""
        if num <= 100:
            self.number_serve = num
        else:
            print("We are at full capacity")
            self.number_serve = 100  # Set to maximum capacity

    def increment_num(self, person):
        """this will increase the number of people on the waitlist"""
        self.number_serve += person


class IceCreamStand(Restaurant):

    def __init__(self, restaurant_name, cuisine_type, flavors):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = flavors

    def display_flavors(self):
        """Display the flavors available."""
        print("The available ice cream flavors are:")
        for flavor in self.flavors:
            print(f"- {flavor}")
