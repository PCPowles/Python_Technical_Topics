# __init__.py

def add_numbers(x, y):
    return x + y


'''
>>> def add_numbers(x, y):
...     return x + y
...     
>>> import my_math_functions
>>> my_math_functions.add_numbers(1, 2)
3
>>> 


>>> from my_math_functions import *
>>> add_numbers(1, 2)
3
>>> from my_math_functions import add_numbers
>>> add_numbers(1, 776)
777
>>> import my_math_functions as mmf
>>> mmf.add_numbers(2, 775)
777
>>> 

PYTHONPATH:
list locations in a setup.py file




'''