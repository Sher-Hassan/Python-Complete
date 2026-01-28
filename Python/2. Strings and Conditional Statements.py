
# str1 = "This is a string."
# str2 = 'This is a string.'
# str3 = """This is a string."""

# new line using escape sequence character
# str1 = "This is a string.\n we are creating it in python"
# print(str1)

# concatination in strings (+)
# str1 = "Sher"
# str2 = "Hassan"
# finStr = str1 + str2
# print(finStr)

# length of a string (len())
# len(finStr)
# print(len(finStr))

# accessing characters of string
# str = "Sher Hassan"
# print(str[2])
#String is imutable // But array is
# str[2] = "h"
# print(str)

# Slice
# str = "SherHassan"
# Syntax = str[ startingIndex : endingIndex]  endingIndex is not included
# str1 = str[1:4] 
# str2 = str[ :4] #same as str[0:4]
# str3 = str[2: ] #same as str[2: len(str)]
# print(str1)
# print(str2)
# print(str3)
# Slicing in Negative index
# We can use negative indexing too like str4 = "Apple" whose indexes are "-5,-4,-3,-2,-1" we can use syntax of slice here.
# str4 = "Apple"
# str5 = str4[-3:-1] #where last index (-1) will not be included
# print(str5)

#String Functions
# str = "i am a coder."
# print(str.endswith("er.")) # returns true or false
# print(str.capitalize()) #capatalizes 1st character for new string , does not modifies old one
# print(str.replace("o", "a")) #does not modifies old one
# print(str.replace("coder", "footballer")) #does not modifies old one
# print(str.find("o")) #returns 1st index of first occurance
# print(str.find("cod")) #returns 1st index of first occurance
# print(str.count("a")) #returns number of occurances of substr in string
# print(str.count("am")) #returns number of occurances of substr in string

# Indentation: In C or C++ we used {} but in python we use correct spacing and format to identify scope. This is called indentation.

# Conditional Statements if/elif/else
# Using an example

# marks = int(input("Enter Marks of Student: "))
# if(marks < 50):                            # if is checked everytime
#     print("Grade: F")
# elif(marks >= 50 and marks <= 60):         # one of these elif will be executed according to the condition which will be true
#     print("Grade: D")
# elif(marks > 60 and marks <= 70):
#     print("Grade: C")
# elif(marks > 70 and marks <= 80):
#     print("Grade: B")
# elif(marks > 80  and marks <= 90):
#     print("Grade: A")
# elif(marks > 90 and marks <= 100):
#     print("Grade: A+")
# else:                                       # else is executed if all other conditions fail
#     print("Invalid Marks")