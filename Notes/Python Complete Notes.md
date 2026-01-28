
---

# Table of Contents

- [Python Programming: Core Concepts and Practice](#python-programming-core-concepts-and-practice)
    - [First Program in Python](#first-program-in-python)
    - [Variables and Data Types](#variables-and-data-types)
    - [Relational Operators](#relational-operators)
    - [Type Conversion and Casting](#type-conversion-and-casting)
    - [Taking Input from User](#taking-input-from-user)
    - [Practice Solutions](#practice-solutions)
        - [Practice Question: Sum of Two Numbers](#practice-question-sum-of-two-numbers)
        - [Practice Question: Average Calculation](#practice-question-average-calculation)
- [Python Strings and Logic Breakdown](#python-strings-and-logic-breakdown)
    - [String Basics and Formatting](#string-basics-and-formatting)
    - [String Manipulation](#string-manipulation)
    - [Slicing Techniques](#slicing-techniques)
    - [String Functions](#string-functions)
    - [Control Flow and Indentation](#control-flow-and-indentation)
        - [Conditional Statements](#conditional-statements)
- [Python Lists and Tuples](#python-lists-and-tuples)
    - [Core Concepts: Lists](#core-concepts-lists)
        - [Logic Breakdown: Arrays in C++ VS Lists in Python](#logic-breakdown-arrays-in-c-vs-lists-in-python)
    - [Logic Breakdown: Mutability](#logic-breakdown-mutability)
    - [Slicing in Lists](#slicing-in-lists)
    - [List Methods](#list-methods)
    - [Core Concepts: Tuples](#core-concepts-tuples)
        - [Singular Tuple Logic](#singular-tuple-logic)
    - [Tuple Methods](#tuple-methods)
    - [Practice Solutions](#practice-solutions)
        - [Practice Question 1: Favorite Movies](#practice-question-1-favorite-movies)
        - [Practice Question 2: Palindrome List Check](#practice-question-2-palindrome-list-check)
- [Python Dictionaries and Sets](#python-dictionaries-and-sets)
    - [Core Concepts: Dictionary](#core-concepts-dictionary)
        - [Logic Breakdown: Keys and Indexing](#logic-breakdown-keys-and-indexing)
    - [Nested Dictionaries](#nested-dictionaries)
    - [Dictionary Methods](#dictionary-methods)
        - [Logic Breakdown: `.get()` vs Square Brackets `[]`](#logic-breakdown-get-vs-square-brackets-)
    - [Core Concepts: Sets](#core-concepts-sets)
        - [Logic Breakdown: Mutability in Sets](#logic-breakdown-mutability-in-sets)
    - [Set Methods](#set-methods)
        - [Set Union and Intersection](#set-union-and-intersection)
    - [Practice Solutions](#practice-solutions)
        - [Practice Question 1: Dictionary Storage](#practice-question-1-dictionary-storage)
        - [Practice Question 3: Dynamic Subject Input](#practice-question-3-dynamic-subject-input)
- [Python Loops: While and For Traversals](#python-loops-while-and-for-traversals)
    - [Core Concepts: While Loops](#core-concepts-while-loops)
        - [Searching in a List](#searching-in-a-list)
    - [Logic Breakdown: Break and Continue](#logic-breakdown-break-and-continue)
    - [Core Concepts: For Loops](#core-concepts-for-loops)
        - [Searching with For Loops](#searching-with-for-loops)
    - [The range() Function](#the-range-function)
    - [Practice Solutions](#practice-solutions)
        - [Practice Q1: Square of Numbers](#practice-q1-square-of-numbers)
        - [Practice Q2: Finding index with For Loop](#practice-q2-finding-index-with-for-loop)
        - [Logic Challenges (range, while, and factorial)](#logic-challenges-range-while-and-factorial)
- [Python Functions and Recursion](#python-functions-and-recursion)
    - [Core Concepts: Functions](#core-concepts-functions)
        - [Syntax and Implementation](#syntax-and-implementation)
        - [User-Defined vs. Built-in Functions](#user-defined-vs-built-in-functions)
    - [Default Parameters](#default-parameters)
    - [Practice Solutions: Functions](#practice-solutions-functions)
        - [Q1: Length of List](#q1-length-of-list)
        - [Q2: Print List Elements](#q2-print-list-elements)
        - [Q3: Factorial (Loop version)](#q3-factorial-loop-version)
    - [Core Concepts: Recursion](#core-concepts-recursion)
        - [Logic Breakdown: The 3 Steps of Recursion](#logic-breakdown-the-3-steps-of-recursion)
        - [Factorial using Recursion](#factorial-using-recursion)
    - [Practice Solutions: Recursion](#practice-solutions-recursion)
        - [Sum of First N Natural Numbers](#sum-of-first-n-natural-numbers)
- [Python File I/O (Input/Output)](#python-file-io-inputoutput)
    - [Core Concepts: File Operations](#core-concepts-file-operations)
        - [Basic Syntax: Open, Read, and Close](#basic-syntax-open-read-and-close)
    - [Logic Breakdown: File Modes](#logic-breakdown-file-modes)
    - [Reading and Writing](#reading-and-writing)
        - [Reading a File](#reading-a-file)
        - [Writing to a File](#writing-to-a-file)
    - [The `with` Syntax](#the-with-syntax)
    - [Deleting Files and Using Modules](#deleting-files-and-using-modules)
    - [Practice Solutions](#practice-solutions)
        - [Q1 & Q2: File Content Replacement](#q1-q2-file-content-replacement)
        - [Q3 & Q4: Searching within Files](#q3-q4-searching-within-files)
- [OOP in Python](#oop-in-python)
    - [Classes and Objects](#classes-and-objects)
    - [The Constructor Function (`__init__`)](#the-constructor-function-__init__)
        - [Default vs. Parameterized Constructors](#default-vs-parameterized-constructors)
    - [Class and Instance Attributes](#class-and-instance-attributes)
    - [Methods](#methods)
    - [Static Methods](#static-methods)
    - [Key OOP Pillars](#key-oop-pillars)
        - [1. Abstraction](#1-abstraction)
        - [2. Encapsulation](#2-encapsulation)
    - [Practice Solutions](#practice-solutions)
        - [Q1: Student Percentage Calculation](#q1-student-percentage-calculation)
- [Advanced OOP: Inheritance, Encapsulation, and Polymorphism](#advanced-oop-inheritance-encapsulation-and-polymorphism)
    - [The `del` Keyword](#the-del-keyword)
    - [Private Attributes and Methods](#private-attributes-and-methods)
    - [Inheritance](#inheritance)
        - [1. Single Inheritance](#1-single-inheritance)
        - [2. Multi-level Inheritance](#2-multi-level-inheritance)
        - [3. Multiple Inheritance](#3-multiple-inheritance)
    - [The `super()` Method](#the-super-method)
    - [Class Methods vs. Static Methods](#class-methods-vs-static-methods)
    - [The `@property` Decorator](#the-property-decorator)
    - [Polymorphism: Operator Overloading](#polymorphism-operator-overloading)
        - [Example: Complex Number Addition](#example-complex-number-addition)
    - [Practice Solutions](#practice-solutions)
        - [Q1: Circle Properties](#q1-circle-properties)
        - [Q2: Employee and Engineer (Inheritance)](#q2-employee-and-engineer-inheritance)
        - [Q3: Order Comparison (Operator Overloading)](#q3-order-comparison-operator-overloading)


## First Program in Python

The basic starting point for any Python developer, demonstrating the use of the `print()` function for strings and numerical operations.

```python
# First Program in Python
print("My name is Sher", "I am 20 years old.")
print(23)
print(35+12)

```

---

## Variables and Data Types

This section covers how to store information using **variables** and basic arithmetic logic.

```python
# Variables and Data Types
name = "Sher"
age = 20
is_student = True

# Printing values of variables
print(name)
print(age)
print("My name is", name, "and I am", age, "years old.")

# Note: = is the assignment operator, not an equality check.
age2 = age + 5
print("In 5 years, I will be", age2, "years old.")

# Sum
a = 2
b = 3
sum = a + b
print("The sum is : ", sum)

```

---

## Relational Operators

Used to compare values. These return **Boolean** results (`True` or `False`).

```python
# relational operators
a = 50
b = 20
print(a == b) # Checks if equal
print(a != b) # Checks if not equal
print(a >= b) # Checks if greater than or equal
# etc

```

---

## Type Conversion and Casting

A look at how Python handles different **data types** and how to manually change them.

```python
# Type Conversion
a2 = "2"
b2 = 4.5

# print(type(a2))

# typecasting
# or a3 = float(a2), b2 = str(b2) etc etc
a3 = int(a2) 

sum2 = a3 + b2 # => 6.5
print(sum2)

```

---

## Taking Input from User

Notes and examples on interacting with the user via the console.

* The `input()` statement is used to **accept values** from user.
* The result for `input()` is **always a string**.
* `int(input())` will be an **integer**.
* `float(input())` will be a **float**.

```python
# Example
input("Enter your name: ")

# or store in a variable
name = input("Input your name: ")
print(name)

# Using Type Casting for taking input value
name = input("Enter Your Name: ")
age = int(input("Enter your age: "))
weight = float(input("Enter your weight: "))
print("My name is ", name, "and I am ", age, "years old. and my weight is ", weight)

```

---

## Practice Solutions

Practical applications of the concepts covered above.

### Practice Question: Sum of Two Numbers

> Take Input of two numbers and sum and print the sum.

```python
# Sum Practice
num1 = int(input("Enter first number: "))
num2 = int(input("Enter Second number: "))

sum = num1 + num2

print("The sum is ", sum)

```

### Practice Question: Average Calculation

> Take Input of two numbers and find the average.

```python
# average 
num1 = float(input("Enter first number: "))
num2 = float(input("Enter Second number: "))

sum = num1 + num2
avg = sum/2

print("avg = ", avg)

```

---

Got it—fresh start. I'll keep your notes exactly as you've written them, just polished into a clean, professional structure. No mixing with previous files, and no Table of Contents this time.

---

# Python Strings and Logic Breakdown

## String Basics and Formatting

In Python, strings can be defined using single, double, or triple quotes. Triple quotes are often used for multi-line strings or docstrings.

```python
str1 = "This is a string."
str2 = 'This is a string.'
str3 = """This is a string."""

# new line using escape sequence character
str1 = "This is a string.\n we are creating it in python"
print(str1)

```

---

## String Manipulation

This section covers **concatenation**, finding the **length**, and understanding how to access specific characters.

```python
# concatination in strings (+)
str1 = "Sher"
str2 = "Hassan"
finStr = str1 + str2
print(finStr)

# length of a string (len())
len(finStr)
print(len(finStr))

# accessing characters of string
str = "Sher Hassan"
print(str[2])

# String is imutable // But array is
# str[2] = "h" # This would result in an error
# print(str)

```

---

## Slicing Techniques

**Slicing** allows you to access a range of characters. The **endingIndex** is not included in the result.

```python
# Slice
str = "SherHassan"
# Syntax = str[ startingIndex : endingIndex]  endingIndex is not included
str1 = str[1:4] 
str2 = str[ :4] # same as str[0:4]
str3 = str[2: ] # same as str[2: len(str)]
print(str1)
print(str2)
print(str3)

# Slicing in Negative index
# We can use negative indexing too like str4 = "Apple" whose indexes are "-5,-4,-3,-2,-1" we can use syntax of slice here.
str4 = "Apple"
str5 = str4[-3:-1] # where last index (-1) will not be included
print(str5)

```

---

## String Functions

Python provides built-in methods to manipulate and query strings. Note that many of these **do not modify** the original string because strings are immutable.

```python
# String Functions
str = "i am a coder."

print(str.endswith("er.")) # returns true or false
print(str.capitalize()) # capatalizes 1st character for new string , does not modifies old one
print(str.replace("o", "a")) # does not modifies old one
print(str.replace("coder", "footballer")) # does not modifies old one
print(str.find("o")) # returns 1st index of first occurance
print(str.find("cod")) # returns 1st index of first occurance
print(str.count("a")) # returns number of occurances of substr in string
print(str.count("am")) # returns number of occurances of substr in string

```

---

## Control Flow and Indentation

In languages like C or C++, curly braces `{}` are used to define scope. In Python, we use **Indentation**.

> **Indentation:** In C or C++ we used {} but in python we use correct spacing and format to identify scope. This is called indentation.

### Conditional Statements

The `if/elif/else` structure allows the program to make decisions based on conditions.

```python
# Conditional Statements if/elif/else
# Using an example

marks = int(input("Enter Marks of Student: "))

if(marks < 50):                            # if is checked everytime
    print("Grade: F")
elif(marks >= 50 and marks <= 60):         # one of these elif will be executed according to the condition which will be true
    print("Grade: D")
elif(marks > 60 and marks <= 70):
    print("Grade: C")
elif(marks > 70 and marks <= 80):
    print("Grade: B")
elif(marks > 80  and marks <= 90):
    print("Grade: A")
elif(marks > 90 and marks <= 100):
    print("Grade: A+")
else:                                      # else is executed if all other conditions fail
    print("Invalid Marks")

```

---

# Python Lists and Tuples

---

## Core Concepts: Lists

In Python, **Lists** are a built-in data type that allows you to store a sequence of values. Unlike strings, they can hold elements of different data types.

```python
# Lists
marks = [94.4, 87.5, 95.2, 66.4, 45.1]
print(marks)
print(len(marks)) # Returns length of list
print(type(marks)) # Returns <class 'list'>

# indexing works in lists too as it worked in strings

```

### Logic Breakdown: Arrays in C++ VS Lists in Python

* **Arrays in cpp** have same type of elements.
* **Lists in python** can have different type of elements.
* We can store different types of data in Lists in Python.

```python
# Storing different data types
student = ["karan", 95.4, "Quetta"]
print(student)

```

---

## Logic Breakdown: Mutability

A key distinction in Python is whether a data type is **mutable** (changeable) or **immutable** (unchangeable).

* **Strings vs Lists in python:**
* **Strings** are **immutable** (cannot be modified but be accessed).
* **Lists** are **mutable** (can be modified and also be accessed).



```python
# Strings vs Lists Mutability
str = "hello"
# str[2] = "g"   # ASSIGNMENT NOT ALLOWED IN STRINGS (Immutable)

student = ["karan", 95.4, "Quetta"]
student[2] = "Islamabad" # ASSIGNMENT ALLOWED IN LISTS (Mutable)
print(student)

```

---

## Slicing in Lists

**Slicing** logic remains the same for Lists as it does for strings, including the use of **negative indexes**.

```python
# Slicing remains same for Lists (also negative indexes)
marks = [85, 34, 65, 76, 74]
# print(marks[1:3])
print(marks[-3:-1])

```

---

## List Methods

These methods are specific for **mutating Lists**. Note that they generally return `None` but perform the operation on the **original** list.

```python
# List methods 
myList = [2, 1, 3]

myList.append(4) # [2,1,3,4] Adds element at the end
print(myList)

myList.sort() # [1,2,3,4] Sorting can also be applied to strings as elements in List by sorting them alphabetically
print(myList)

myList.sort(reverse = True) # [4,3,2,1] Sorts in descending order
print(myList)

myList.reverse() # [1,2,3,4] reverses not only numbers or alphabets but any kind of element.
print(myList)

myList.insert(3, 9) # Syntax: list.insert(index, element) Inserts element on given index [1,2,3,9,4]
print(myList)

myList.remove(9) # removes first occurence of element [1,2,3,4]
print(myList)

myList.pop(3) # removes element at index [1,2,3]
print(myList)

# List have many methods which should be read on Python documentation.

```

---

## Core Concepts: Tuples

A **Tuple** is a built-in data type that lets us create an **IMMUTABLE** sequence of values.

* **List** is mutable but **Tuple** is immutable.
* **Indexing** is used.
* Can be accessed but not mutated.

```python
# Tuples in Python
tup = (2,1,3,1)
print(type(tup))
print(tup[0])
print(tup[2])
# tup[3] = 8 # Not allowed

```

### Singular Tuple Logic

* **Empty Tuple:** `empTup = ()`
* **Singular Tuple:** `sinTup = (1,)`
* **Why the comma?** Without it, Python will think you are assigning `1` to a variable named `sinTup` (making it an `int`). The comma shows that it is a **tuple**.

> **Note:** Slicing is same in tuple as in Lists and Strings.

---

## Tuple Methods

Commonly used methods for querying tuples.

```python
# Tuple Methods
tup = (2,1,3,5,1)

# Syntax = tup.index(el) returns index of first occurance
print(tup.index(1)) # returns 1

# Syntax = tup.count(el) returns count of total occurances of element
print(tup.count(1)) # returns 2

```

---

## Practice Solutions

### Practice Question 1: Favorite Movies

Creating a list dynamically using user input and sorting it.

```python
movies = []
print("Enter three favourite movies")
movies.append(input("Enter first movie: "))
movies.append(input("Enter second movie: "))
movies.append(input("Enter third movie: "))
movies.sort()
print(movies)

```

### Practice Question 2: Palindrome List Check

Checking if a list is a palindrome by comparing it to its reverse.

```python
myList = [1, "abc", "abc", 1]
checkList = myList.copy()
checkList.reverse()
print(checkList==myList)

```

---

# Python Dictionaries and Sets

---

## Core Concepts: Dictionary

Dictionaries are used to store data values in **key:value** pairs. They are unordered, mutable (changeable), and do not allow duplicate pairs.

```python
# Dictionary in Python
info = {
    "key": "value",
    "name": "Sher Hassan",
    "learning": "Python",
    "age": 20,
    "is_adult": True,
    "marks": 94.4,
    "subjects": ["DSA", "Coding", "OOP"],
    "toics": ("dict", "set")
}

print(type(info))
print(info["name"]) 
print(info["subjects"])

# Modifying and Adding
info["name"] = "Khan" # overrides name
print(info["name"])
info["surName"] = "Mandokhail" # New key value pair can be added
print(info["surName"])

```

### Logic Breakdown: Keys and Indexing

* **Keys:** Cannot be lists or dictionaries. They must be **immutable** (e.g., numbers, float, bool, tuple).
* **Order:** There is no order (no indexing) in a dictionary.
* **Access:** Instead of indexing, use `dict["key"]` to access a value.

```python
null_dict = {}
print(type(null_dict)) # returns <class 'dict'>

```

---

## Nested Dictionaries

You can store a dictionary inside another dictionary to create a nested structure.

```python
# Nested Dictionaries
myDict = {
    "name": "Sher Hassan",
    "subjects" : {
        "phy": 97,
        "chem": 95,
        "maths": 99
    }
}
print(myDict)
print(myDict["subjects"])
print(myDict["subjects"]["maths"]) # accessing value of key within nested dictionary

```

---

## Dictionary Methods

These built-in methods help manage and retrieve data efficiently.

```python
# Dictionary Methods (Syntax)
# myDict.keys()        -> returns all keys
# myDict.values()      -> returns all values
# myDict.items()       -> returns all (key, val) pairs as tuples
# myDict.get("key")    -> returns value according to key
# myDict.update(newDict)-> inserts specified items to the dictionary

# Typecasting methods
print(list(myDict.keys()))
print(list(myDict.values()))
print(list(myDict.items()))

```

### Logic Breakdown: `.get()` vs Square Brackets `[]`

Using `.get()` is safer for error handling:

* `myDict["name2"]`: Raises an **Error** if the key doesn't exist, stopping code execution.
* `myDict.get("name2")`: Returns **None** if the key doesn't exist, allowing the code to continue running.

```python
# Update Example
myDict.update({"city": "Quetta"})

# Updating with another dictionary
new_dict = {"name": "Lionel Messi", "age": 38, "sport": "Football"}
myDict.update(new_dict)
print(myDict)

```

---

## Core Concepts: Sets

A **Set** is a collection of unordered items. Each element in a set must be **unique** and **immutable**.

* **Duplicate Entries:** Simply ignored by Python.
* **Ordering:** Sets do not maintain order (no indexing).
* **Empty Set Syntax:** Use `setName = set()`. Using `{}` will create an empty dictionary.

```python
collection = {1, 2, 3, 4, "hello", "world", "world"} # Duplicate "world" is ignored
print(collection) 
print(len(collection))

# Empty Set Logic
empSet = {} # This is a dict
empSet = set() # This is a set

```

### Logic Breakdown: Mutability in Sets

**Note:** A Set itself is **mutable** (you can add/remove elements), but the **elements** inside it must be **immutable** (cannot change the value of the element itself). This is why you can store a `tuple` in a set, but not a `list` or `dictionary`.

---

## Set Methods

Common operations to modify or query sets.

```python
# Set Methods (Syntax)
# set.add(el)      -> adds an element
# set.remove(el)   -> removes an element
# set.clear()      -> empties the set
# set.pop()        -> removes a random value and returns it

collection = set()
collection.add(1)
collection.add(2)
collection.add((1, 2, 3)) # Tuple is fine
# collection.add([1, 2, 3]) # Error: List is mutable

print(collection.pop()) # Removes and returns a random element

```

### Set Union and Intersection

These methods allow for mathematical operations between two sets.

```python
set1 = {1, 2, 3}
set2 = {2, 3, 4}

print(set1.union(set2))        # {1, 2, 3, 4} Combines both, unique values only
print(set1.intersection(set2)) # {2, 3} Common values only

```

---

## Practice Solutions

### Practice Question 1: Dictionary Storage

Storing multiple definitions for a key.

```python
pyDict = {
    "table": ["a piece of furniture", "list of facts and figures"],
    "cat": "a small animal"
}
print(pyDict)

```

### Practice Question 3: Dynamic Subject Input

Using the `.update()` method to populate a dictionary with user input.

```python
myDict = {}

myDict.update({input("Enter Name of Subject: "): int(input("Enter Marks of the subject: "))})
myDict.update({input("Enter Name of Subject: "): int(input("Enter Marks of the subject: "))})
myDict.update({input("Enter Name of Subject: "): int(input("Enter Marks of the subject: "))})

print(myDict)

```

---

# Python Loops: While and For Traversals

---

## Core Concepts: While Loops

The **while loop** in Python is used to execute a block of code as long as a specified condition remains true.

```python
# While Loops (Syntax)
# while condition:
#   # some work

count = 1 # iterator
while count <= 10: # iteration
    print(count * count)
    count += 1 
print(count) 

```

### Searching in a List

You can use a while loop to traverse a list and search for specific values by managing the index manually.

```python
nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
count = 0
search = int(input("Enter num to search: "))
while count <= len(nums)-1:
    if nums[count] == search:
        print(count) 
    count += 1  

```

---

## Logic Breakdown: Break and Continue

These keywords provide control over the flow of the loop execution.

* **Break:** Used to **terminate** the loop entirely when encountered.
* **Continue:** Terminates execution in the **current iteration** and continues execution of the loop in the next iteration.

```python
# Break Example
i = 1
while i <= 5:
    print(i)
    if(i==3):
        break
    i += 1

# Continue Example
i = 1
while i <= 5:
    print(i)
    if(i==3):
        continue
    i += 1 # ignores this line cuz it jumps to next iteration on continue so i never updates

```

---

## Core Concepts: For Loops

For loops are used for **sequential traversal**. They are commonly used for iterating over lists, tuples, strings, and ranges.

```python
# For loop Syntax
list = [1, 2, 3]
for el in list:
    print(el)

# For loops with else Syntax
# The else block executes when the loop finishes normally (without a break)
list = [1, 2, 3]
for el in list:
    print(el)
else:
    print("end")    

```

### Searching with For Loops

For loops make searching cleaner as they handle the iteration logic automatically.

```python
name = "sherhassan"
for ch in name:
    if(ch == 'r'):
        print("r found")
        break
    print(ch)    
else:
    print("END")  

```

---

## The range() Function

The `range()` function returns a sequence of numbers. It is highly flexible for controlling loop iterations.

**Syntax:** `range(start?, End, step?)`

* Starts from **0** by default.
* Steps by **1** by default.
* The **End** value is **not included**.

```python
# Example 1: Basic range
for i in range(5):
    print(i) 

# Example 2: Start and End
for i in range(6, 18): # 18 is not included
    print(i) 

# Example 3: Start, End, and Step
for i in range(6, 18, 2): 
    print(i) 

```

---

## Practice Solutions

### Practice Q1: Square of Numbers

```python
nums = [1,2,3,4,5,6,7,8,9,10]
for n in nums:
    print(n*n)

```

### Practice Q2: Finding index with For Loop

```python
nums = [1,2,3,4,5,6,7,8,9,10]
x = 7
idx = 0
for n in nums:
    if(n == x):
        print("Found at idx: ", idx)
    idx += 1

```

### Logic Challenges (range, while, and factorial)

```python
# Question 1: 1 to 100
for i in range(1, 101):
    print(i)

# Question 2: 100 to 1 (Reverse)
for i in range(100, 0, -1):
    print(i)

# Question 3: Multiplication Table
x = int(input("Enter number: "))
for i in range(1, 11):  
    print(x, " X ", i, " = ", x*i)

# Question 4: Sum of first N numbers
x = int(input("Enter a number: "))
y = 0
z = 0
while(y <= x):
    z = z+y
    y += 1
print(z)    

# Question 5: Factorial of N
w = int(input("Enter a number: "))
x = range(1,w+1)
z = 1
y = z+1
for y in x:
    z *= y
    y += 1
    if(y > w):
        break
print(z)    

```

---

# Python Functions and Recursion

---

## Core Concepts: Functions

A **Function** is a block of statements that performs a specific task. Using functions prevents **redundant code** (repeated code), which is considered bad practice in programming.

### Syntax and Implementation

In Python, we use the `def` keyword to define a function. Parameters and return values are optional.

```python
# syntax
# def func_name ( param1, param2..):
#     #some work
#     return value

# Function call
# func_name(arg1, arg2..)

a = 5
b = 10

def sumN (x, y):
    return x+y

print(sumN(a, b))

```

### User-Defined vs. Built-in Functions

* **User-Defined:** Functions created by the programmer (like `sumN` or `calc_avg`).
* **Built-in:** Pre-defined functions in Python like `print()`, `len()`, `type()`, and `range()`.

```python
def printHello():
    print("Hello")

printHello()
printHello()
printHello()

def calc_avg(a, b, c):
    return((a+b+c)/3)

print(calc_avg(94, 93, 99))

```

---

## Default Parameters

You can assign a **default value** to parameters. This value is used if no argument is passed during the function call.

> **Rule:** Default arguments must always come **at the end** of the parameter list.

```python
# Default parameters
def cal_prod(a=1, b=1):
    print(a*b)

cal_prod(3, 6) 

# Valid: Default parameter at the end
def cal_prod2(b, a=1):
    print(a*b)

cal_prod2(6)

```

---

## Practice Solutions: Functions

### Q1: Length of List

```python
def list_len(x):
    return len(x) 

nums = [3,54,3,2,1,3]
print(list_len(nums))

```

### Q2: Print List Elements

```python
nums = [3,54,3,2,1,3]

def print_list(x):
    for el in x: 
        print(el, end=" ")

print_list(nums)

```

### Q3: Factorial (Loop version)

```python
def factN(x):
    fact = 1
    for i in range(1, x+1):
        fact *= i
    return fact    

print(factN(6))

```

---

## Core Concepts: Recursion

**Recursion** occurs when a function calls itself repeatedly. Anything that can be done with a loop can be done with recursion, and vice versa.

### Logic Breakdown: The 3 Steps of Recursion

1. **Work:** The specific task the function performs in the current call.
2. **Recursion Logic:** Calling the function again with a modified value.
3. **Base Case:** The condition that stops the recursion (similar to a while loop condition).

```python
# Example: Printing numbers in reverse and forward using Call Stack
def show(n):
    if(n == 0):  # Step 3: BASE CASE
        return
    print(n, end=" ") # Step 1: Work
    show(n-1)         # Step 2: Recursion logic
    print(n)          # Understand using Stacks for output order

show(10) 

```

### Factorial using Recursion

```python
def fact(n):
    if(n==0 or n==1): # Base Case
        return 1
    return n * fact(n-1)

print(fact(6)) 

```

---

## Practice Solutions: Recursion

### Sum of First N Natural Numbers

```python
a = int(input("Enter a number: "))

def sumNN(x):
    if x <= 0:
        return 0
    return sumNN(x-1) + x

print(sumNN(a))

```

---

# Python File I/O (Input/Output)

---

## Core Concepts: File Operations

Python allows you to perform operations on files, such as reading and writing data. Files are generally categorized into two types:

1. **Text Files:** `.txt`, `.docx`, `.log`, etc.
2. **Binary Files:** `.mp4`, `.mov`, `.png`, `.jpeg`, etc.

### Basic Syntax: Open, Read, and Close

To work with a file, you must open it, perform your tasks, and then close it to free up resources.

```python
# f = open("file_name", "mode") # mode can be r (read) or w (write)
# data = f.read()
# f.close()

# Example
f = open("demo.txt", "r")
data = f.read() # returns data in string
print(data)
print(type(data))  
f.close()

```

---

## Logic Breakdown: File Modes

Modes determine how you interact with the file. By default, Python opens files in **read text ("rt")** mode.

| Character | Meaning |
| --- | --- |
| **'r'** | Open for reading (default). |
| **'w'** | Open for writing; truncates (clears) the file first. |
| **'x'** | Create a new file and open it for writing. |
| **'a'** | Open for writing; appends to the end of the file if it exists. |
| **'b'** | Binary mode. |
| **'t'** | Text mode (default). |
| **'+'** | Open for updating (reading and writing). |

---

## Reading and Writing

### Reading a File

You can read the whole file, a specific number of characters, or line by line.

```python
# f.read()     -> reads entire file
# f.readline() -> reads one line at a time
# f.read(5)    -> reads first 5 characters

f = open("demo.txt", "r")
line1 = f.readline()
print(line1)
line2 = f.readline()
print(line2)
f.close()  

```

### Writing to a File

* **Write ('w'):** Overwrites the existing content.
* **Append ('a'):** Adds to the end of existing content.
* **Note:** If a file does not exist, Python automatically creates it when using `w` or `a`.

```python
# Overwrite
f = open("demo.txt", "w")
f.write("I will learn DataScience too")
f.close() 

# Append
f = open("demo.txt", "a")
f.write("\nand also learn GenAI")
f.close()   

```

---

## The `with` Syntax

The `with` statement is the professional way to handle files. It automatically closes the file once the block of code is finished, even if an error occurs.

```python
# Syntax
# with open("demo.txt", "a") as f:
#     f.read()

# Example
with open("demo.txt", "r") as f:
    data = f.read()
    print(data) 

```

---

## Deleting Files and Using Modules

To delete a file, you must use the `os` module. A **Module** is a library of code written by others that you can import into your project.

```python
import os
# os.remove("demo.txt") # Deletes the file

```

---

## Practice Solutions

### Q1 & Q2: File Content Replacement

Creating a file and replacing specific text inside it.

```python
# Q1: Initial Write
with open("new.txt", "w") as f:
    data = f.write("Hi everyone\nWe are learning file I/O\nusing Java\nI like programming in Java") 

# Q2: Replace Java with Python
with open("new.txt", "r") as f:
    data = f.read()
    
new_data = data.replace("Java", "Python")

with open("new.txt", "w") as f:
    f.write(new_data)

```

### Q3 & Q4: Searching within Files

Functions to check for specific words or find which line a word exists on.

```python
# Q3: Check if word exists
def check_word(x):
        with open("new.txt", "r") as f:
            data = f.read()
            if(data.find(x) != -1):
                print("Found ")
            else:  
                print("Not found")

check_word("Python")

# Q4: Find line number of a word
def check_line(x):
    data = True
    line_no = 1
    with open("new.txt", "r") as f:
        while data:
            data = f.readline()
            if(data.find(x) != -1):
                print("Found at:", line_no)
                return
            line_no += 1
        print("not found")    

check_line("learning") 

```

---

# OOP in Python

Object-Oriented Programming (OOP) allows developers to map code to real-world scenarios by using **objects**. This paradigm focuses on data (objects) rather than just functions.

---

## Classes and Objects

A **Class** is a blueprint for creating objects. An **Object** is an instance of a class.

```python
# Creating a class 
class Student:   # Class name starts with capital letter
    name = "Sher Hassan"

# Creating an object (instance)
s1 = Student()
print(s1.name)   

```

---

## The Constructor Function (`__init__`)

The `__init__()` function is a special method that is automatically executed when an object is initiated.

* **Self Parameter:** The `self` parameter is a reference to the current instance of the class and is used to access variables that belong to the class.

```python
# Basic Constructor
class Student:  
    def __init__(self):  
        print("adding New student in Database")
    name = "Sher Hassan"

s1 = Student() # Constructor called automatically 

# Parameterized Constructor
class Student:  
    def __init__(self, fullName, marks): 
        self.name = fullName
        self.marks = marks
    
s1 = Student("SHERHASSAN", 99) # "SHERHASSAN" passed to fullName
s2 = Student("Enrique Iglesias", 80)
print(s1.name, s1.marks)

```

> **Note:** The data stored inside classes are called **attributes**.

### Default vs. Parameterized Constructors

1. **Default Constructor:** Only has `self` as an argument.
2. **Parameterized Constructor:** Has multiple arguments including `self`.

---

## Class and Instance Attributes

* **Class Attributes:** Common for all objects in a class (e.g., University Name).
* **Instance (Object) Attributes:** Unique for every object (e.g., Student Name).

> **Precedence:** Object attributes have higher precedence than class attributes. If both have the same name, the object attribute will be used.

```python
class Student:  
    universityName = "Bahria University" # Class Attribute
    
    def __init__(self, fullName, marks):
        self.name = fullName  # Object Attribute
        self.marks = marks    # Object Attribute

s1 = Student("SHERHASSAN", 99)
print(s1.universityName) # Accessing via object
print(Student.universityName) # Accessing via class name

```

---

## Methods

**Methods** are functions that belong to objects. They define the behavior of the objects.

```python
class Student:
    def __init__(self, fullName, marks):
        self.name = fullName
        self.marks = marks

    def hello(self):  # Method (compulsory to pass self)
        print("Hello!", self.name)

    def getMarks(self):
        print("Your marks are:", self.marks) 

s1 = Student("Sher Hassan", 99)
s1.hello() 
s1.getMarks() 

```

---

## Static Methods

Static methods do not use the `self` parameter. They are defined using the `@staticmethod` **decorator**.

> **Decorators:** Wrap another function to extend its behavior without permanently modifying it.

```python
class Student:  
    @staticmethod   # Decorator
    def greet():    # No self parameter needed
        print("Hello! Sir")

s1 = Student("SHERHASSAN", 99) 
s1.greet()

```

---

## Key OOP Pillars

### 1. Abstraction

**Abstraction** involves hiding the complex implementation details and only showing the essential features to the user.

```python
class Car:
    def __init__(self):
        self.acc = False
        self.brk = False
        self.clutch = False

    def start(self):
        self.clutch = True
        self.acc = True
        print("Car started ...")

car1 = Car()
car1.start() # Implementation of clutch and acc is hidden

```

### 2. Encapsulation

**Encapsulation** is the process of wrapping data (attributes) and functions (methods) into a single unit (the class). This protects the data from outside interference.

---

## Practice Solutions

### Q1: Student Percentage Calculation

```python
class Student:
    def __init__(self, name, sub1, sub2, sub3):
        self.name = name
        self.sub1 = sub1
        self.sub2 = sub2
        self.sub3 = sub3 

    def getPercentage(self):
        return (self.sub1 + self.sub2 + self.sub3) / 3
    
s1 = Student("Sher Hassan", 99, 100, 98)
print(s1.getPercentage())  

# Attributes can be changed directly
s1.name = "leo"
print(s1.name)

```

---

# Advanced OOP: Inheritance, Encapsulation, and Polymorphism

---

## The `del` Keyword

The `del` keyword is used to delete object properties or the entire object itself.

```python
# Syntax:
# del s1.name
# del s1

class Student:
    def __init__(self, name):
        self.name = name
    
s1 = Student("SHER HASSAN")
print(s1.name)
del s1.name
# print(s1.name) # This would now raise an AttributeError

```

---

## Private Attributes and Methods

In Python, private attributes and methods are meant to be used only within the class. You make an attribute or method private by adding a **double underscore (`__`)** before its name.

```python
class Account:
    def __init__(self, acc_no, acc_pass):
        self.acc_no = acc_no
        self.__acc_pass = acc_pass # Private attribute

    def reset_pass(self):
        print(self.__acc_pass) # Accessible inside the class

acc1 = Account("12345", "abcde")
# print(acc1.__acc_pass) # This will fail (private)
acc1.reset_pass() # This works

```

---

## Inheritance

Inheritance allows a **child (derived)** class to inherit properties and methods from a **parent (base)** class.

### 1. Single Inheritance

A child class inherits from a single parent class.

```python
class Car:
    color = "black"
    @staticmethod
    def start():
        print("car started..")

class toyotaCar(Car):
    def __init__(self, name):
        self.name = name

car1 = toyotaCar("Fortuner")
print(car1.color) # Inherited attribute
car1.start()      # Inherited method

```

### 2. Multi-level Inheritance

A class inherits from a derived class, creating a chain.

```python
class Fortuner(toyotaCar): # Inherits from toyotaCar, which inherits from Car
    def __init__(self, type):
        self.type = type

car1 = Fortuner("diesel")
car1.start() # Inherited from the top-level Car class

```

### 3. Multiple Inheritance

A derived class inherits from multiple base classes.

```python
class A:
    varA = "welcome to class A"
class B:
    varB = "welcome to class B"

class C(A, B):
    varC = "welcome to class C"

c1 = C()
print(c1.varA, c1.varB)

```

---

## The `super()` Method

The `super()` method is used to access and call methods (including the constructor) of the parent class.

```python
class Car:
    def __init__(self, type):
        self.type = type

class toyotaCar(Car):
    def __init__(self, name, type):
        super().__init__(type) # Calls Car's constructor
        self.name = name

car1 = toyotaCar("prius", "hybrid")
print(car1.type) 

```

---

## Class Methods vs. Static Methods

* **Static Methods:** Utility functions; cannot access or modify class/instance state.
* **Class Methods (`@classmethod`):** Bound to the class, not the object. Receives `cls` as the first argument. Used to modify class-level attributes.
* **Instance Methods:** Bound to the object. Receives `self` as the first argument.

```python
class Person:
    name = "anonymous"

    @classmethod 
    def changeName(cls, name):
        cls.name = name # Changes the class attribute directly

p1 = Person()
p1.changeName("Sher Hassan")
print(Person.name) # Prints "Sher Hassan"

```

---

## The `@property` Decorator

The `@property` decorator allows a method to be accessed like an attribute. It is useful for attributes that need to be calculated dynamically based on other data.

```python
class Student:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math

    @property 
    def percentage(self):
        return str((self.phy + self.chem + self.math)/3)+"%"

stu1 = Student(93, 99, 98)
print(stu1.percentage) 
stu1.phy = 86 
print(stu1.percentage) # Recalculates automatically

```

---

## Polymorphism: Operator Overloading

Polymorphism allows the same operator to have different meanings based on context. In Python, this is achieved through **Dunder Methods**.

| Operation | Dunder Method |
| --- | --- |
| `a + b` | `a.__add__(b)` |
| `a - b` | `a.__sub__(b)` |
| `a * b` | `a.__mul__(b)` |
| `a / b` | `a.__truediv__(b)` |

### Example: Complex Number Addition

```python
class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def __add__(self, other): # Overloading the + operator
        newReal = self.real + other.real
        newImg = self.img + other.img
        return Complex(newReal, newImg)

    def show(self):
        print(f"{self.real}j + {self.img}i")
    
com1 = Complex(3,6)
com2 = Complex(2,9)
com3 = com1 + com2 # Uses __add__
com3.show()

```

---

## Practice Solutions

### Q1: Circle Properties

```python
class Circle:
    def __init__(self, radius):
        self.radius = radius
    def Area(self):
        return 3.14*(self.radius)**2
    def Parameter(self):
        return self.radius*4

```

### Q2: Employee and Engineer (Inheritance)

```python
class Employee:
    def __init__(self, role, dept, sal):
        self.role = role
        self.dept = dept
        self.sal = sal
    
    def showDetails(self):
        print(f"Role: {self.role}, Dept: {self.dept}, Salary: {self.sal}")

class Engineer(Employee):
    def __init__(self, role, dept, sal, name, age):
        super().__init__(role, dept, sal)
        self.name = name
        self.age = age

    def showDetails(self):
        super().showDetails()
        print(f"Name: {self.name}, Age: {self.age}")

```

### Q3: Order Comparison (Operator Overloading)

```python
class Order:
    def __init__(self, item, price):
        self.item = item
        self.price = price
    
    def __gt__(self, other): # Overloading >
        if(self.price > other.price):
            print(f"{self.item} > {other.item}")
        elif(self.price < other.price):
            print(f"{self.item} < {other.item}")
        else:
            print(f"{self.item} = {other.item}")

```

---

# Advanced OOP: Inheritance, Encapsulation, and Polymorphism

---

## The `del` Keyword

The `del` keyword is used to delete object properties or the entire object itself.

```python
# Syntax:
# del s1.name
# del s1

class Student:
    def __init__(self, name):
        self.name = name
    
s1 = Student("SHER HASSAN")
print(s1.name)
del s1.name
# print(s1.name) # This would now raise an AttributeError

```

---

## Private Attributes and Methods

In Python, private attributes and methods are meant to be used only within the class. You make an attribute or method private by adding a **double underscore (`__`)** before its name.

```python
class Account:
    def __init__(self, acc_no, acc_pass):
        self.acc_no = acc_no
        self.__acc_pass = acc_pass # Private attribute

    def reset_pass(self):
        print(self.__acc_pass) # Accessible inside the class

acc1 = Account("12345", "abcde")
# print(acc1.__acc_pass) # This will fail (private)
acc1.reset_pass() # This works

```

---

## Inheritance

Inheritance allows a **child (derived)** class to inherit properties and methods from a **parent (base)** class.

### 1. Single Inheritance

A child class inherits from a single parent class.

```python
class Car:
    color = "black"
    @staticmethod
    def start():
        print("car started..")

class toyotaCar(Car):
    def __init__(self, name):
        self.name = name

car1 = toyotaCar("Fortuner")
print(car1.color) # Inherited attribute
car1.start()      # Inherited method

```

### 2. Multi-level Inheritance

A class inherits from a derived class, creating a chain.

```python
class Fortuner(toyotaCar): # Inherits from toyotaCar, which inherits from Car
    def __init__(self, type):
        self.type = type

car1 = Fortuner("diesel")
car1.start() # Inherited from the top-level Car class

```

### 3. Multiple Inheritance

A derived class inherits from multiple base classes.

```python
class A:
    varA = "welcome to class A"
class B:
    varB = "welcome to class B"

class C(A, B):
    varC = "welcome to class C"

c1 = C()
print(c1.varA, c1.varB)

```

---

## The `super()` Method

The `super()` method is used to access and call methods (including the constructor) of the parent class.

```python
class Car:
    def __init__(self, type):
        self.type = type

class toyotaCar(Car):
    def __init__(self, name, type):
        super().__init__(type) # Calls Car's constructor
        self.name = name

car1 = toyotaCar("prius", "hybrid")
print(car1.type) 

```

---

## Class Methods vs. Static Methods

* **Static Methods:** Utility functions; cannot access or modify class/instance state.
* **Class Methods (`@classmethod`):** Bound to the class, not the object. Receives `cls` as the first argument. Used to modify class-level attributes.
* **Instance Methods:** Bound to the object. Receives `self` as the first argument.

```python
class Person:
    name = "anonymous"

    @classmethod 
    def changeName(cls, name):
        cls.name = name # Changes the class attribute directly

p1 = Person()
p1.changeName("Sher Hassan")
print(Person.name) # Prints "Sher Hassan"

```

---

## The `@property` Decorator

The `@property` decorator allows a method to be accessed like an attribute. It is useful for attributes that need to be calculated dynamically based on other data.

```python
class Student:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math

    @property 
    def percentage(self):
        return str((self.phy + self.chem + self.math)/3)+"%"

stu1 = Student(93, 99, 98)
print(stu1.percentage) 
stu1.phy = 86 
print(stu1.percentage) # Recalculates automatically

```

---

## Polymorphism: Operator Overloading

Polymorphism allows the same operator to have different meanings based on context. In Python, this is achieved through **Dunder Methods**.

| Operation | Dunder Method |
| --- | --- |
| `a + b` | `a.__add__(b)` |
| `a - b` | `a.__sub__(b)` |
| `a * b` | `a.__mul__(b)` |
| `a / b` | `a.__truediv__(b)` |

### Example: Complex Number Addition

```python
class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def __add__(self, other): # Overloading the + operator
        newReal = self.real + other.real
        newImg = self.img + other.img
        return Complex(newReal, newImg)

    def show(self):
        print(f"{self.real}j + {self.img}i")
    
com1 = Complex(3,6)
com2 = Complex(2,9)
com3 = com1 + com2 # Uses __add__
com3.show()

```

---

## Practice Solutions

### Q1: Circle Properties

```python
class Circle:
    def __init__(self, radius):
        self.radius = radius
    def Area(self):
        return 3.14*(self.radius)**2
    def Parameter(self):
        return self.radius*4

```

### Q2: Employee and Engineer (Inheritance)

```python
class Employee:
    def __init__(self, role, dept, sal):
        self.role = role
        self.dept = dept
        self.sal = sal
    
    def showDetails(self):
        print(f"Role: {self.role}, Dept: {self.dept}, Salary: {self.sal}")

class Engineer(Employee):
    def __init__(self, role, dept, sal, name, age):
        super().__init__(role, dept, sal)
        self.name = name
        self.age = age

    def showDetails(self):
        super().showDetails()
        print(f"Name: {self.name}, Age: {self.age}")

```

### Q3: Order Comparison (Operator Overloading)

```python
class Order:
    def __init__(self, item, price):
        self.item = item
        self.price = price
    
    def __gt__(self, other): # Overloading >
        if(self.price > other.price):
            print(f"{self.item} > {other.item}")
        elif(self.price < other.price):
            print(f"{self.item} < {other.item}")
        else:
            print(f"{self.item} = {other.item}")

```

---

