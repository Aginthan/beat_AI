        # Getting multiple user inputs

# x, y = input("Enter Two Values: ").split()
# print(x,y)

        # Getting the type of the variable.
# x = 10
# print(type(x))

        # Can Assign one value to multiple variables.

# x = y = z = "orange"
# print(x)
# print(y)
# print(z)

        # Unpacking

# cars = ["Porche", "Mercedez", "Aston Martin"]
# x, y, z = cars
# print(x)
# print(y)
# print(z)

        # // Adding Types

# x = "Name"
# y = 5

# #print( x + y )  # Not possible because X is a string and y is integer

# print(x, y)   # This is the correct way

        # // Global Variable and Local Variables

# x = "Material"      # This is Global Variable can be used by everyone

# def func():
#     x = "Inside"   # This is a Local Variable which can be only used inside this function
#     return x

# print(func())     # This outputs "Inside"
# print(x)          # This outputs "Material"


# x = "Material"      # This is Global Variable can be used by everyone

# def func():
#     global x
#     x = "Inside"   # Since we used global keyword the global variable is changed inside the function
#     return x

# print(func())     
# print(x)          # Now Both should output the same string


        # // Data Types

# x = " Hello !"                              # str
# x = 20                                      # int
# x = 1.1                                     # float
# x = 1j                                      #complex
# x = ["apple", "Cherry", "Banana"]           #list
# x = ("Apple", "Cherry", "Banana")           #tuple
# x = range(5)                                #range
# x = {"name" : "John", "age": 36}            #dict
# x = {"apple", "banana", "cherry"}           #set
# x = frozenset({"apple", "banana", "cherry"})#frozenset
# x = True                                    #bool
# x = b"Hello"                                #bytes
# x = bytearray(5)                            #bytearray
# x = memoryview(bytes(5))                    #memoryview
# x = None                                    #NoneType

        # // Numeric Data Type

# x = 1
# y = 2.8
# z = 1j

# a = float(x)
# b = int(y)
# c = complex(x)

# print(a)
# print(b)
# print(c)


        # // Random Number Module

# import random

# print(random.randrange(1, 10))          # Prints a random number within this range.

        # // Python Casting

# x = float("2.8")
# print(x)


        # // Multiline Strings

# a = """Hello my name is Aginthan
# Just Roaming around
# One day I will be the greatest"""

# print(a)

        # // String are Arrays

# Strings are just arrays of unicode character and can be referenced with index

# a = "Hello World"
# print(a[1])         # This should output "e" because index of e is 1

