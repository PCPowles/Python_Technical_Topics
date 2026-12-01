# functions_20261201
# functions

# A Basic Function that accepts no arguments and returns nothing.
def hello_world():
    print("Hello, World!")



# A Function that accepts two arguments, and returns a value
def add_numbers(x, y):
    return  x + y


'''
>>> def hello(name):
...     print("Hello ", name)
...     
>>> hello("Digs")
Hello  Digs
>>> def foo():
...     x = 5
...     return
...     
>>> val = foo()
>>> type(val)
<class 'NoneType'>
>>> print(foo().x)
Traceback (most recent call last):
  File "<python-input-8>", line 1, in <module>
    print(foo().x)
          ^^^^^^^
AttributeError: 'NoneType' object has no attribute 'x'
>>> print(foo.x)
Traceback (most recent call last):
  File "<python-input-9>", line 1, in <module>
    print(foo.x)
          ^^^^^
AttributeError: 'function' object has no attribute 'x'
>>> print(val)
None
>>> val = foo()
>>> def foo():
...     x = 5
...     return x
...     
>>> val = foo()
>>> print(val)
5
>>> type(val)
<class 'int'>
>>> val
5
>>> def hello_world():
...     print("Hello, World!")
...     
>>> hello_world()
Hello, World!
>>> def add_numbers(x ,y):
...     return x + y
...     
>>> add_numbers(3, 5)
8
>>> new_number = add_numbers(3, 5)
>>> new_number
8
>>> 






'''