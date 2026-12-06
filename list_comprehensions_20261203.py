# list_comprehensions_20261203
# List Comprehensions
# https://practical.learnpython.dev/05_practical_applications/00_list_comprehensions/

'''
>>> names = ["Nina","Max","Rose","Jimmy"]
>>> my_list = [] # Empty List
>>> for name in names:
...     my_list.append(len(name))
...     
>>> print(my_list)
[4, 3, 4, 5]
>>> 
>>> my_list2 = [len(name) for name in names]
>>> print(my_list2)
[4, 3, 4, 5]
>>> 
>>> my_list3 = [("length", len(name) * 2) for name in names]
>>> print(my_list3)
[('length', 8), ('length', 6), ('length', 8), ('length', 10)]

>>> # Conditionals
>>> 
>>> my_list4 = [len(name) for name in names if len(name) % 2 == 0]
>>> print(my_list4)
[4, 4]


>>> # Conditionals
>>> 
>>> my_list4 = [len(name) for name in names if len(name) % 2 == 0]
>>> print(my_list4)
[4, 4]
>>> 
>>> 
>>> # Split and Join
>>> 
>>> my_data = "this,is,comma,separated,data"
>>> my_data = my_data.split(",")
>>> print(my_data)
['this', 'is', 'comma', 'separated', 'data']
>>> ":".join(my_data)
'this:is:comma:separated:data'
>>> ", ".join(my_data)
'this, is, comma, separated, data'


>>> # String Joining with a List Comprehension
>>> 
>>> 
>>> 
>>> my_string = ",".join([0,1,2,3,4])
Traceback (most recent call last):
  File "<python-input-51>", line 1, in <module>
    my_string = ",".join([0,1,2,3,4])
TypeError: sequence item 0: expected str instance, int found
>>> my_list = [0,1,2,3,4]
>>> my_list = [0, 1, 2, 3, 4]
>>> my_string = ",".join([str(num) for num in my_list])
>>> print(my_string)
0,1,2,3,4
>>> 



>># sum, min, max

>>> my_sum = sum([0, 1, 2, 3, 4])
>>> print(my_sum)
10
>>> my_min = min([0, 1, 2, 3, 4])
>>> print(my_min)
0
>>> my_max = max([0, 1, 2, 3, 4])
>>> print(my_max)
4
>>> my_sum = sum([num for num in range(0, 100) if num % 3 == 0])
>>> print(my_sum)
1683
>>> my_sum = min([num for num in range(0, 100) if num % 3 == 0])
>>> print(my_sum)
0
>>> my_max = max([num for num in range(0, 100) if num % 3 == 0])
>>> print(my_max)
99
>>> 






'''