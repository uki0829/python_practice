from car import Car, ElectricCar  # from a py file named car import the class Car

my_new_car = Car("Audi", "a5l", 2025)
my_tesla = ElectricCar("tesla", "model s", 2024)
my_new_car.get_descriptive_name()
my_new_car.odometer_reading = 23
my_new_car.read_odometer()
my_tesla.get_descriptive_name()
my_tesla.battery.get_range()
my_tesla.battery.upgrade_battery()
my_tesla.battery.get_range()
