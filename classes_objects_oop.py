# chapter6_.py

class Car:
    runs = True

    def start(self):
        if self.runs:
            print("Car is started. Vroom, Vroom")
        else:
            print("Car is broken :( )")

my_car = Car()
print(f"My car runs: {my_car.runs}")
my_car.start()
