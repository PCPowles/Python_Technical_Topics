# vehicle_car.py
# https://practical.learnpython.dev/06_object_oriented_python/30_inheritance/

from vehicle import Vehicle, Car

my_car = Car("Ford", "Thunderbird")
print(f"my_car is type{type(my_car)}")
print(f"my_car uses fuel {my_car.fuel}")


print(f"my_car is a Car: {isinstance(my_car, Car)}")
print(f"my_car is a Vehicle: {isinstance(my_car, Vehicle)}")
print(f"Car is a subclass of Vehicle: {issubclass(Car, Vehicle)}")

'''
(.venv) PS C:\dev\Python_Technical_Topics> python vehicle_car.py
my_car is type<class 'vehicle.Car'>
my_car uses fuel gas
my_car is a Car: True
my_car is a Vehicle: True
Car is a subclass of Vehicle: True
(.venv) PS C:\dev\Python_Technical_Topics> 


'''

# Overriding Variables in a Subclass