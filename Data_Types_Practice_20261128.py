# https://practical.learnpython.dev/02_data_types/50_practice/
# 20261128
'''
PS C:\dev\Python_Technical_Topics> & c:/dev/Python_Technical_Topics/.venv/Scripts/Activate.ps1
(.venv) PS C:\dev\Python_Technical_Topics> & c:/dev/Python_Technical_Topics/.venv/Scripts/python.exe c:/dev/Python_Technical_Topics/modify_list.py
[10, 100, 30, 40, 50, 200]
(.venv) PS C:\dev\Python_Technical_Topics> python                                                                           
Python 3.14.7 (tags/v3.14.7:823f032, Aug  5 2026, 10:51:32) [MSC v.1944 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL (https://aka.ms/python-native-repl)
>>> x = 42
>>> y = 3/4
>>> z = int('7')
>>> a = float(5)
>>> name = "Nina"
>>> type(x)
<class 'int'>
>>> type(y)
<class 'float'>
>>> type(z)
<class 'int'>
>>> type(A)
Traceback (most recent call last):
  File "<python-input-8>", line 1, in <module>
    type(A)
         ^
NameError: name 'A' is not defined. Did you mean: 'a'?
>>> type(a)
<class 'float'>
>>> type(name)
<class 'str'>
>>> dir(name)
['__add__', '__class__', '__contains__', '__delattr__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getitem__', '__getnewargs__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__iter__', '__le__', '__len__', '__lt__', '__mod__', '__mul__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__rmod__', '__rmul__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', 'capitalize', 'casefold', 'center', 'count', 'encode', 'endswith', 'expandtabs', 'find', 'format', 'format_map', 'index', 'isalnum', 'isalpha', 'isascii', 'isdecimal', 'isdigit', 'isidentifier', 'islower', 'isnumeric', 'isprintable', 'isspace', 'istitle', 'isupper', 'join', 'ljust', 'lower', 'lstrip', 'maketrans', 'partition', 'removeprefix', 'removesuffix', 'replace', 'rfind', 'rindex', 'rjust', 'rpartition', 'rsplit', 'rstrip', 'split', 'splitlines', 'startswith', 'strip', 'swapcase', 'title', 'translate', 'upper', 'zfill']
>>> help(name.upper)
Help on built-in function upper:                                                                                           

upper() method of builtins.str instance
    Return a copy of the string converted to uppercase.

>>> q
Traceback (most recent call last):
  File "<python-input-13>", line 1, in <module>
    q
NameError: name 'q' is not defined
>>> ernt = 400
>>> per_day = rent / 30
Traceback (most recent call last):
  File "<python-input-15>", line 1, in <module>
    per_day = rent / 30
              ^^^^
NameError: name 'rent' is not defined. Did you mean: 'print'?
>>> rent = 400
>>> per_day = rent / 30
>>> print(per_day)
13.333333333333334
>>> rent = 480
>>> per_day = rent / 30
>>> print(per_day)
16.0


10am

# Strings
>>> print("Hello world!")
Hello world!
>>> name = "Nina"
>>> print("My name is ", name)
My name is  Nina
>>> print("My name is", name)
My name is Nina
>>> print(f"Hello, my name is {name} and I pay ${rent / 30} in rent per day")
Hello, my name is Nina and I pay $16.0 in rent per day
>>> 

# Lists
# 1001am

my_list = ['h','e','l','l','o']

NameError: name 'my_list' is not defined
>>> my_list = ['h','e','l','l','o']
>>> print(my_list)
['h', 'e', 'l', 'l', 'o']
>>> my_list.append("!")
>>> my_list
['h', 'e', 'l', 'l', 'o', '!']
>>> my_list.remove("l")
>>> my_list
['h', 'e', 'l', 'o', '!']
>>> my_list_inser(2, "l")
Traceback (most recent call last):
  File "<python-input-40>", line 1, in <module>
    my_list_inser(2, "l")
    ^^^^^^^^^^^^^
NameError: name 'my_list_inser' is not defined
>>> my_list_insert(2, "l")
Traceback (most recent call last):
  File "<python-input-41>", line 1, in <module>
    my_list_insert(2, "l")
    ^^^^^^^^^^^^^^
NameError: name 'my_list_insert' is not defined
>>> my_list
['h', 'e', 'l', 'o', '!']
>>> my_list.insert(2, "l")
>>> my_list
['h', 'e', 'l', 'l', 'o', '!']
>>> 
>>> del my_list[0]
>>> my_list
['e', 'l', 'l', 'o', '!']
>>> last_item = my_list.pop()
>>> my_list
['e', 'l', 'l', 'o']
>>> last_item
'!'
>>> my_list[2]
'l'
>>> "!" in my_list
False
>>> my_list.sort(reverse=True)
>>> my_list
['o', 'l', 'l', 'e']
>>> sorted(my_list, reverse=False)
['e', 'l', 'l', 'o']
>>> my_list
['o', 'l', 'l', 'e']












'''