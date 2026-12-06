# methods.py

class Car:
    runs = True
    number_of_wheels = 4

    @classmethod
    def get_number_of_wheels(cls):
        return cls.number_of_wheels

    def start(self):
        if self.runs:
            print("Car is started. Vroom, vroom")
        else: 
            print("Car is broken :( )")


my_car = Car()
print(f"A Car has {Car.get_number_of_wheels()} wheels")

my_car.number_of_wheels = 6
# Variable
print(f"my_car has {my_car.number_of_wheels} wheels")

# Method on instance
print(f"my_car has {my_car.get_number_of_wheels()} wheels")


# -----------------------------------

print(type(my_car))

print(isinstance(42, int))

print(isinstance("Hello world!", str))        
           
print(isinstance(my_car, float))

print(isinstance(my_car, Car))


'''






'''


