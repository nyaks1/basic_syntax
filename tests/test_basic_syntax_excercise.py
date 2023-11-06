import unittest
from io import StringIO
import sys

class TestBasicSyntax(unittest.TestCase):
    def test_basic_syntax_output(self):
        with StringIO() as captured_output:
            sys.stdout = captured_output

            with open("basic_syntax_exercise.py", "r") as file:
                exec(file.read())

            actual_output = captured_output.getvalue().strip()

        sys.stdout = sys.__stdout__

        expected_output = """10, is an integer variable.
20.5, is a float variable.
'Hello, World!' is a string variable.
'True', is a boolean variable.
'False', is a boolean variable.
10 belongs to <class 'int'>
20.5 belongs to <class 'float'>
'Hello, World!', belongs to <class 'str'>
'True' belongs to <class 'bool'>
'False' belongs to <class 'bool'>
The sum of 'x' and 'y' is: 30.5
The difference between 'x' and 'y' is: -10.5
The product of 'x' and 'y' is: 205.0
The division of 'x' by 'y' is: 0.4878048780487805
The modulus of 'x' and 'y' is: 10.0
0
1
2
3
4
5"""
        self.assertEqual(expected_output, actual_output)


if __name__ == "__main__":
    unittest.main()