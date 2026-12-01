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









'''
