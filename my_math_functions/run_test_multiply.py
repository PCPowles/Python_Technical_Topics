# run_test_multiply.py

import unittest

def multiply(x, y):
    return x * y
    # Bug below
    # return x * x

class TestMultiply(unittest.TestCase):

    def test_multiply(self):
        test_x = 5
        test_y = 10
        self.assertEqual(multiply(test_x, test_y), 50, "Should be 50")

if __name__ == "__main__":
    unittest.main()


'''
    (.venv) PS C:\dev\Python_Technical_Topics> & c:/dev/Python_Technical_Topics/.venv/Scripts/python.exe c:/dev/Python_Technical_Topics/my_math_functions/run_test_multiply.py
F
======================================================================
FAIL: test_multiply (__main__.TestMultiply.test_multiply)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "c:\dev\Python_Technical_Topics\my_math_functions\run_test_multiply.py", line 15, in test_multiply
    self.assertEqual(multiply(test_x, test_y), 50, "Should be 50")
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 25 != 50 : Should be 50

----------------------------------------------------------------------
Ran 1 test in 0.002s

FAILED (failures=1)
(.venv) PS C:\dev\Python_Technical_Topics> 


#================================================================


(.venv) PS C:\dev\Python_Technical_Topics> cd my_math_functions
(.venv) PS C:\dev\Python_Technical_Topics\my_math_functions> python -m unittest run_test_multiply
C:\dev\Python_Technical_Topics\my_math_functions\run_test_multiply.py:22: SyntaxWarning: "\d" is an invalid escape sequence. Such sequences will not work in the future. Did you mean "\\d"? A raw string is also an option.
  (.venv) PS C:\dev\Python_Technical_Topics> & c:/dev/Python_Technical_Topics/.venv/Scripts/python.exe c:/dev/Python_Technical_Topics/my_math_functions/run_test_multiply.py
.
----------------------------------------------------------------------
Ran 1 test in 0.000s

OK
(.venv) PS C:\dev\Python_Technical_Topics\my_math_functions>   

# ///////////////////////////////////////////////////////////////////////////////////////////


Subclassing the TestCase class gives you a bunch of useful assertions that you can use 
to check the validity of your code. 
Here’s the list from the Python documentation:

Method	                            Checks that
assertEqual(a, b)	                a == b
assertNotEqual(a, b)	            a != b
assertTrue(x)	                    bool(x) is True
assertFalse(x)	                    bool(x) is False
assertIs(a, b)	                    a is b
assertIsNot(a, b)	                a is not b
assertIsNone(x)	                    x is None
assertIsNotNone(x)	                x is not None
assertIn(a, b)	                    a in b
assertNotIn(a, b)	                a not in b
assertIsInstance(a, b)	            isinstance(a, b)
assertNotIsInstance(a, b)	        not isinstance(a, b)


Growing your Tests
Standard unittest tests are fine for most projects. 
As your programs grow and organization becomes more complex, 
you might want to consider an alternative testing framework or test runner. 
The 3rd party nose2 and pytest modules are compatible with unittest but do things slightly differently. 
You can find more information in the nose2 documentation and pytest documentation.

'''
