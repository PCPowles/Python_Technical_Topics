# other_comprehensions_20261203
# Other Comprehensions
# https://practical.learnpython.dev/05_practical_applications/10_other_comprehensions/

'''
>>> # Dictionary Comprehensions
>>> squares = {num:num * Num for num in range(10)}
Traceback (most recent call last):
  File "<python-input-1>", line 1, in <module>
    squares = {num:num * Num for num in range(10)}
                         ^^^
NameError: name 'Num' is not defined. Did you mean: 'sum'?
>>> squares = {num:num * num for num in range(10)}
>>> print(squares)
{0: 0, 1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64, 9: 81}
>>> # Or we could use f-strings to assemble a dict to keep game scores:
>>> 
>>> scores = {f"player-{num}":0 for num in range(0, 5)}
>>> print(scores)
{'player-0': 0, 'player-1': 0, 'player-2': 0, 'player-3': 0, 'player-4': 0}
>>> # In the above example, the f-string gets turned into the dict keys (player-0, etc.) and each value is set to 0. You can also operate on t\
uples for setting keys and values. For example, we’ll use a list comprehension to create a list of tuples, then turn the tuples into dict keys\
 and values:
>>> 
>>> my_list = [(f"player-{num}", num * 2) for num in range(0, 5)]
>>> print(my_list)
[('player-0', 0), ('player-1', 2), ('player-2', 4), ('player-3', 6), ('player-4', 8)]
>>> scores = {key:value for (key, value) in my_list}
>>> print(scores)
{'player-0': 0, 'player-1': 2, 'player-2': 4, 'player-3': 6, 'player-4': 8}
>>> 

# Set Comprehensions

my_set = {num for num in [1, 2, 1, 0, 3]}
>>> print(my_set)
{0, 1, 2, 3}
>>> 
>>> 
>>> # Generator Expressions
>>> 
>>> # List comprehension
>>> list_comp = [x ** 2 for x in range(10) if x % 2 == 0]
>>> print(list_comp)
[0, 4, 16, 36, 64]

# Generator Expression

>>> gen_exp = (x ** 2 for x in range(10) if x % 2 == 0)
>>> for num in gen_exp:
...     print(num)
...     
0
4
16
36
64
>>> 

# Generator expressions offer improvements in memory use as execution speed, 
# but are functionally different than lists.

Generators are exhausted, meaning you can only loop over them once, 
and you can’t reference items in a generator without first converting it to a list.

If we try to loop over the generator created in the previous example a second time, 
we won’t see any results.

>>> gen_exp = (x ** 2 for x in range(10) if x % 2 == 0)
>>> for num in gen_exp:
...     print(num)
...     
0
4
16
36
64
>>> for num in gen_exp:
...     print(num)
...     
>>> 
>>> 




'''
