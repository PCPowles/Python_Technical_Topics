# chapter6_.py

class Car:
    runs = True
    # runs = False

    def start(self):
        if self.runs:
            print("Car is started. Vroom, Vroom")
        else:
            print("Car is broken :( )")

# '''

my_car = Car()
my_car.runs = False
print(f"My car runs: {my_car.runs}")
my_car.start()

print("========Car 2========")

my_car2 = Car()
print(f"My car runs: {my_car2.runs}")
my_car2.start()

# '''

# Car.start(Car)



