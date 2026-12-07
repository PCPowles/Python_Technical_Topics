# run_overrides

from override_vars_in_subclass import Truck, Car, Motorcycle

my_truck = Truck("Ford","F350")

print(f"my_truck is type {type(my_truck)}")
print(f"my_truck uses {my_truck.fuel}")
print(f"my_truck has {my_truck.number_of_wheels} wheels")

#=================================================================
print("===========================================================")


my_car = Car("Rolls Royce", "Silver Shadow")

print(f"my_car is type {type(my_car)}")
print(f"my_car uses {my_car.fuel}")
print(f"my_car has {my_car.number_of_wheels} wheels")
print(f"my_car model is a {my_car.model}")

#=================================================================
print("===========================================================")


my_mc = Motorcycle("Honda", "550")

print(f"my_mc is type {type(my_mc)}")
print(f"my_mc uses {my_mc.fuel}")
print(f"my_mc has {my_mc.number_of_wheels} wheels")

