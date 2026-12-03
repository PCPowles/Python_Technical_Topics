# Functions

'''

>>> def add_numbers(x, y):
...     return x + y
...     
>>> add_numbers(12, 13)
25
>>> add_numbers(1, 2)
3
>>> print(f"the sum of 1 and 2 is {add_numbers(1, 2)}")
the sum of 1 and 2 is 3
>>> 

# Function Scope
>>> x = 1
>>> y = 2
>>> def add_numbers(x, y):
...     print(f"Inside the function, x = {x} and y = {y}")
...     return x + y
...     
>>> print(f"Outside the function, x = {x} and y = {y}")
Outside the function, x = 1 and y = 2
>>> print(f"The sum aof 5 and 6 is {add_numbers(5, 6)}")
Inside the function, x = 5 and y = 6
The sum aof 5 and 6 is 11
>>> 
>>> 
>>> 

# Positional Arguments vs Keyword Arguments
The x and y arguments for our add_numbers() function are called positional arguments. 
Python also lets us declare keyword arguments. 
Keyword arguments are great for setting default values, because passing them is optional. 
Just remember that keyword arguments must come after any positional arguments. 
Let’s make a more generic function for doing math:

>>> def calculate_numbers(x, y, operation="add"):
...     if operation == "add":
...         return x + y
...     elif operation == "subtract":
...         return x - y
...         
>>> calculate_numbers(2, 3)
5
>>> calculate_numbers(2, 3, "subtract")
-1

>>> calculate_numbers(2, 3, operation="subtract")
-1

# Boolean Logic
>>> 10 > 5
True
>>> 5 > 10
False
>>> 10 > 10
False
>>>  10 >= 10
  File "<python-input-20>", line 1
    10 >= 10
IndentationError: unexpected indent
>>> 10 >= 10
True
>>> 5 < 10
True
>>> 5 < 5
False
>>> 5 <= 5
True
>>> 5 == 5
True
>>> 5 != 5
False
>>> 

# Truthiness

>>> 
>>> 5 == True
False

>>> if 5:
...     print(f"The number 5 is Truthy!")
...     
The number 5 is Truthy!
>>> 


# Boolean Operators
>>> # Boolean Operators
>>> 
>>> a = False
>>> b = False
>>> c = False
>>> a or b or c
False
>>> b = True
>>> a or b or c
True
>>> a and b and c 
False
>>> a = True
>>> c = True
>>> a and b and c 
True
>>> a = False
>>> b = False
>>> not a
True
>>> a and not b
False

# Control statements and looping
# if, else, and elif

def test_number(number):
...     if number < 100:
...         print("This is a pretty small number")
...     elif number ==100:
...         print("This number is alright")
...     else:
...         print("This numver is huge!")
...         
>>> test_number(5)
This is a pretty small number
>>> test_number(99)
This is a pretty small number
>>> test_number(100)
This number is alright
>>> test_number(1000)
This numver is huge!
>>> 

You can also have multiple conditions in an if statement. 
This function prints “Fizzbuzz!” if the number is divisible by both 3 and 5 
(the % or modulo operator returns the remainder from the division of two numbers):

>>> def fizzbuzz(number):
...     if number % 3 == 0 and number % 5 == 0:
...         print("Fizzbuzz!")
...         
>>> fizzbuzz(3)
>>> fizzbuzz(5)
>>> fizzbuzz(15)
Fizzbuzz!
>>> 

Let’s also practice using if to test for an empty list. 
Remember that an empty list is “Falsey”, or resolves to False. 
Write a function to print a list of elements, 
or an error message if the list is empty. 
Print a special message if a list item is None:

>>> def my_func(my_list):
...     if my_list:
...         for item in my_list:
...             if item is None:
...                 print("Got None!")
...             else: 
...                 print(item)
...     else:
...         print("Got an empty list!")
...         
>>> 
>>> my_func([1, 2, 3])
1
2
3
>>> my_func([2, None, "hello", 42])
2
Got None!
hello
42
>>> my_func([])
Got an empty list!
>>> 

# The for loop, range() and enumerate()

>>> my_list = [0, 1, 2]
>>> for num in my_list:
...     print(f"Next value: {num}")
...     
Next value: 0
Next value: 1
Next value: 2


>>> for num in range(0, 3):
...     print(f"Next value: {num}")
...     
Next value: 0
Next value: 1
Next value: 2
>>> 

>>> my_list = ["foo","bar","baz"]
>>> for index, item in enumerate(my_list):
...     print(f"Index: {index}, Item: {item}")
...     
Index: 0, Item: foo
Index: 1, Item: bar
Index: 2, Item: baz
>>> 



my_dict = {"foo":"bar", "hello":"world"}
>>> for key in my_dict:
...     print(f"Key: {key}")
...     
Key: foo
Key: hello
>>> # This is equivalent to...

>>> for key in my_dict.keys():
...     print(f"Keys: {key}")
...     
Keys: foo
Keys: hello
>>> 
>>> for value in my_dict.values():
...     print(f"Value: {value}")
...     
Value: bar
Value: world
>>> 
>>> for key, value in my_dict.items():
...     print(f"Key: {key}, Value: {value}")
...     
Key: foo, Value: bar
Key: hello, Value: world
>>> for key, value in my_dict.items():
...     print(f"Key: {key} = {value}")
...     
Key: foo = bar
Key: hello = world
>>> for key, value in my_dict.items():
...     print(f"Item: {key} = {value}")
...     
Item: foo = bar
Item: hello = world
>>> 

# return
You can use the return keyword to break out of a loop within a function, 
while optionally returning a value.

>>> def is_number_in_list(number_to_check, list_to_search):
...     for num in list_to_search:
...         print(f"Checking {num}...")
...         if num == number_to_check:
...             return True
...     return False
...     
>>> is_number_in_list(2, my_list)
Checking 1...
Checking 2...
True
>>> is_number_in_list(27, my_list)
Checking 1...
Checking 2...
Checking 3...
Checking 4...
Checking 5...
False
>>> 

# while loop
Instead of looping over a sequence, while loops continue looping 
while a certain condition is met (or not met). 
The condition is checked at the beginning of every iteration.

>>> counter = 0
>>> while True:
...     print(f"Counter= {counter}")
...     if counter == 3:
...         break
...     counter += 1
...     
Counter= 0
Counter= 1
Counter= 2
Counter= 3
>>> 
>>> while True:
...     print(f"Counter= {counter}")
...     if counter == 11:
...         break
...     counter += 1
...     
Counter= 3
Counter= 4
Counter= 5
Counter= 6
Counter= 7
Counter= 8
Counter= 9
Counter= 10
Counter= 11
>>> 

>>> counter = 0
>>> while counter < 3:
...     print(f"Counter = {counter}")
...     counter += 1
...     
Counter = 0
Counter = 1
Counter = 2
>>> 

# Nested Loops
Nesting loops is often necessary and sometimes tricky. 
The break keyword will only get you out of whichever loop you’re breaking. 
The only way to exit all loops is with multiple break statements (at each level), 
or the return keyword (inside a function). For example:

>>> names = ["Rose", "Max", "Nina"]
>>> target_letter = 'x'
>>> found = False
>>> for name in names:
...     for char in name:
...         if char == target_letter:
...             found = True
...             break
...     if found:
...         print(f"Found {name} with letter: {target_letter}")
...         break
...         
Found Max with letter: x

*************************************************

Notice how the inner y loop never gets above 2, whereas the outer x loop continues until the end of its range.

>>> for x in range(0, 5):
...     for y in range(0, 5):
...         print(f"x= {x}, y={y}")
...         if y == 2:
...             break
...             
x= 0, y=0
x= 0, y=1
x= 0, y=2
x= 1, y=0
x= 1, y=1
x= 1, y=2
x= 2, y=0
x= 2, y=1
x= 2, y=2
x= 3, y=0
x= 3, y=1
x= 3, y=2
x= 4, y=0
x= 4, y=1
x= 4, y=2
>>> 

# (Optional) Break & Continue


>>> for name in names:
...     print(f"Hello, {name}")
...     if name == "Nina":
...         print(f"Found {name}")
...         break
...         
Hello, Rose
Hello, Max
Hello, Nina
Found Nina
>>> 


>>> for name in names:
...     print(f"Hello, {name}")
...     if name == "Nina":
...         print(f"Found {name}")
...         continue
...         
Hello, Rose
Hello, Max
Hello, Nina
Found Nina
Hello, Philip
>>> 


# names.py

names = ["Jimmy","Rose","Max","Nina","Phillip"]

for name in names:
    if len(name) != 4:
        continue
    
    print(f"Hello, {name}")

    if name == "Nina":
        break

print("Done")

# Using break and continue in nested loops.
>>> names = ["Rose", "Max", "Nina"]
>>> target_letter = 'x'
>>> for name in names:
...     print(f"{name} in outer loop")
...     for char in name:
...         if char == target_letter:
...             print(f"Found {name} with letter: {target_letter}")
...             print("Breaking out of inner loop")
...             break
...             
Rose in outer loop
Max in outer loop
Found Max with letter: x
Breaking out of inner loop
Nina in outer loop


>>> count = 0
>>> while True:
...     count += 1
...     print(count)
...     if count == 5:
...         print(f"Count of {count} reached")
...         continue
...     elif count == 10:
...         break
...         
1
2
3
4
5
Count of 5 reached
6
7
8
9
10
>>> 

*** Be careful that your condition will eventually be met, 
or else your program will get stuck in an infinite loop. 
For production use, it’s better to use asynchronous programming.








'''