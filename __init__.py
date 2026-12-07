# __init__.py

class Car:
    runs = True

    def __init__(self, make, model):
        self.make = make
        self.model = model

    def start(self):
        if self.runs:
            print(f"Your {self.make} {self.model} is started. Vroom vroom.")
        else:
            print(f"Your {self,make}{self.model} is broken :( )")

my_car = Car("Ford","Thunderbird")
my_car.start()
