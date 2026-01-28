# Loops in Python 
# While Loops (Syntax)
# while condition:
#   #some work
# count = 1 # iterator
# while count <= 10: #iteration
#     print(count * count)
#     count += 1 
# print(count)     
# nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# count = 0
# search = int(input("Enter num to search: "))
# while count <= len(nums)-1:
#     if nums[count] == search:
#         print(count) 
#     count += 1  

# Break and Continue
# Break: Used to terminate loop when encountered
# Continue: Terminates execution in current iteration and continuies execution of loop in the next iteration       
# i = 1
# while i <= 5:
#     print(i)
#     if(i==3):
#         break
#     i += 1
# example
# nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# count = 0
# search = int(input("Enter num to search: "))
# while count <= len(nums)-1:
#     if nums[count] == search:
#         print(count) 
#         break
#     else:
#         print("finding")
#     count += 1  
# #Continue:
# i = 1
# while i <= 5:
#     print(i)
#     if(i==3):
#         continue
#     i += 1       # ignores this line cuz it jumps to next iteration on continue so i never updates

# For Loops
# Used for sequential traversal
# For loop Syntax
# list = [1, 2, 3]
# for el in list:
#     print(el)
# For loops with else Syntax
# list = [1, 2, 3]
# for el in list:
#     print(el)
# else:
#     print("end")    
# For loop can be used for anything that has indexing (list, tuple, string etc)
# Break can also be used in for loop
# name = "sherhassan"
# for ch in name:
#     if(ch == 'r'):
#         print("r found")
#         break
#     print(ch)    
# else:
#     print("END")  
  
# # Practice Q1:
# nums = [1,2,3,4,5,6,7,8,9,10]
# for n in nums:
#     print(n*n)
# Practice Q2:
# nums = [1,2,3,4,5,6,7,8,9,10]
# x = 7
# idx = 0
# for n in nums:
#     if(n == x):
#         print("Found at idx: ", idx)
#     idx += 1

# range(start?, End?, step?)
# Returns a sequence of numbers starting from 0 by default and steps by 1 by default
# Examples:
# seq = range(5)
# for i in seq:
#     print(i)

#  OR

# for i in range(5):
#     print(i) 
# 
# #  Example 2:
# for i in range(6, 18):  # End is not included (18)
#     print(i) 
 
#  Example 3:
# for i in range(6, 18, 2):  # End is not included (18)
#     print(i) 

# Practice Questions
# Question 1
# for i in range(1, 101):
#     print(i)
# Question 2
# for i in range(100, 0, -1):
#     print(i)
# Question 3
# x = int(input("Enter number: "))
# for i in range(1, 11):  
#     print(x, " X ", i, " = ", x*i)
# # Question 4
# x = int(input("Enter a number: "))
# y = 0
# z = 0
# while(y <= x):
#     z = z+y
#     y += 1
# print(z)    
# Question 5
# w = int(input("Enter a number: "))
# x = range(1,w+1)
# z = 1
# y = z+1
# for y in x:
#     z *= y
#     y += 1
#     if(y > w):
#         break
# print(z)    
