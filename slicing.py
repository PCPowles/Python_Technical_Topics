# slicing
# Slicing
# https://practical.learnpython.dev/05_practical_applications/20_slicing/

'''

>>> my_string = "Hello, World!"
>>> my_string[7:12] # characters 7 to 12
'World'
>>> 

>>> my_string[:5] # from zero to 5
'Hello'
>>> my_string[7:] # from seven to end
'World!'
>>> my_new_string = my_string[:]

>>> my_new_string
'Hello, World!'
>>> my_string[-6:]
'World!'

>>> my_string[-10:-4] #from the end -10, to the end -4
'lo, Wo'
>>> my_list = [1, 3, 3, 7]
>>> my_list[-1]
7
>>> 

 # Stride or Step

>>> my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
>>> my_list[::2] # move forward by 2, or skip every other index
[0, 2, 4, 6, 8]
>>> my_list[::-1] # move backward by 1, and easy way to reverse a list
[9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
>>> my_list[1:7:2] # get every other index between 1 and 7
[1, 3, 5]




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














'''
