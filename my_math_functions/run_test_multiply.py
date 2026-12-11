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

'''
