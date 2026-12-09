# tracebacks_exceptions
# Tracebacks and Exceptions


'''

def my_function():
print("Hello!")


>>> def my_function():
... print("Hello")
... 
  File "<python-input-0>", line 2
    print("Hello")
    ^^^^^
IndentationError: expected an indented block after function definition on line 1


# ================================================

>>> a = [4,
... x = 5
... 
  File "<python-input-2>", line 1
    a = [4,
        ^
SyntaxError: '[' was never closed


# ================================================

>>> a = 1 / 0
Traceback (most recent call last):
  File "<python-input-3>", line 1, in <module>
    a = 1 / 0
        ~~^~~
ZeroDivisionError: division by zero

# ================================================

>>> 2 + "3"
Traceback (most recent call last):
  File "<python-input-4>", line 1, in <module>
    2 + "3"
    ~~^~~~~
TypeError: unsupported operand type(s) for +: 'int' and 'str'
>>> 

# ================================================

'''

'''

my_dict = {"hello":"world"}
my_dict=["foo"]
my_dict.append("foo")
print(my_dict)


# ================================================

'''

'''
# =================================================
# Raising own exceptions:
>>> class MyException(Exception):
...     def __init__(self, message):
...         new_message = f"This is a major issue we've encountered {message}"
...         super().__init__(new_message)
...         
>>> raise MyException("Something went wrong!!")
Traceback (most recent call last):
  File "<python-input-20>", line 1, in <module>
    raise MyException("Something went wrong!!")
MyException: This is a major issue we've encountered Something went wrong!!
>>> 

'''




# =================================================
# try, except

'''
try:
    my_dict = {"hello":"world"}
    print(my_dict)
    print(my_dict["foo"])
except KeyError:
    print("Oh no! The key 'foo' does not exist!")

###
{'hello': 'world'}
Oh no! The key 'foo' does not exist!


'''
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

'''
# =================================================


try:
    my_dict = {"hello":"world"}
    print(my_dict)
    print(my_dict["foo"])
except KeyError as key_error:
    print("Oh no! The key {key_error} does not exist!")


#~~~~~~~~~~~~~~~
{'hello': 'world'}
Oh no! The key {key_error} does not exist!


'''
# =================================================
# Re-Raising

'''

while True:
    for divisor in range(5, -1, -1):
        try:
            quotient = 10 / divisor
            print(f"10 / {divisor} = {quotient}")
        except ZeroDivisionError:
            print("Oops! We tried to divide by Zero!")
            raise RuntimeError

Oops! We tried to divide by Zero!
Traceback (most recent call last):
  
    quotient = 10 / divisor
               ~~~^~~~~~~~~
ZeroDivisionError: division by zero

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
 
    raise RuntimeError
RuntimeError






'''
# =================================================





'''



'''
# =================================================





'''



'''
# =================================================















