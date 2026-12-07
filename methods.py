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

(.venv) PS C:\dev\Python_Technical_Topics> python methods.py
A Car has 4 wheels
my_car has 6 wheels
my_car has 4 wheels
<class '__main__.Car'>
(.venv) PS C:\dev\Python_Technical_Topics> & c:/dev/Python_Technical_Topics/.venv/Scripts/python.exe c:/dev/Python_Technical_Topics/methods.py
A Car has 4 wheels
my_car has 6 wheels
my_car has 4 wheels
<class '__main__.Car'>
True
True
False
True
(.venv) PS C:\dev\Python_Technical_Topics> python
Python 3.14.7 (tags/v3.14.7:823f032, Aug  5 2026, 10:51:32) [MSC v.1944 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL (https://aka.ms/python-native-repl)
>>> issubclass(bool, int)
True
>>> issubclass(bool, object)
True
>>> issubclass(int, object)
True
>>> 


'''


