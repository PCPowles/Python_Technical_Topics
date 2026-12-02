# boolean_logic 20261201 555pm
# Boolean Logic

'''
type                                    truthiness
-----------------------------------     -----------------------------------------------------------------------------	                                	
int	                                    0 is False, all other numbers are True (including negative)	
containers - list, tuple, set, dict	    empty containers evaluate to False, containers with items evaluate to True)	
None	                                False	

-------------------------------------------------------
We talked about boolean types (True and False) earlier. 
True and False are keywords in Python, so make sure you don’t 
name your variables the same thing.


TIP
----
Tip: If you want to test your assumptions about an expression that returns True or False, 
you can pass it into the constructor for booleans: bool(expression).


https://practical.learnpython.dev/04_functions_and_loops/30_boolean_logic/


Sequences
Empty sequences in Python always evaluate to False, including empty strings.

>>> bool("")    # String
False
>>> bool([])    # Empty List
False
>>> bool(set()) # Empty Set
False
>>> bool({})    # Empty Dictionary
False
>>> bool(())    # Empty Tuple
False

Sequences with at least one value will evaluate to True.

>>> bool("Hello")   # String
True
>>> bool([1])       # List
True
>>> bool({1})       # Set
True
>>> bool({1: 1})    # Dictionary
True
>>> bool((1,))      # Tuple
True

None
The None type in Python represents nothing. No returned value. 
It shouldn’t come as a surprise that the truthiness of None is False.

None is commonly used as a placeholder to mean “I haven’t set this value yet.” Since empty strings and sequences evaluate to False, we need to be very careful when we’re checking if a sequence has been declared or not, or if it’s empty. We’ll review this concept again when talking about if statements later in the day.

>>> my_name = None
>>> bool(my_name)
False
>>> my_name = ""
>>> bool(my_name)
False

>>> my_list = None
>>> bool(my_list)
False
>>> my_list = []
>>> bool(my_list)
False

(.venv) PS C:\dev\Python_Technical_Topics> python
Python 3.15.0 (tags/v3.15.0:d220409, Oct  9 2026, 11:55:56) [MSC v.1951 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL (https://aka.ms/python-native-repl)
>>> True
True
>>> False
False
>>> 3 < 5
True
>>> bool(0)
False
>>> bool(-9)
True
>>> # Empty sequences in Python always evaluate to False, including empty strings.
>>> bool("")
False
>>> bool([])
False
>>> bool(set())
False
>>> bool({})
False
>>> bool(())
False
>>> # Sequences with at least one value will evaluate to True.
>>> 
>>> bool("Hello")
True
>>> bool([1])
True
>>> bool({1})
True
>>> bool({1: 1})
True
>>> bool((1, ))
True
>>> bool(None)
False
>>> 
>>> 
>>> my+name = None
  File "<python-input-21>", line 1
    my+name = None
    ^^^^^^^
SyntaxError: cannot assign to expression here. Maybe you meant '==' instead of '='?
>>> my_name = None
>>> bool(my_name)
False
>>> my_name = ""
>>> bool(my_name)
False
>>> my_list = None
>>> bool(my_list)
False
>>> my_list = []
>>> bool(my_list)
False
>>> 

Operation	            Result
----------               -------------------------------------
a or b	                if a is False, then b, else a
a and b	                if a is False, then a, else b
not a	                if a is False, then True, else False


 - not - 
a	                    not a
------                  --------
True	                False
False	                True


>>> True or True
True
>>> True of 
  File "<python-input-82>", line 1
    True of 
         ^^
SyntaxError: invalid syntax
>>> True or False
True
>>> False or False
False
>>> False or True
True
>>> not True
False
>>> not False
True
>>> a = True
>>> b = True
>>> c = False
>>> a and (b or c)
True
>>> a = False
>>> b = False
>>> a or b
False
>>> not (a or b)
True
>>> 









'''