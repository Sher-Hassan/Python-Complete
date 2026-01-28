# Lists
# marks = [94.4, 87.5, 95.2, 66.4, 45.1]
# print(marks)
# print(len(marks))
# print(type(marks))

#indexing works in lists too as it worked in strings

# Arrays in C++ VS Lists in python:
# Arrays in cpp have same type of elements but Lists in python can have different type of elements
# We can store different types of data in Lists in Python
# student = ["karan", 95.4, "Quetta"]
# print(student)

# Strings vs Lists in python:
# Strings are immutable(cannot be modified but be accessed) and Lists are mutable(can be modified and also be accessed)
# str = "hello"
# str[2] = "g"   #ASSIGNMENT NOT ALLOWED IN STRINGS
# student = ["karan", 95.4, "Quetta"]
# student[2] = "Islamabad" #ASSIGNMENT ALLOWED IN LISTS
# print(student)

# Slicing remains same for Lists (also negative indexes)
# marks = [85, 34, 65, 76, 74]
# # print(marks[1:3])
# print(marks[-3:-1])

#List methods (specific for Lists)(mutating Lists)(returns None but sort origional string)

# myList = [2, 1, 3]
# myList.append(4) #[2,1,3,4]
# print(myList)
# myList.sort() #[1,2,3,4] Sorting can also be applied to strings as elements in List by sorting them alphabetically
# print(myList)
# myList.sort(reverse = True) #[4,3,2,1]
# print(myList)
# myList.reverse() #[1,2,3,4] reverses not only numbers or alphabets but any kind of element.
# print(myList)
# myList.insert(3, 9) #Syntax: list.insert(index, element) Inserts element on given index #[1,2,3,9,4]
# print(myList)
# myList.remove(9) #removes first occurence of element [1,2,3,4]
# print(myList)
# myList.pop(3) #removes element at index [1,2,3]
# print(myList)
# # List have many methods which should be read on Python documentation.

# Tuples in Python:
# A built-in data type that lets us create IMMUTABLE sequence of values
# List is mutable but Tuple is immutable
# tup = (2,1,3,1)
# print(type(tup))
# #indexing used
# #can be accessed but not mutated
# print(tup[0])
# print(tup[2])
# #tup[3] = 8 # Not allowed
# # Empty Tuple
# empTup = ()
# # Singular Tuple
# sinTup = (1,)
# # why not sinTup = (1) because Python will think you are assigning 1 to a variable named sinTup(type of sinTup = int) so the comma shows that it is a tuple. sinTup(1,) type of sinTup = tuple
# #Slicing is same in tuple as in Lists and Strings

# # Tuple Methods
# tup = (2,1,3,5,1)
# print(tup.index(1)) # Syntax = tup.index(el) returns index of first occurance, 1
# print(tup.count(1)) # Syntax = tup.count(el) returns count of total occurances of element, 2

# Practice question 1:
# movies = []
# print("Enter three favourite movies")
# movies.append(input("Enter first movie: "))
# movies.append(input("Enter second movie: "))
# movies.append(input("Enter third movie: "))
# movies.sort()
# print(movies)

# Practice question 2:
# myList = [1, "abc", "abc", 1]
# checkList = myList.copy()
# checkList.reverse()
# print(checkList==myList)