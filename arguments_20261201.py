# arguments_20261201
# arguments

'''
Order matters!
A function can accept all of one type or the other, but arguments need to go in a specific order.

All of the required arguments go first. They are then followed by the optional keyword arguments.

What happens when we try to define our arguments with keyword arguments defined first? If you guessed a SyntaxError, you’re correct!


Calling functions with arguments
There are a few important things to know about calling functions with arguments.

Arguments without defaults are required!
Arguments without default values are required by Python. 
Otherwise your function wouldn’t know what to do! If you don’t pass in all the 
required (positional) arguments, you’ll get a TypeError.

(.venv) PS C:\dev\Python_Technical_Topics> python
Python 3.15.0 (tags/v3.15.0:d220409, Oct  9 2026, 11:55:56) [MSC v.1951 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL (https://aka.ms/python-native-repl)
>>> def say_greeting(name, greeting):
...     print(f"{greeting},{name}")
...     
>>> say_greeting("Hola!", "Nina")
Nina,Hola!
>>> say_greeting("Hola!", "Nina ")
Nina ,Hola!
>>> say_greeting("Hola! ", "Nina")
Nina,Hola! 
>>> def say_greeting_with_defaut(name, greeting="Hello", punctuation="1"):
...     print(f"{greeting}, {name}{punctuation}")
...     
>>> def say_greeting_with_defaut(name, greeting="Hello", punctuation="!"):
...     print(f"{greeting}, {name}{punctuation}")
...     
>>> say_greeting_with_defaut("Nina")
Hello, Nina!
>>> say_greeting_with_defaut("Nina", "Good Day")
Good Day, Nina!
>>> def say_greeting_bad(greeting="Hello", name):
  File "<python-input-8>", line 1
    def say_greeting_bad(greeting="Hello", name):
                                           ^^^^
SyntaxError: parameter without a default follows parameter with a default
>>> 
>>> 
>>> 
>>> def say_greeting(name, greeting):
...     print(f"{greeting},{name}.")
...     
>>> say_greeting("Nina")
Traceback (most recent call last):
  File "<python-input-13>", line 1, in <module>
    say_greeting("Nina")
    ~~~~~~~~~~~~^^^^^^^^
TypeError: say_greeting() missing 1 required positional argument: 'greeting'
>>> say_greeting("Nina", "Heyyelllow")
Heyyelllow,Nina.
>>> 
>>> 
>>> 
>>> 
>>> def create_query(language="JavaScript", num_stars=50, sort="desc")
  File "<python-input-19>", line 1
    def create_query(language="JavaScript", num_stars=50, sort="desc")
                                                                      ^
SyntaxError: expected ':'
>>> def create_query(language="JavaScript", num_stars=50, sort="desc"):
...     return f"language:{language}" numstars: {num_stars} sort:{sort}"
...     
  File "<python-input-20>", line 2
    return f"language:{language}" numstars: {num_stars} sort:{sort}"
                                                                   ^
SyntaxError: unterminated string literal (detected at line 2)
>>> def create_query(language="JavaScript", num_stars=50, sort="desc"):
...     return f"language:{language} numstars: {num_stars} sort:{sort}"
...     
>>> create_query()
'language:JavaScript numstars: 50 sort:desc'
>>> create_query(language="Ruby")
'language:Ruby numstars: 50 sort:desc'
>>> create_query(num_stars=1, language="Python", sort="asc")
'language:Python numstars: 1 sort:asc'
>>> def say_greeting(anme, greeting):
...     print(f"{greeting}, {name}.")
...     
>>> say_greeting("Nina", "Hello")
Traceback (most recent call last):
  File "<python-input-26>", line 1, in <module>
    say_greeting("Nina", "Hello")
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
  File "<python-input-25>", line 2, in say_greeting
    print(f"{greeting}, {name}.")
                         ^^^^
NameError: name 'name' is not defined
>>> def say_greeting(name, greeting):
...     print(f"{greeting}, {name}.")
...     
>>> say_greeting("Nina", "Hello")
Hello, Nina.
>>> say_greeting(greeting="Bonjour", name="Max")
Bonjour, Max.
>>> 

>>> # Don't do this!
>>> def add_five_to_list(my_list=[]):
...     my_list.append(5)
...     return my_list
...
>>> # This works like we expected it to.
>>> add_five_to_list()
[5]
>>> # Huh?
>>> add_five_to_list()
[5, 5]
>>> # We see that the original `my_list` is still being modified.
>>> add_five_to_list()
[5, 5, 5]

If you need to use a mutable type like a list as a default, use a marker instead. We’ll cover this technique later in this chapter.

In Python, default arguments are evaluated only once – when the function is defined. Not each time the function is called. 
That means if you use a mutable data type like a list as a default argument, 
it will be reused each time that the function is called.


Naming Functions and Arguments
Because Python is a dynamic language (sometimes called duck-typed) we use names as cues for what our function does, 
the arguments it accepts, and the values it returns.

This is especially important because we generally don’t declare types for our programs 
when we’re first starting out. Note: Python does support Type hinting, but it’s more of an intermediate feature. 
Make sure you have the basics down before learning more about it.

Try to avoid single character names for your functions and variables, unless they have meaning in math.

For example, in this function, x and y are common names used when referring to points, 
so it’s OK to use single-letter names in this scenario.

def add_points(x1, y1, x2, y2):
    return x1 + x2, y1 + y2
For sequences, like lists, it’s appropriate to name them in the plural.

For example, I’d expect a variable called name to be a single string, and a variable called names to be a list of strings.

A great resource to help you figure out the best naming conventions 
to use in your production Python code is a talk by Brandon Rhodes, 
called “The Naming of Ducks: Where Dynamic Types Meet Smart Conventions”.

# https://www.youtube.com/watch?v=YklKUuDpX5c


# Scope inside a function

>>> twitter_info
<function twitter_info at 0x00000279963AAFB0>
>>> twitter_info()
Account inside function: nnja
>>> def twitter_info():
...     twitter_account = "nnja"
...     print(f"Account inside function: {twitter_account}")
KeyboardInterrupt
>>> twitter_info()
Account inside function: nnja
>>> print(f"Account inside function: {twitter_account}")
Traceback (most recent call last):
  File "<python-input-42>", line 1, in <module>
    print(f"Account inside function: {twitter_account}")
                                      ^^^^^^^^^^^^^^^
NameError: name 'twitter_account' is not defined
>>> 



Using variables defined outside of the function
Generally, we want to be careful when using variables defined outside of our function.

Note, that if we try to change the value of a variable defined outside of our function, 
we’ll see the changes in the function, but not outside of it.

You can’t change variables defined outside of the function inside of the function. 
If you try to, your changes will only apply while the function is running. 
Once the function returns, the value goes back to what it was before your function ran.

A little confusing, but let’s see it in action:

>>> name = "Nina"
>>> print(f"Name outside of function: {name}")
Name outside of function: Nina
>>> def try_change_name():
...     name = "Max"
...     print(f"Name inside of function: {name}")
...     
>>> try_change_name()
Name inside of function: Max
>>> print(f"Name outside of function: {name}")
Name outside of function: Nina
>>> 


# TIP
An appropriate use is when using a constant, a variable defined in all caps, 
with the words separated by underscores. 
A constant is a value that we expect to use several times within our code 
and don’t expect its value to change.

>>> ROOT_API_URL = "https://api.github.com"
>>> def api_search_repos_url():
...     return f"{ROOT_API_URL}/search/repositories"
...     
>>> api_search_repos_url()
'https://api.github.com/search/repositories'
>>> 



'''
