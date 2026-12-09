# oop practice
# OOP Practice
# https://practical.learnpython.dev/06_object_oriented_python/60_practice/


'''
class Vehicle:

    def __init__(self, make, model, fuel="gas"):
        self.make = make
        self.model = model
        self.fuel = fuel

daily_driver = Vehicle("Subaru", "Crosstrek")

print(daily_driver)
print(f"I drive a {daily_driver.make} {daily_driver.model}.\nIt runs on {daily_driver.fuel}.")
'''


# class Variables
'''
class Vehicle:
    number_of_wheels = 4
    def __init__(self, make, model, fuel="gas"):
        self.make = make
        self.model = model
        self.fuel = fuel

daily_driver = Vehicle("Subaru","Crosstrek")
daily_driver.number_of_wheels = 3

#Instance
print(f"I drive a {daily_driver.make} {daily_driver.model}.\nIt runs on {daily_driver.fuel}.")
print(f"My {daily_driver.model} has {daily_driver.number_of_wheels} wheels.")

# Class
print(f"Class Blueprint for vehicles has {Vehicle.number_of_wheels} wheels.")

'''

# Inheretance

class  Vehicle:

    def __init__(self, make, model, fuel="gas"):
        self.make = make
        self.model = model
        self.fuel = fuel

class Car(Vehicle):
    number_of_wheels = 4

class Truck(Vehicle):
    number_of_wheels = 6

    def __init__(self, make, model, fuel="diesel"):
        super().__init__(make, model, fuel)

'''
# Subclass instatiation
daily_driver = Car("Subaru","CrossTrek")
print(f"I drive a {daily_driver.make}{daily_driver.model}. ")
print(f"It uses {daily_driver.fuel} and has {daily_driver.number_of_wheels} wheels.")

truck = Truck("Ford", "F350")
print(f"I also have a truck {truck.make} {truck.model}.")
print(f"It uses {truck.fuel} and has {truck.number_of_wheels}.")
'''

# type, isinstance, and issubclass
daily_driver = Car("Subaru","CrossTrek")
truck = Truck("Ford", "F350")

print(f"My daily driver is a {type(daily_driver)} and my truck is a {type(truck)}.")

print(f"Is my daily driver a car? {isinstance(daily_driver, Car)}")
print(f"Is my truck a Vehicle? {isinstance(truck, Vehicle)}")
print(f"Is my truck a car? {isinstance(truck, Car)}")

print(f"Is a truck a subclass of Vehicle? {issubclass(Truck, Vehicle)}")



# Tracebacks and Exceptions

