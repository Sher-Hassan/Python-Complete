# del Keyword
# Used to delete object properties and object itself
# Syntax:
# del s1.name
# del s1
# Example:
# class Student:
#     def __init__(self, name):
#         self.name = name
    
# s1 = Student("SHER HASSAN")
# print(s1.name)
# del s1.name
# print(s1.name)

# Private(like) attributes & methods
# Conceptual Implementations in Python: Private attributes & methods are meant to be used only within the class and are are not accessible from outside the class.
# class Account:
#     def __init__(self, acc_no, acc_pass):
#         self.acc_no = acc_no
#         self.__acc_pass = acc_pass #To make it private we will only add __  (two dash) before the attriburte
#     def reset_pass(self):
#         print(self.__acc_pass)
# acc1 = Account("12345", "abcde")
# # print(acc1.acc_no) 
# # print(acc1.acc_pass)  # How do I hide acc_pass from accessing cuz it is private? After adding __ before attribute in class defs now it cannot be accessed 
# acc1.reset_pass()  # Now this will work cuz this function is defined inside class Account and any function can access the private attributes of the class it is defined in.
#Another Example for Private:
# class Person:
#     __name = "anonymous" # Private attr
#     def __hello(): # Private Method
#         print("hello person")

# p1 = Person()
# print(p1.__name) # Will not work
# p1.__hello  # Will not work

# Inheritance:
# When one class(child/derived) derives the properties & methods of another class(parent/base).
# class Car:   # Base Class
#     #methods and attr
# class toyotaCar(Car): # Derived Class
#     #Methods and attr derived from Base Class
#     # + its own Methods and attr
# Example:
# class Car:
#     color = "black"
#     @staticmethod
#     def start():
#         print("car started..")

#     @staticmethod
#     def stop():
#         print("car stopped..")
# class toyotaCar(Car):
#     def __init__(self, name):
#         self.name = name
# car1 = toyotaCar("Fortuner")
# car1 = toyotaCar("Prius")

# print(car1.name) 
# print(car1.color) 
# car1.start() 
# car1.stop() 

# Single Inheritance 
#(last example was single inheritance)

# Multi-level Inheritance 
#Example:
# class Car:
#     color = "black"
#     @staticmethod
#     def start():
#         print("car started..")
#     @staticmethod
#     def stop():
#         print("car stopped..")
# class toyotaCar(Car):
#     def __init__(self, name):
#         self.name = name
# class fortuner(toyotaCar): # This will inherit the methods and attr of both toyotaCar and Car
#     def __init__(self, type):
#         self.type = type
# car1 = fortuner("diesel")
# car1.start()

# Multiple Inheritance
# A derived class can inherit methods and attr from multiple base classes. this is called multiple Inheritance.
# Example:
# class A: # Base class 1
#     varA = "welcome to class A"

# class B: # Base class 2
#     varB = "welcome to class B"

# class C(A, B): # derived class from Base class 1 and 2
#     varC = "welcome to class C"

# c1 = C()

# print(c1.varA)
# print(c1.varB)
# print(c1.varC)

# Super method:
# super() method is used to access methods of parent class
# Example:
# class Car:
#     def __init__(self, type):
#         self.type = type
#     @staticmethod
#     def start():
#         print("car started..")
#     @staticmethod
#     def stop():
#         print("car stopped..")

# class toyotaCar(Car):
#     def __init__(self, name, type):
#         super().__init__(type)
#         self.name = name
#         super().start() 

# car1 = toyotaCar("prius", "hybrid")
# print(car1.type) 

# Class methods:
# class method A class method is bound to the class & receives the class as an implicit first argument.
# Note - static method can't access or modify class state & generally for utility.
# Example:
#(Not using class Method)
# class Person:
#     name = "anonymous"
#     def changeName(self, name):
#         self.name = name #Person.name = name OR self.__class__.name = name   For changing class attr name but what if we want to change class directly using function then we use class method. so the changing will take place in class not the obj
# p1 = Person()
# p1.changeName("Sher Hassan")
# print(p1.name)  # Prints (Sher Hassan)
# # by using changeName() we are changing the name of the object created which is p1 but we are not changing the value of class attribute name.
# print(Person.name) # Prints (Anonymous) because class attribute is not changed, but the objects name is changed.
# # Example
# #(using class Method)
# class Person:
#     name = "anonymous"

#     @classmethod # decorator for class decorator
#     def changeName(cls, name):   # First arg is class (cls) and second, third etc can be anything
#         cls.name = name

# p1 = Person()
# p1.changeName("Sher Hassan")
# print(p1.name) # Prints (Sher Hassan)
# print(Person.name) # Prints (Sher Hassan) bcz class method was used to change class attribute.

# So we have learned So far
# 1. Static methods   = methods which does not changes or accesses attributes of class or instance
# 2. class methods (cls) = used when we only want access or use class attributes
# 3. instance methods (self) = used when we only want t0o use instance attributes

# Property
# We use @property decorator on any method in the class to use the method as a property.
# We use it to make something dynamic to changes according to data on which it is calculated using the parameters passed for arguments
# Example:
# (without using property)
# class Student:
#     def __init__(self, phy, chem, math):
#         self.phy = phy
#         self.chem = chem
#         self.math = math
#         self.percentage = str((self.phy + self.chem + self.math)/3)+"%"

# stu1 = Student(93, 99, 98)
# print(stu1.percentage) # This will simply print percentage calculated upon given given data as parameter
# # Suppose we want to change phy marks to 86
# stu1.phy = 86 # Now this will change marks of physics no doubt
# print(stu1.phy) # 86
# print(stu1.percentage) # But percentage will not change because it was already calculated on the prev data
# # To change percentage dynamically acc to data we have to use property decorator
# (with using property)
# class Student:
#     def __init__(self, phy, chem, math):
#         self.phy = phy
#         self.chem = chem
#         self.math = math

#         # No doubt we can use this way
#         # def calcPercentage(self):
#         #     self.percentage = str((self.phy + self.chem + self.math)/3)+"%"

#         # But there is a better way using property

#     @property  # Property decorator
#     def percentage(self):  # Here percentage will be returned as an attribute
#         return str((self.phy + self.chem + self.math)/3)+"%"

# stu1 = Student(93, 99, 98)
# print(stu1.percentage) 
# stu1.phy = 86 
# print(stu1.phy) 
# print(stu1.percentage) # Percentage changed dynamically using property

# Polymorphism: Operator Overloading
# "When the same operator is allowed to have different meaning according to the context."
# Operation,    Description    ,    Dunder Method
#  a + b,       #addition,          a.__add__( b )
#  a - b,       #subtraction,       a.__sub__( b )
#  a * b,       #multiplication,    a.__mul__( b )
#  a / b,       #division,          a.__truediv__( b )
#  a % b,       #modulus,           a.__mod__( b )
# Overloading + operator for complex number (Example)
# Example: adding two complex nums
# (Without using operator overloading)
# class Complex:
#     def __init__(self, real, img):
#         self.real = real
#         self.img = img

#     def showCompNum(self):
#         print(str(self.real) + "j + " + str(self.img) + "i")

#     def addComp(self, comN2):
#         newReal = self.real + comN2.real
#         newImg = self.img + comN2.img
#         return Complex(newReal, newImg)

# com1 = Complex(3,6)
# com2 = Complex(2,9)

# com3 = com1.addComp(com2)
# com3.showCompNum()
# (Without using operator overloading)
# What if i can add complex number using com1 + com2 how to override it?
# # For that purpose we have to use dunder function of + to override its functionality
# class Complex:
#     def __init__(self, real, img):
#         self.real = real
#         self.img = img

#     def showCompNum(self):
#         print(str(self.real) + "j + " + str(self.img) + "i")

#     def __add__(self, comN2): # used dunder function of + (__add__) to override its functionality
#         newReal = self.real + comN2.real
#         newImg = self.img + comN2.img
#         return Complex(newReal, newImg)
    
# com1 = Complex(3,6)
# com2 = Complex(2,9)
# # Now we can use + to add complex problems
# com3 = com1 + com2
# com3.showCompNum()
# By this way we can over ride the functionality of operators using their dunder functions (logic defined inside it
# Reference:
# 3.3.8. Emulating numeric types in https://docs.python.org/3/reference/datamodel.html for more operator overriding options
# Pracrice Question 1:
# class Circle:
#     def __init__(self, radius):
#         self.radius = radius
#     def Area(self):
#         return 3.14*(self.radius)**2
#     def Parameter(self):
#         return self.radius*4
    
# cir1 = Circle(3.67)
# print(cir1.Area())
# print(cir1.Parameter())  

# Pracrice Question 2:
# class Employee:
#     def __init__(self, role, dept, sal):
#         self.role = role
#         self.dept = dept
#         self.sal = sal
    
#     def showDetails(self):
#         print("The Employee is "+self.role+" at "+self.dept+" with salary "+ self.sal)

# emp1 = Employee("SE", "CS", "1000000")
# emp2 = Employee("CM", "TR", "23400")
# emp2.showDetails() 
# emp1.showDetails()  

# class Engineer(Employee):
#     def __init__(self, role, dept, sal, name, age):
#         super().__init__(role, dept, sal)
#         self.name = name
#         self.age = age
#     def showDetails(self):
#         print("The Employee is "+self.role+" at "+self.dept+" with salary "+ self.sal+" Name is "+self.name+" age is "+self.age)

# e1 = Engineer("SE", "CS", "4545345", "Sher Hassan", "20")
# e1.showDetails()

# Question no 3:
# class Order:
#     def __init__(self, item, price):
#         self.item = item
#         self.price = price
    
#     def __gt__(self, ord2):
#         if(self.price > ord2.price):
#             print(self.item+" > "+ord2.item)
#         elif(self.price < ord2.price):
#             print(self.item+" < "+ord2.item)
#         elif(self.price == ord2.price):
#             print(self.item+" = "+ord2.item)
#         else:
#             pass
    
# ord1 = Order("Car", 12323124)
# ord2 = Order("Bike", 12323) 
# ord2>ord1 