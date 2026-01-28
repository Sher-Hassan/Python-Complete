# Functions
# Block of statements that perform a specific task
# syntax
# def func_name ( param1, param2..):
#     #some work
#     return ValueError
# # Function call
# func_name(arg1, arg2..)
# a = 5
# b = 10

# def sumN (x, y):
#     return x+y

# print(sumN(a, b))
# Function prevents redundent code(repeated). Redundent code is bad practice in programming
# Parameters and return is optional in functions

# def printHello():
#     print("Hello")

# printHello()
# printHello()
# printHello()

# def calc_avg(a, b, c):
#     return((a+b+c)/3)

# print(calc_avg(94, 93, 99))

# These were User Defined functions
# There are built in functions we have been using like print(), length(), type(), range()

# Default parameters
# Assigns default value to parameters which is used when no arg is passed (= is used) 
# def cal_prod(a=1, b=1):
#     print(a*b)

# cal_prod(3, 6) 
# # we can use default parameter to a single parameter too but the default arguments must come in the end of parameters
# def cal_prod2(b, a=1):
#     print(a*b)

# cal_prod2(6)

# Practice Question 1 
# def list_len(x):
#     return len(x) 
# nums = [3,54,3,2,1,3]
# print(list_len(nums))
# Practice Question 2
# nums = [3,54,3,2,1,3]
# def print_list(x):
#     for el in x: 
#         print(el, end=" ")
# print_list(nums)
# Practice Question 3
# def factN(x):
#     fact = 1
#     for i in range(1, x+1):
#         fact *= i
#     return fact    

# print(factN(6))    

# Recursion
# When a function calls itself repeatedly
# All the things done in loops can be done in recursion and all the things done in recursion can be done in loops
# Example:
# def show(n):
#     if(n == 0):  # Step 3: Define BASE CASE for ending recursion (it is like condition in while)
#         return
#     print(n, end=" ") # Step 1: Write work done by function
#     show(n-1) # Step 2: Use recursion logic
#     print(n)   # Understand again using Stacks for understanding Output
# show(10) 
# Factorial Example using Recursion
# def fact(n):
#     if(n==0 or n==1):
#         return 1
#     return n * fact(n-1)

# print(fact(6)) 

# Practice Question 1
# a = int(input("Enter a number: "))
# def sumNN(x):
#     if x <= 0:
#         return 0
#     return sumNN(x-1) + x

# print(sumNN(a))