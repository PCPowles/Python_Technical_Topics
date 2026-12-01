# formatting_example

print("\nExtra Line Before")

print("One Print\nTwo Print New Lines!")

print("Extra New Line After\n")

#---------------------------------------------

print("\t Here's some tabbed output.")

print("Here's some tabbed output.")

print("\nOne Print\n\tOne Tab")

#---------------------------------------------

long_list = list(range(23))
print(long_list)

from pprint import pprint
pprint(long_list)

'''
long_list = list(range(23))
>>> print(long_list)
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]
>>> from pprint import pprint
>>> pprint(long_list)
[0,
 1,
 2,
 3,
 4,
 5,
 6,
 7,
 8,
 9,
 10,
 11,
 12,
 13,
 14,
 15,
 16,
 17,
 18,
 19,
 20,
 21,
 22]
>>> 


* This will become more useful as your Python programs become more complex.

'''