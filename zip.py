# zip
# ZIP
https://practical.learnpython.dev/05_practical_applications/30_zip_function/

'''

PS C:\dev\Python_Technical_Topics> python
Python 3.15.0 (tags/v3.15.0:d220409, Oct  9 2026, 11:55:56) [MSC v.1951 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL (https://aka.ms/python-native-repl)
>>> my_string = "Hello, World!"
>>> my_string[7:12] # characters 7 to 12
'World'
>>> my_string[:5] # from zero to 5
'Hello'
>>> my_string[7:] # from seven to end
'World!'
>>> my_new_string = my_string[:]
>>> my_new string
  File "<python-input-5>", line 1
    my_new string
           ^^^^^^
SyntaxError: invalid syntax
>>> my_new_string
'Hello, World!'
>>> my_string[-6:]
'World!'
>>> my_string[-10:-4] for the end -10, to the end -4
  File "<python-input-8>", line 1
    my_string[-10:-4] for the end -10, to the end -4
                      ^^^
SyntaxError: invalid syntax
>>> my_string[-10:-4] #from the end -10, to the end -4
'lo, Wo'
>>> my_list = [1, 3, 3, 7]
>>> my_list[-1]
7
>>> 
>>> 
>>> 
>>> # Stride or Step
>>> 
>>> 
>>> my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
>>> my_list[::2]
[0, 2, 4, 6, 8]
>>> my_list
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
>>> my_list[::-1]
[9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
>>> my_list[1:7:2]
[1, 3, 5]
>>> my_list[1:9:2]
[1, 3, 5, 7]
>>> 
>>> 
>>> 
>>> 
>>> 
>>> names  = ["Bob", "Alice", "Eve"]
>>> scores = [42, 97, 68]
>>> for name, score in zip(names, scores)
  File "<python-input-31>", line 1
    for name, score in zip(names, scores)
                                         ^
SyntaxError: expected ':'
>>> for name, score in zip(names, scores):
...     print(f"{name} had a score of {score}")
...     
Bob had a score of 42
Alice had a score of 97
Eve had a score of 68
>>> scores.pop(-1)
68
>>> for name, score in zip(names, scores):
...     print(f"{name} had a score of {score}")
...     
Bob had a score of 42
Alice had a score of 97
>>> score_dict = dict(zip(names, scores))
>>> print(score_dict)
{'Bob': 42, 'Alice': 97}
>>> names = ["Bob","Alice","Eve"]
>>> score_dict = dict(zip(names, scores))
>>> print(score_dict)
{'Bob': 42, 'Alice': 97}
>>> names
['Bob', 'Alice', 'Eve']
>>> scores = [42, 97, 68]
>>> score_dict = dict(zip(names, scores))
>>> score_dict = dict(zip(names, scores))
>>> print(score_dict)
{'Bob': 42, 'Alice': 97, 'Eve': 68}
>>> 

















'''