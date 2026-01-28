# # Dictionary in Python
# # Dictionaries are used to store data values in key:value pairs.
# #They are unordered, mutable(changable) and dont allow duplicate pairs.
# # dict = {
# #     "name": "Sher",
# #     "cgpa": 3.0,
# #     "marks": [98, 97, 95]
# # }
# # dict["name"], dict["cgpa"], dict["marks"]
# # Sytax to assign or add new: dict["key"] = "value"
# # Example:
# info = {
#     "key": "value",
#     "name": "Sher Hassan",
#     "learning": "Python",
#     "age": 20,
#     "is_adult": True,
#     "marks": 94.4,
#     "subjects": ["DSA", "Coding", "OOP"],
#     "toics": ("dict", "set")
# }
# # print(info)
# print(type(info))
# print(info["name"]) 
# print(info["subjects"])
# info["name"] = "Khan" #overrides name
# print(info["name"])
# info["surName"] = "Mandokhail" # New key value pair can be added
# print(info["surName"])
# # Keys cannot be lists or dictionary but they can be numbers, float, bool, tuple basically any datatype that is immutable(ex. tuple is immutable)
# # There is no order (no indexing) in dictionary
# # Instead of indexing we can use dict["key"] to access a value
# null_dict = {}
# print(type(null_dict)) #dict

# Nested Dictionaries
# myDict = {
#     "name": "Sher Hassan",
#     "subjects" : {
#         "phy": 97,
#         "chem": 95,
#         "maths": 99
#     }
# }
# print(myDict)
# print(myDict["subjects"])
# print(myDict["subjects"]["maths"]) # accessing value of key within dictionary in dictionary

# Dictionary Methods (Syntax)
# myDict.keys() # returns all keys
# myDict.values() # returns all values
# myDict.items() # returns all (key, val) pairs as tuples
# myDict.get("key") # returns key according to value
# myDict.update("newDict") # inserts the specified items to the dictionary

# We can use typecasting in these methods
# print(list(myDict.keys()))
# print(len(myDict.keys()))
# print(len(list(myDict.keys())))
# print(list(myDict.values()))
# print(list(myDict.items()))
# pairs = list(myDict.items())
# print(pairs[0])
# # Why myDict.get("key")
# print(myDict["name"]) #Same value
# print(myDict.get("name")) #Same value
# But if key not available
# print(myDict["name2"]) # error
# print(myDict.get("name2")) #no error but returns None
# Error Vs none
# after error the code will not be executed but after returning None the code will run
# myDict.update({"city": "Quetta"})
# print(myDict)  
# # OR (update old dict with new one or add new key values pairs)
# new_dict = {"name": "Lionel Messi", "age": 38, "sport": "Football"}
# myDict.update(new_dict)
# print(myDict)

# Set in Python
#Set is the collection of unordered items(No indexing)
#Each element in a set must be unique and immutable
# we can store anything that is immutable in set like int, float, str, tuple, bool but we cannot store lista and dict because they are mutable.
# collection = {1, 2, 3, 4, "hello", "world", "world"} # Duplicate entries are ignored simply in Sets
# print(collection) # In Set python Sorts itself, there is no order
# print(len(collection)) #Total number of items(duplicate are ignored)
# empSet = {} # XX This is Syntax of empty dict not empty set
# print(type(empSet))
# For empty set Syntax is   setName = set()
# empSet = set() # now this is an empty set
# print(type(empSet))

# Set Methods (Syntax)
# set.add(el) #adds an element el
# set.remove(el) #removes an element el
# set.clear() #empties the set
# set.pop() #removes random value

# NOTE: Set itself is mutable but the elements in sets are immutable we cannot change the value of its elements but we can add remove etc from set. That is why we can pass  tuple but cannot pass list and dictionary

# collection = set()
# collection.add(1)
# collection.add(2)
# collection.add(2)
# collection.remove(2)
# # collection.remove(3) # Error cuz 3 does not exists
# collection.add("Sher Hassan")
# collection.add((1, 2, 3))
# # collection.add([1, 2, 3]) # Cannot add list
# print(collection)
# print(collection.pop()) # Pop returns the removed elem
# print(collection)
# collection.clear()
# print(collection)

# Set Union and Intersection methods (Syntax)
# set.union(set2) #combines both set values and returns new set
# set.intersection(set2) #combines common values and returns new set
# set1 = {1, 2, 3}
# set2 = {2, 3, 4}
# print(set1.union(set2))
# print(set1.intersection(set2))

# Practice Questions
# Qno1
# pyDict = {
#     "table": ["a piece of furniture", "list of facts and figures"],
#     "cat": "a small animal"
# }
# print(pyDict)
# Qno3
# myDict = {}
# # sub1 = input("Enter Name of Subject: ")
# # marks1 = int(input("Enter Marks of the subject: "))
# # sub2 = input("Enter Name of Subject: ")
# # marks2 = int(input("Enter Marks of the subject: "))
# # sub3 = input("Enter Name of Subject: ")
# # marks3 = int(input("Enter Marks of the subject: "))
# myDict.update({input("Enter Name of Subject: "): int(input("Enter Marks of the subject: "))})
# myDict.update({input("Enter Name of Subject: "): int(input("Enter Marks of the subject: "))})
# myDict.update({input("Enter Name of Subject: "): int(input("Enter Marks of the subject: "))})
# print(myDict)

