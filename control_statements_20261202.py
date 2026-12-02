# control_statements_20261202
# Control Statements 

'''
The if Statement and Conditionals
if in Python means: only run the rest of this code once, if the condition evaluates to True.

Anatomy of an if statement:

Start with the if keyword, followed by a boolean value, an expression that evaluates to True, 
or a value with “Truthiness”.
Add a colon : and a new line
Write the code that will run if the statement is True under a level of indentation


if Statements and Truthiness
if statements also work with items that have a “truthiness” to them.

For example:

The number 0 is False-y, any other number (including negatives) is Truth-y
An empty list, set, tuple or dict is False-y
Any of those structures with items in them are Truth-y


PS C:\dev\Python_Technical_Topics> python
Python 3.15.0 (tags/v3.15.0:d220409, Oct  9 2026, 11:55:56) [MSC v.1951 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL (https://aka.ms/python-native-repl)
>>> if 3 < 5:
...     print("Hello, World!")
...     
Hello, World!
>>> b = False
>>> if not b:
...     print("Negation in action!")
...     
Negation in action!
>>> message = 0
>>> message = "Hi there"
>>> a = 0
>>> if a:
...     print(message)
...     
>>> b = -1
>>> if b:
...     print(message)
...     
Hi there
>>> c = []
>>> if c:
...     print (message)
...     
>>> d = [1, 2, 3]
>>> if d:
...     print(message)
...     
Hi there
>>> e= ""
>>> if e:
...     print(message)
...     
>>> 

# *****************************************************

if Statements and functions
You can easily declare if statements in your functions, 
you just need to mindful of the level of indentation.

Notice how the code belonging to the if statement is indented at two levels.


Nested if Statements
Using the same technique, you can also nest your if statements.


>>> # Nested Ifs
>>> 
>>> def num_info(num):
...     if num > 0:
...         print("Greater than zero")
...         if num > 10:
...             print("Also greater than 10")
...             
>>> num_info(1)
Greater than zero
>>> num_info(11)
Greater than zero
Also greater than 10

How Not To Use if Statements
Remember, comparisons in Python evaluate to True or False. 
With conditional statements, 
we check for that value implicitly. 
In Python, we do not want to compare to True or False with ==.
# Warning - pay attention, because the code below shows what you shouldn’t do.

if (3 < 5) == True:
...     print("Hello")
...     
Hello
>>> if (3 < 5) is True:
...     print("Hello")
...     
Hello
>>> # Do this instead
>>> if 3 < 5:
...     print("Hello")
...     
Hello
>>> 
>>> 
>>> 
>>> a = True
>>> b = [1, 2, 3]
>>> if a is True:
...     print("Hello")
...     
Hello
>>> if b:
...     print("Hello")
...     
Hello
>>> 
>>> if b is True
  File "<python-input-40>", line 1
    if b is True
                ^
SyntaxError: expected ':'
>>> if b is True:
...     print("Hello")
...     
>>> 
>>> 
>>> b
[1, 2, 3]
>>> bool(b)
True
>>> 

# ELSE

else
The else statement is what you want to run if and only if your if statement wasn’t triggered.
An else statement is part of an if statement. If your if statement ran, your else statement will never run.

>>> # ELSE
>>> 
>>> 
>>> a = True
>>> if a:
...     print("Hello")
... else:
...     print("Goodbye")
...     
Hello
>>> a = False
>>> if a:
...     print("Hello")
... else:
...     print("Goodbye")
...     
Goodbye

elif Means Else, If.
elif means else if. It means, if this if statement isn’t considered True, try this instead.

You can have as many elif statements in your code as you want. 
They get evaluated in the order that they’re declared until Python finds one that’s True. 
That runs the code defined in that elif, and skips the rest.

 a = 5
>>> if a > 10:
...     print("Greater than 10")
... elif a < 10:
...     print("Less than 10")
... elif a < 20:
...     print("Less than 20")
... else:
...     print("Dunno")
...     
Less than 10
>>> a = 25
>>> if a > 10:
...     print("Greater than 10")
... elif a < 10:
...     print("Less than 10")
... elif a < 20:
...     print("Less than 20")
... else:
...     print("Dunno")
...     
Greater than 10
>>> a = 19
>>> if a > 10:
...     print("Greater than 10")
... elif a < 10:
...     print("Less than 10")
... elif a < 20:
...     print("Less than 20")
... else:
...     print("Dunno")
...     
Greater than 10
>>> a = -5
>>> if a > 10:
...     print("Greater than 10")
... elif a < 10:
...     print("Less than 10")
... elif a < 20:
...     print("Less than 20")
... else:
...     print("Dunno")
...     
Less than 10
>>> a = "yarf"
>>> if a > 10:
...     print("Greater than 10")
... elif a < 10:
...     print("Less than 10")
... elif a < 20:
...     print("Less than 20")
... else:
...     print("Dunno")
...     
Traceback (most recent call last):
  File "<python-input-64>", line 1, in <module>
    if a > 10:
       ^^^^^^
TypeError: '>' not supported between instances of 'str' and 'int'
>>> 
>>> 
>>> 

# Loops 
# Looping in Python

Looping in Python is a simpler, cleaner process because the Python language prides itself on readability.

Remember you used the in keyword to test if an item was in a sequence? 
When combined with the for keyword, in can be used to indicate looping over each item in the sequence.

The syntax is: 1. for single_item in items 1. followed by a colon : 
1. followed by a new line 1. start a level of indentation 1. 
Add the code you’d like to consider as the body of the loop. 
That is, the code that’ll run multiple times, until there are no more items in the collection. 
1. If running on the REPL, press enter again

Let’s see it in action.

>> # Loops 
>>> 
>>> 
>>> 
>>> 
>>> colors = ["Red","Green","Blue","Orange"]
>>> for color in colors:
...     print("The  color is: {color}")
...     
The  color is: {color}
The  color is: {color}
The  color is: {color}
The  color is: {color}
>>> for color in colors:
...     print(f"The  color is: {color}")
...     
The  color is: Red
The  color is: Green
The  color is: Blue
The  color is: Orange

# https://practical.learnpython.dev/04_functions_and_loops/50_loops/#looping-over-a-range-of-numbers
# Looping over a range of numbers

Let’s say we wanted to duplicate the code in the example JavaScript above, 
that prints out the numbers from 0 to 4.

In order to do this, we’ll need to use a built-in function called range(). 
The range function in python produces a sequence of integers from an optional 
and inclusive start, to a defined and exclusive finish.

In Python2, this function created a list of each number in that sequence. 
As you can imagine, it was horribly inefficient for large ranges. 
In Python3, the range() function returns a new optimized data type. 
It’s great for optimization, but it’s harder for debugging.

* Note

If you want to explicitly see what a call to range() produces for debugging purposes, 
you can pass the result 
into the list() method to see all the values at once. 
For example: list(range(5)). 
Remember that this is inefficient, 
so use it for testing, not in production code.

You’ll notice that this call didn’t include the number 5.

What if we wanted the range from 1 to 4, instead of 0 to 4? range() can be called with start and stop parameters, and the range will start from start.

>>> for num in range(1, 5):
...     print(f"The number is: {num}")
...
The number is: 1
The number is: 2
The number is: 3
The number is: 4

>>> for num in range(5):
...     print(f"The number is: {num}")
...     
The number is: 0
The number is: 1
The number is: 2
The number is: 3
The number is: 4
>>> for num in range(1, 4):
...     print(f"The number is: {num}")
...     
The number is: 1
The number is: 2
The number is: 3
>>> for num in range(1, 5):
...     print(f"The number is: {num}")
...     
The number is: 1
The number is: 2
The number is: 3
The number is: 4
>>> 

You can also pass an a third optional step parameter in. 
Let’s say I quickly wanted to print out all the even numbers from 2 to 10. 
I would call range(2, 11, 2). Remember, 2 is where we’re starting, 11 is one higher 
than where we’re ending (10), and 2 is the step, or the amount to jump between numbers.

>>> for num in range(2, 11, 2):
...     print(f"num: {num}")
...     
num: 2
num: 4
num: 6
num: 8
num: 10
>>> 

What do inclusive and exclusive mean in this context? Exclusive means that the end result will not include 
that number. If you’d like the numbers from 0 to 4, you would call range(5). 
Consider 5 to the stopping point. Inclusive means the range will include the number. 
The start parameter is inclusive, meaning if you’d like the range of numbers from 1 to 4, 
you’d call range(1, 5).

*
If you can’t remember how to use range, don’t forget to call help(range) from the command line.

Looping over items with the index using enumerate.
In Python, we avoid writing code like the JavaScript for loop at the top, but sometimes it’s unavoidable, 
and we need a way to access the index of the items we’re looping through. 
To do that we use a special function called enumerate(). 
The function takes a sequence, like a list, and it returns a list of tuples, 
containing the index of the item in the sequence, and the sequence itself.

Don’t worry about the list of tuples for now, but remember our tuple unpacking from earlier?

>>> point = (2, 5, 11)
>>> x, y, z = point
>>> x
2
>>> y
5
>>> z
11
Because enumerate() returns a structure that looks like a list of tuples under the hood, 
we can take advantage of tuple unpacking in the for loop.

>>> for index, item in enumerate(colors):
...     print(f"Item:{item} is at index: {index}.")
...     
Item:Red is at index: 0.
Item:Green is at index: 1.
Item:Blue is at index: 2.
Item:Orange is at index: 3.

Looping over a dictionary
Now that we know we can use tuple unpacking in a for loop, 
let’s go over how to loop over a dictionary.

Let’s say we have a dictionary of colors with their hex color code used for HTML in websites.

>>> for index, item in enumerate(colors):
...     print(f"Item:{item} is at index: {index}.")
...     
Item:Red is at index: 0.
Item:Green is at index: 1.
Item:Blue is at index: 2.
Item:Orange is at index: 3.
>>> hex_colors = {"Red":"#FF0000","Green":"#008000","Blue":"#0000FF",}
>>> 
>>> for color in hex_colors:
...     print(f"The value of color is actually: {color}")
...     
The value of color is actually: Red
The value of color is actually: Green
The value of color is actually: Blue
>>> 

##
If we want to loop over the key, value pairs in a dictionary, we’ll want to call my_dict.items().

We can use tuple unpacking along with the my_dict.items() 
list to loop over both the keys and the values at the same time.

# https://www.youtube.com/watch?v=OSGv2VnC0go&t=1855s



>>> 
>>> for index, item in enumerate(colors):
...     print(f"Item:{item} is at index: {index}.")
...     
Item:Red is at index: 0.
Item:Green is at index: 1.
Item:Blue is at index: 2.
Item:Orange is at index: 3.
>>> hex_colors = {"Red":"#FF0000","Green":"#008000","Blue":"#0000FF",}
>>> 
>>> for color in hex_colors:
...     print(f"The value of color is actually: {color}")
...     
The value of color is actually: Red
The value of color is actually: Green
The value of color is actually: Blue
>>> for color, hex_value in hex_colors.items():
...     print(f"For color {color}, the hex value is: {hex_value}")
...     
For color Red, the hex value is: #FF0000
For color Green, the hex value is: #008000
For color Blue, the hex value is: #0000FF
>>> 
>>> 
>>> for color, hex_value in hex_colors.items:
...     print(f"For color {color}, the hex value is: {hex_value}")
...     
Traceback (most recent call last):
  File "<python-input-98>", line 1, in <module>
    for color, hex_value in hex_colors.items:
                            ^^^^^^^^^^^^^^^^
TypeError: 'builtin_function_or_method' object is not iterable
>>> for color, hex_value in hex_colors
...     print(f"For color {color}, the hex value is: {hex_value}")
...     
  File "<python-input-99>", line 1
    for color, hex_value in hex_colors
                                      ^
SyntaxError: expected ':'
>>> for color, hex_value in hex_colors:
...     print(f"For color {color}, the hex value is: {hex_value}")
...     
Traceback (most recent call last):
  File "<python-input-100>", line 1, in <module>
    for color, hex_value in hex_colors:
        ^^^^^^^^^^^^^^^^
ValueError: too many values to unpack (expected 2)
>>> 

##########################################################################
# while loops

while loops are a special type of loop in Python. 
Instead of running just once when a condition is met, 
like an if statement, they run forever until a condition is no longer met.

while loops usually need to be accompanied by an always changing sentinel value.

>>> counter = 0
>>> max_val = 4
>>> while counter < max_val:
...     print(f"The count is: {counter}")
...     counter += 1
...     
The count is: 0
The count is: 1
The count is: 2
The count is: 3
>>> 

# without counter increment:

The count is: 0
The count is: 0
The count is: 0
The count is: 0
The count is: 0

~ infinate

Traceback (most recent call last):
  File "<python-input-108>", line 2, in <module>
    print(f"The count is: {counter}")
    ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "c:\Users\pcpow\AppData\Roaming\Code\User\workspaceStorage\bd734697b8f87e88eca2e70f730fb152\ms-python.python\pythonrc.py", line 85, in vscode_displayhook
    def vscode_displayhook(self, value):
    
KeyboardInterrupt

Ctrl + C


*************************************************
Loops and the return statement
Just like in functions, consider the return statement the hard kill-switch of the loop.

>>> names = ["Max","Nina","Rose"]
>>> name_length(names)
Max
Nina
Rose
>>> def name_length(names):
...     for name in names:
...         print(name)
...         if name == "Nina":
...             return "Found the special name Nina"
...             
>>> name_length(names)
Max
Nina
'Found the special name Nina'
>>> 

























'''