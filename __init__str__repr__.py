# __init__.py
# __str__.py
# __repr__.py

class Car:
    runs = True

    def __init__(self, make, model):
        self.make = make
        self.model = model

    def __str__(self):
        return f"<<Car Object: {self.make} {self.model}>>"

    def __repr__(self):
        return f"Car('{self.make}','{self.model}')"

my_car = Car("Ford","Thunderbird")
print(f"This object is a {str(my_car)}")
print(f"To reproduce it, type {repr(my_car)}")

'''
(.venv) PS C:\dev\Python_Technical_Topics> python __init__str__repr__.py
This object is a <<Car Object: Ford Thunderbird>>
To reproduce it, type Car('Ford','Thunderbird')
(.venv) PS C:\dev\Python_Technical_Topics> 

>>> my_inits = [int(str_num) for str_num in ['1','2','3']]
>>> print(my_inits)
[1, 2, 3]



'''





'''

class Car:
    runs = True

    def __init__(self, make, model):
        self.make = make
        self.model = model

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


'''


