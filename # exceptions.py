# exceptions.py
# Exceptions.py

'''
try:
    <code to try>
except ExceptionClass:
    <code to run if exception happens >

'''

'''
try:
    int("a")
except ValueError:
    print("Ooops, can't convert that value to an int!")

print("Reached end of the program.")

'''

'''
try:
    int("a")
except ValueError as error:
    print(f"Something went wrong Message: {error}")

print("Reached end of the program.")

# https://practical.learnpython.dev/06_object_oriented_python/50_exceptions/


'''

'''
try:
    x = int(input("Enter a number: "))
except ValueError:
    print("That number was invalid")



try:
    raise KeyboardInterrupt
finally:
    print("Goodbye")

    >>> try:
...     raise KeyboardInterrupt
... finally:
...     print("Goodbye!")
...         
Goodbye!
Traceback (most recent call last):
  File "<python-input-0>", line 2, in <module>
    raise KeyboardInterrupt
KeyboardInterrupt
>>> 


'''

# https://docs.python.org/3/builtins/exceptions.html
# Best Practices
# Catch More Specific Exceptions First


'''
try:
    my_value = 3.14 / 0
except ZeroDivisionError:
    print("Divide by Zero error")
except ArithmeticError:
    print("General math error")

    '''

# Definitely don’t catch BaseException


# Custom Exceptions

'''
class IncorrectValueError(Exception):
    def __init__(self, value):
        message = f"Got an incorrect value of {value}"
        super().__init__(message)

my_value = int(input("Enter a number: "))
if my_value > 100:
    raise IncorrectValueError(my_value)

'''

class GitHubApiException(Exception):

    def __init__(self, status_code):
        if status_code == 403:
            message = "Rate limit reached. Please wait a minute and try again."
        else:
            message = f"HTTP Status Code was: {status_code}."

        super().__init__(message)


my_message = GitHubApiException(403)
print(f"Class produces error message: {my_message}")

my_message = GitHubApiException(500)
print(f"Class produces error message: {my_message}")


