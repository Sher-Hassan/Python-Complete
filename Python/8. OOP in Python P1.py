# OOP in Python
# To map with real world scenarios, we started using objects in code
# Class is a blueprint for creating objects.
# Example Syntax:
# creating class 
# class Student:   # Class name starts with capital letter
#     name = "Sher Hassan"
# # creating object(instance)
# s1 = Student()
# print(s1.name)   

# Constructor Function (__init__ Function)
# All classes have a function called __init__(), which is always executed when the object is bieng initiated
# how to write your own init function(constructor)
# class Student:  
#     def __init__(self):  # Constructor: Always executed on obj creation. Consturctor always takes an argument(must) called self which is a reference to the specific instance (object) of the class being created.
#         print("adding New student in Database")
#     name = "Sher Hassan"
# s1 = Student() # Constructor will be called automatically 

# We can add multiple parameters to constructors
# class Student:  
#     def __init__(self, fullName, marks): #Self is important but we can name it anything like myStd but generally we name it as self
#         self.name = fullName
#         self.marks = marks
#     name = "Sher Hassan"
# s1 = Student("SHERHASSAN", 99) # SHERHASSAN will be passed to argument(fullName)
# s2 = Student("Enrique Iglesias", 80)
# print(s1.name, end=" ")
# print(s1.marks)
# print(s2.name, end=" ")
# print(s2.marks) 
# # The data that is stored inside classes are called attributes("SHERHASSAN", Enrique Iglesias, 99, 80)

# The default constructor will be called if no argument is passed
# The constructor which matches the arguments will be called

# Default Constructors, Parameterized Constructors
# class Student:  
#     # Default constructors
#     def __init__(self):   # Default constructors only has self as argument
#         pass

#     # Parameterized constructors
#     def __init__(self, fullName, marks): # Parameterized constructors has multiple arguments including self
#         self.name = fullName
#         self.marks = marks
#     name = "Sher Hassan"
# s1 = Student("SHERHASSAN", 99)
# s2 = Student("Enrique Iglesias", 80)  

# Class and Instance Attributes
# Class.attr # Class Attribute: Common for all the objects in class
# obj.attr # Object Attribute: different for every object (unique attribute)
# class Student:  
#     universityName = "Bahria University" # Class Attribute: Common for all the objects in class
#     def __init__(self, fullName, marks):
#         self.name = fullName  # Object Attribute: different for every object
#         self.marks = marks  # Object Attribute: different for every object
#     name = "Sher Hassan"
# s1 = Student("SHERHASSAN", 99)
# s2 = Student("Enrique Iglesias", 80)  
# print(s1.universityName, s2.universityName) # Class Attribute will be same for both objects
# print(Student.universityName) # We can access Class Attribute directly by class name
# # Object Attribute's precedence is higher than Class Attribute so it will take over.

# Methods
# Methods are function that belongs to objects.
# Example Syntax
# class Student:
#     def __init__(self, fullName, marks):
#         self.name = fullName
#         self.marks = marks
#     def hello(self):  #This is a method. It is compulsory to pass self param in Methods too
#         print("Hello!", self.name)

#     def getMarks(self):
#         print("Your marks are:", self.marks) # Another method 

# s1 = Student("Sher Hassan", 99)
# s1.hello() 
# s1.getMarks() 

# Practice Question 1
# class Student:
#     def __init__(self,name, sub1, sub2, sub3):
#         self.name = name
#         self.sub1 = sub1
#         self.sub2 = sub2
#         self.sub3 = sub3 

#     def getPercentage(self):
#         return (self.sub1+self.sub2+self.sub3)/3
    
# s1 = Student("Sher Hassan", 99, 100, 98)
# # print(s1.getPercentage())  
# # We can direcly change attributes of specific objects
# s1.name = "leo"
# print(s1.name)

# Static Methods
# Methods that dont use the self parameter
# a method needs self parameter compulsory but for static methods it is not
# we can use a decorater (@staticmethod) before defining static method
# class Student:  
#     def __init__(self, fullName, marks): 
#         self.name = fullName
#         self.marks = marks
#     @staticmethod   # Decorator: For defining static methods
#     def greet(): # The static method
#         print("Hello! Sir")
#     name = "Sher Hassan"
# s1 = Student("SHERHASSAN", 99) 
# s2 = Student("Enrique Iglesias", 80)
# s1.greet()
# s2.greet() 
# Decorators allow us to wrap another function in order to extend the behaviour of the wrapped function, without permanently modifying it

# Important OOP Concepts
# Abstraction: This involves hiding the implementation details of a class and only showing the essential features to the user.
# Example
# class Car:
#     def __init__(self):
#         self.acc = False
#         self.brk = False
#         self.clutch = False

#     def start(self):
#         self.clutch = True
#         self.acc = True
#         print("Car started ...")

# car1 = Car()
# car1.start() # we only get "Car started ..." Other unnecessary info is hidden

# Encapsulation: This is the process of wrapping data and functions into a single unit, known as an object.
# Till now we have been doing Encapsulation using classes for encapsulating data and functions of objects in a class