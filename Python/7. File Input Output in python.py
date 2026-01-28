# File I/O in Python
# Python can be used to perform operations on a file. (read and write data)
# Types of all files
# 1. Text Files: .txt, .docx, .log etc
# 2. Binary Files: .mp4, .mov, .png, .jpeg etc.

# Open file, read and close (Syntax)
# f = open("file_name", "mode") #mode can be r: read mode or w: write mode (by defaukt it is read mode)
# data = f.read()
# f.close()
# Example
# f = open("demo.txt", "r")
# data = f.read() #returns data in string
# print(data)
# print(type(data))  
# f.close()

# modes in file I/O
# Character,Meaning
# 'r',open for reading (default)
# 'w',"open for writing, truncating the file first"
# 'x',create a new file and open it for writing
# 'a',"open for writing, appending to the end of the file if it exists"
# 'b',binary mode
# 't',text mode (default)
# '+',open a disk file for updating (reading and writing)
# We can combine two modes like if i want read and text mode i can write "rt" in mode

# Reading a file
# data = f.read() #reads entire file
# data = f.readline() # reads one line at a time
# # we can specify numer of characteristics
# data = f.read(5) # I am
# Example
# f = open("demo.txt", "r")
# line1 = f.readline()
# print(line1)
# line2 = f.readline()
# print(line2)
# line3 = f.readline()
# print(line3)
# f.close()  

# Writing to a file
# Write over: Open file in write mode
# f = open("demo.txt", "w")
# f.write("I will learn DataScience too")
# f.close() 
# Append mode: adds to existing data, Open in append mode
# f = open("demo.txt", "a")
# f.write("\nand also learn GenAI")
# f.close()   
# If we try to write or append a file which does not exists then Python automatically creates that file.

# | Mode | Description |
# |------|------------|
# | `r`  | Open text file for reading. The stream is positioned at the beginning of the file. |
# | `r+` | Open for reading and writing. The stream is positioned at the beginning of the file. |
# | `w`  | Truncate file to zero length or create text file for writing. The stream is positioned at the beginning of the file. |
# | `w+` | Open for reading and writing. The file is created if it does not exist, otherwise it is truncated. The stream is positioned at the beginning of the file. |
# | `a`  | Open for writing. The file is created if it does not exist. The stream is positioned at the end of the file. Subsequent writes always end up at the end of the file, regardless of any `fseek(3)` operations. |
# | `a+` | Open for reading and writing. The file is created if it does not exist. The stream is positioned at the end of the file. Subsequent writes always end up at the end of the file, regardless of any `fseek(3)` operations. |

# With Syntax
# Used as a function to perform I/O on file in that function. "with" automatically closes file
# Syntax
# with open("demo.txt", "a") as f:
#     f.read()
# Example
# with open("demo.txt", "r") as f:
#     data = f.read()
#     print(data) 

# Deleting a file
# using the os modile
# Module( Like a code library) is a file written by another programmer which has a function we can use.
# We can use pip install /Module_name/ to install modules
# Syntax
# import os
# os.remove("demo.txt")
 
# # Practice Question 1
# with open("new.txt", "w") as f:
#     data = f.write("Hi everyone\nWe are learning file I/O\nusing Java\nI like programming in Java") 

# Practice Question 2
# with open("new.txt", "r") as f:
#     data = f.read()
# new_data = data.replace("Java", "Python")
# with open("new.txt", "w") as f:
#     f.write(new_data)
    
# # Practice Question 3
# def check_word(x):
#         with open("new.txt", "r") as f:
#             data = f.read()
#             if(data.find(x) != -1):
#                 print("Found ")
#             else:  
#                 print("Not found")

# check_word("Python")

# Practice Question 4
# def check_line(x):
#     data = True
#     line_no=1
#     with open("new.txt", "r") as f:
#         while data:
#             data = f.readline()
#             if(data.find(x)!= -1):
#                 print("Found at:",line_no)
#                 return
#             line_no+=1
#         print("not found")    

# check_line("learning")      

# # Practice Question 5
# with open("nums.txt", "r") as f:
#     data = list(f.read())
     
#     print(type(data))      