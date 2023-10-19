**Instructions:**

1. Fork this repository to your own Gitlab account.
2. Clone the forked repository to your local machine.
3. After completing each exercise: git add, git commit and git push to your forked repository.

# Table of Contents

1. [Variables](#variables)
2. [Data Types](#data-types)
3. [Basic Operators](#basic-operators)
4. [Indentation](#indentation)

## Variables

**What are Variables?**

- Variables are named containers used for storing data in a program.
- They provide a way to label and reference data in memory.
- Variables can hold various types of data, including numbers(int), text(str), and more.
- The process of creating a variable is known as variable declaration.
- Variables should have a unique name within their scope.
- A variable's name typically follows specific naming conventions (e.g., no spaces, starts with a letter or underscore).
- The data stored in a variable can be changed, making them essential for working with dynamic data.

```python
# name in this case is the variable, and it stores the value "Zakumi"

name = "Zakumi"
```

 This is similar to how you used to solve for x in high school :smile:

 ```python
 z = 1

 y = 2

 x + y + z = 0

 x + (2) + (1) = 0

 x + 3 = 0

 x = -3 
 ```

 You can go ahead and print the name variable and see what you get :smile:

 ```python
 # The function 'print' is an in-built function in python. 
 print(name)
 ```

 You can start familarising yourself with python documentation to see what other in-built function are there.

 https://docs.python.org/3/

https://realpython.com/documenting-python-code/

**Instructions:**

1. Use Python variables to store values of different types (integers, floats, strings, booleans).
2. Display messages using the print statement based on the variable values.

## Data Types

**What are data types?**

Data types are used to categorize and manage different types of data. In python you don't need to declare the data type of a variable explicitly.

Python has built-in data types. Here are some of the fundamental data types in Python:

```python
#Integer:
            int
#This represents whole numbers
#Example: 

num1 = 1

num2 = 20

num3 = -222
```

```python
#Floating-Point:
            float
#This represents numbers with decimals
#Example: 

num1 = 3.14

num2 = 2.0 

num3 = -0,23
```

```python
#String
            str
# This represents sequences of characters 
#Example: 

mascot = "Zakumi" 

wifi_password = "W3Th1nkC0dE"

greeting = "Hello world!"
```

```python
#Boolean
            bool
#This binary data with two values
#Examples:
            True

x = 1 

y = 1

#Question is, is x the same/equal to y? See what you get when you run the line below.

print(x=y)
            False
x = 1 

y = 3.14

#Question is, is x the same/equal to y? See what you get when you run the line below.

print(x=y)
```

```python
#List
                list
#This represents an ordered collection of elements
#Elements can be of different data types.
#Example: 
number_list = [1, 2, 3] 

fruit_list =  ['apple', 'banana', 'cherry']
```

```python
#Tuple
                tuple
#Similar to a list, but immutable (cannot be changed after creation).
#Example:

number_tuple = (1,2,3)

colour_tuple = ("red","green","blue")
```

```python
#Dictionary
                dict
#Represents key-value pairs.
#Keys are unique and used to access values.
#Example:

personal_details = {'name': 'Zakumi','age':30}
```     


```python
#Sets
                set
#Represents an unordered collection of unique elements.
#Useful for mathematical set operations.
#Example:

number_set = {1,2,3,4}

fruit_set = {'apple','banana','cherry'}
```

```python
#Nonetype
                None
#We'll get into this later
```

**Instructions:**

Let's attempt solving exercised inside the file `basic_syntax_exercise.py`

1. Explore Python's built-in data types.
2. Use the `type()` function to identify the data types of variables.

## Basic Operators

**Instructions:**

1. Practice using various arithmetic operators for addition, subtraction, multiplication, division, and modulus (remainder).

## Indentation

**Instructions:**

1. Learn about the importance of indentation in Python.
2. You will complete a for loop to print numbers from 0 to 5.

By following this order, you will build a solid foundation in Python basic syntax. 
Make sure to commit your changes and push them to your forked repository after completing each exercise. Good luck!
