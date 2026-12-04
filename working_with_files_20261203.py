# working_with_files_20261203
# Working with Files
# https://practical.learnpython.dev/05_practical_applications/40_working_with_files/

# "C:\Users\pcpow\OneDrive\Desktop\cities.json"
# "C:/Users/pcpow/OneDrive/Desktop/cities.json"

'''

PS C:\dev\Python_Technical_Topics> python
Python 3.15.0 (tags/v3.15.0:d220409, Oct  9 2026, 11:55:56) [MSC v.1951 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL (https://aka.ms/python-native-repl)
>>> my_file = open("my_file.txt")
>>> my_file.close()
>>> my_file = open("my_file.txt", "a")
>>> my_file = [1, 2, 3, 4, 5, 6]
>>> my_file.close()
Traceback (most recent call last):
  File "<python-input-4>", line 1, in <module>
    my_file.close()
    ^^^^^^^^^^^^^
AttributeError: 'list' object has no attribute 'close'
>>> print(my_file)
[1, 2, 3, 4, 5, 6]
>>> my_file = open("my_file.txt", "a")
>>> my_file.write("\nThis is a line of text. \nThis is a new line of text.")
53
>>> my_file = open("my_file.txt", "r")
>>> my_file.read()
'\nThis is a line of text. \nThis is a new line of text.'
>>> my_file.close()
>>> 

>>> with open("my_file.txt") as my_file:
...     contents = my_file.read()
...     
>>> print(contents)

This is a line of text. 
This is a new line of text.
>>> 

PS C:\dev\Python_Technical_Topics> python
Python 3.15.0 (tags/v3.15.0:d220409, Oct  9 2026, 11:55:56) [MSC v.1951 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL (https://aka.ms/python-native-repl)
>>> my_file = open("my_file.txt")
>>> my_file.close()
>>> my_file = open("my_file.txt", "a")
>>> my_file = [1, 2, 3, 4, 5, 6]
>>> my_file.close()
Traceback (most recent call last):
  File "<python-input-4>", line 1, in <module>
    my_file.close()
    ^^^^^^^^^^^^^
AttributeError: 'list' object has no attribute 'close'
>>> print(my_file)
[1, 2, 3, 4, 5, 6]
>>> my_file = open("my_file.txt", "a")
>>> my_file.write("\nThis is a line of text. \nThis is a new line of text.")
53
>>> my_file = open("my_file.txt", "r")
>>> my_file.read()
'\nThis is a line of text. \nThis is a new line of text.'
>>> my_file.close()
>>> 
>>> 
>>> 
>>> 
>>> with open("my_file.txt") as my_file:
...     contents = my_file.read()
...     
>>> print(contents)

This is a line of text. 
This is a new line of text.
>>> 
>>> 
>>> import json
>>> with open(cities.json) as cities_file:
...     cities_data = json.load(cities_file)
...     print(cities_data)
...     
Traceback (most recent call last):
  File "<python-input-20>", line 1, in <module>
    with open(cities.json) as cities_file:
              ^^^^^^
NameError: name 'cities' is not defined
>>> with open("cities.json") as cities_file:
...     cities_data = json.load(cities_file)
...     print(cities_data)
...     
[{'name': 'New York', 'pop': 8550405}, {'name': 'Los Angeles', 'pop': 3971883}, {'name': 'Chicago', 'pop': 2720546}, {'name': 'Houston', 'pop': 2296224}, {'name': 'Philadelphia', 'pop': 1567442}]
>>> from pprint import pprint
>>> pprint(cities_data)
[{'name': 'New York', 'pop': 8550405},
 {'name': 'Los Angeles', 'pop': 3971883},
 {'name': 'Chicago', 'pop': 2720546},
 {'name': 'Houston', 'pop': 2296224},
 {'name': 'Philadelphia', 'pop': 1567442}]
>>> 











'''