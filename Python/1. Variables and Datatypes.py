# ## First Program in Python
# print("My name is Sher", "I am 20 years old.")
# print(23)
# print(35+12)

# ## Variables and Data Types
# name = "Sher"
# age = 20
# is_student = True

# # Printing values of variables
# print(name)
# print(age)
# print("My name is", name, "and I am", age, "years old.")

# # Note: = is the assignment operator, not an equality check.
# age2 = age + 5
# print("In 5 years, I will be", age2, "years old.")

# # Sum
# a = 2
# b = 3
# sum = a + b
# print("The sum is : ", sum)

# #relational operators
# a = 50
# b = 20
# print(a == b)
# print(a != b)
# print(a >= b)
# #etc

# #Type Conversion
# a2 = "2"
# b2 = 4.5


# # print(type(a2))

# # typecasting

# a3 = int(a2) ## or a3 = float(a2), b2 = str(b2) etc etc

# sum2 = a3 + b2 #=> 6.5
# print(sum2)

# TAKING INPUT FROM USER

# input() statement is used to accept values from user
# result for input() is always a string
# int(input())  will be an integer
# float(input()) will be a float

# Example

# input("Enter your name: ")

# or store in a variable

# name = input("Input your name: ")
# print(name)

#Using Type Casting for taking input value

# name = input("Enter Your Name: ")
# age = int(input("Enter your age: "))
# weight = float(input("Enter your weight: "))
# print("My name is ", name, "and I am ", age, "years old. and my weight is ", weight)

# Practice Question: Take Input of two numbers and sum and print the sum

# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter Second number: "))

# sum = num1 + num2

# print("The sum is ", sum)

#average 
# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter Second number: "))

# sum = num1 + num2
# avg = sum/2

# print("avg = ", avg)