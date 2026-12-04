#  practical_applications_practice
#  Practical Applications > Practice
#  https://practical.learnpython.dev/05_practical_applications/50_practice/

'''
Comprehensions

PS C:\dev\Python_Technical_Topics> python
Python 3.15.0 (tags/v3.15.0:d220409, Oct  9 2026, 11:55:56) [MSC v.1951 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL (https://aka.ms/python-native-repl)
>>> my_list = [num for num in range(1, 100) if num % 2 == 0]
>>> print(my_list)
[2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66, 68, 70, 72, 74, 76, 78, 80, 82, 84, 86, 88, 90, 92, 94, 96, 98]
>>> from pprint import pprint
>>> pprint(my_list)
[2,
 4,
 6,
 8,
 10,
 12,
 14,
 16,
 18,
 20,
 22,
 24,
 26,
 28,
 30,
 32,
 34,
 36,
 38,
 40,
 42,
 44,
 46,
 48,
 50,
 52,
 54,
 56,
 58,
 60,
 62,
 64,
 66,
 68,
 70,
 72,
 74,
 76,
 78,
 80,
 82,
 84,
 86,
 88,
 90,
 92,
 94,
 96,
 98]
>>> 
>>> import random
>>> my_dict = {num:random.randint(0, 100) for num in my_list}
>>> print(my_dict)
{2: 77, 4: 70, 6: 78, 8: 15, 10: 24, 12: 9, 14: 33, 16: 1, 18: 84, 20: 0, 22: 69, 24: 96, 26: 95, 28: 2, 30: 30, 32: 53, 34: 86, 36: 27, 38: 43, 40: 0, 42: 69, 44: 78, 46: 30, 48: 79, 50: 76, 52: 24, 54: 99, 56: 5, 58: 73, 60: 81, 62: 3, 64: 26, 66: 93, 68: 78, 70: 6, 72: 14, 74: 53, 76: 25, 78: 34, 80: 92, 82: 55, 84: 66, 86: 49, 88: 79, 90: 72, 92: 52, 94: 41, 96: 79, 98: 53}
>>> my_set = {num for num in my_dict.values()}
>>> print(my_set)
{0, 1, 2, 3, 5, 6, 9, 14, 15, 24, 25, 26, 27, 30, 33, 34, 41, 43, 49, 52, 53, 55, 66, 69, 70, 72, 73, 76, 77, 78, 79, 81, 84, 86, 92, 93, 95, 96, 99}
>>> 

Slicing

>>> my_list = ["h", "e", "l", "l", "l", "o", "!"]
>>> len(my_list)
7

>>> my_list[4:6]
['l', 'o']
>>> my_list[4:]
['l', 'o', '!']
>>> my_list[-2:]
['o', '!']
>>> 

>>> my_list = [num for num in range(0, 100)]
>>> my_slice = my_list[30:70:2]
>>> print(my_slice)
[30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66, 68]
>>> my_backwards_slice = my_slice[::-1]
>>> print(my_backwards_slice)
[68, 66, 64, 62, 60, 58, 56, 54, 52, 50, 48, 46, 44, 42, 40, 38, 36, 34, 32, 30]
>>> 



# ZIP

>>> names = ["Nina","Max","Floyd","LLoyd"]
>>> scores = [random.randint(0, 100) for name in names]
>>> scaores
Traceback (most recent call last):
  File "<python-input-32>", line 1, in <module>
    scaores
NameError: name 'scaores' is not defined. Did you mean: 'scores'?
>>> scores
[58, 22, 92, 35]
>>> for name, score in zip(names, scores):
...     print(f"{name} got a score of {score}")
...     
Nina got a score of 58
Max got a score of 22
Floyd got a score of 92
LLoyd got a score of 35
>>> zip_list = zip(names, scores)
>>> print(zip_list)
<zip object at 0x000001981E2AE800>
>>> for name, score in zip_list
  File "<python-input-37>", line 1
    for name, score in zip_list
                               ^
SyntaxError: expected ':'
>>> for name, score in zip_list:
...     print(f"{name} got a score of {score})
...     
  File "<python-input-38>", line 2
    print(f"{name} got a score of {score})
          ^
SyntaxError: unterminated f-string literal (detected at line 2)
>>> for name, score in zip_list:
...     print(f"{name} got a score of {score}")
...     
Nina got a score of 58
Max got a score of 22
Floyd got a score of 92
LLoyd got a score of 35
>>> 

Converting Between Types
Converting between types in Python is one of the most powerful language features.

You can quickly convert between strings, numbers, and various data-types to 
supercharge quickly solving problems. 
You can even use powerful data structures like sets to your advantage.

# Converting Between Numbers and Strings

PS C:\dev\Python_Technical_Topics> python
Python 3.15.0 (tags/v3.15.0:d220409, Oct  9 2026, 11:55:56) [MSC v.1951 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL (https://aka.ms/python-native-repl)
>>> my_list = [num for num in range(1, 100) if num % 2 == 0]
>>> print(my_list)
[2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66, 68, 70, 72, 74, 76, 78, 80, 82, 84, 86, 88, 90, 92, 94, 96, 98]
>>> from pprint import pprint
>>> pprint(my_list)
[2,
 4,
 6,
 8,
 10,
 12,
 14,
 16,
 18,
 20,
 22,
 24,
 26,
 28,
 30,
 32,
 34,
 36,
 38,
 40,
 42,
 44,
 46,
 48,
 50,
 52,
 54,
 56,
 58,
 60,
 62,
 64,
 66,
 68,
 70,
 72,
 74,
 76,
 78,
 80,
 82,
 84,
 86,
 88,
 90,
 92,
 94,
 96,
 98]
>>> 
>>> import random
>>> my_dict = {num:random.randint(0, 100) for num in my_list}
>>> print(my_dict)
{2: 77, 4: 70, 6: 78, 8: 15, 10: 24, 12: 9, 14: 33, 16: 1, 18: 84, 20: 0, 22: 69, 24: 96, 26: 95, 28: 2, 30: 30, 32: 53, 34: 86, 36: 27, 38: 43, 40: 0, 42: 69, 44: 78, 46: 30, 48: 79, 50: 76, 52: 24, 54: 99, 56: 5, 58: 73, 60: 81, 62: 3, 64: 26, 66: 93, 68: 78, 70: 6, 72: 14, 74: 53, 76: 25, 78: 34, 80: 92, 82: 55, 84: 66, 86: 49, 88: 79, 90: 72, 92: 52, 94: 41, 96: 79, 98: 53}
>>> my_set = {num for num in my_dict.values()}
>>> print(my_set)
{0, 1, 2, 3, 5, 6, 9, 14, 15, 24, 25, 26, 27, 30, 33, 34, 41, 43, 49, 52, 53, 55, 66, 69, 70, 72, 73, 76, 77, 78, 79, 81, 84, 86, 92, 93, 95, 96, 99}
>>> 
>>> 
>>> 
>>> my_list = ["h", "e", "l", "l", "l", "o", "!"]
>>> len(my_list)
7
>>> my_list(4:6)
  File "<python-input-15>", line 1
    my_list(4:6)
             ^
SyntaxError: invalid syntax
>>> my_list[4:6]
['l', 'o']
>>> my_list[4:]
['l', 'o', '!']
>>> my_list[-2:]
['o', '!']
>>> 
>>> 
>>> my_list = [num for num in range(0, 100)]
>>> my_slice = my_list[30:70:2]
>>> print(my_slice)
[30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66, 68]
>>> my_backwards_slice = my_slice[::-1]
>>> print(my_backwards_slice)
[68, 66, 64, 62, 60, 58, 56, 54, 52, 50, 48, 46, 44, 42, 40, 38, 36, 34, 32, 30]
>>> 
>>> 
>>> # ZIP
>>> 
>>> names = ["Nina","Max","Floyd","LLoyd"]
>>> scores = [random.randint(0, 100) for name in names]
>>> scaores
Traceback (most recent call last):
  File "<python-input-32>", line 1, in <module>
    scaores
NameError: name 'scaores' is not defined. Did you mean: 'scores'?
>>> scores
[58, 22, 92, 35]
>>> for name, score in zip(names, scores):
...     print(f"{name} got a score of {score}")
...     
Nina got a score of 58
Max got a score of 22
Floyd got a score of 92
LLoyd got a score of 35
>>> zip_list = zip(names, scores)
>>> print(zip_list)
<zip object at 0x000001981E2AE800>
>>> for name, score in zip_list
  File "<python-input-37>", line 1
    for name, score in zip_list
                               ^
SyntaxError: expected ':'
>>> for name, score in zip_list:
...     print(f"{name} got a score of {score})
...     
  File "<python-input-38>", line 2
    print(f"{name} got a score of {score})
          ^
SyntaxError: unterminated f-string literal (detected at line 2)
>>> for name, score in zip_list:
...     print(f"{name} got a score of {score}")
...     
Nina got a score of 58
Max got a score of 22
Floyd got a score of 92
LLoyd got a score of 35
>>> # Converting Between Numbers and Strings
>>> 
>>> 
>>> 
>>> 
>>> 
>>> my_string = str(100)
>>> my_string
'100'
>>> type(my_string)
<class 'str'>
>>> my_int = int(my_string)
>>> my_int
100
>>> type(my_int)
<class 'int'>
>>> float("3.1415")
3.1415
>>> int(3.1415)
3
>>> my_list = list("hello")
>>> my_list
['h', 'e', 'l', 'l', 'o']
>>> str(my_list)
"['h', 'e', 'l', 'l', 'o']"
>>> ''.join(my_list)
'hello'
>>> ','.join(my_list)
'h,e,l,l,o'
>>> '-'.join(my_list)
'h-e-l-l-o'
>>> my_string = "the,quick,brown,fox"
>>> my_string.split(",")
['the', 'quick', 'brown', 'fox']
>>> 









'''