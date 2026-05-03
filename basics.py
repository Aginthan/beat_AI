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

# a = "Hello, World"    # This Will print the length of the String
# print(len(a))

# txt = "The best things in life are free!"
# print("free" in txt) # This will output True if the word is present

# if "free" in txt:
#     print("Yes, 'free' is present.")

# print("expensive" not in txt)   # This will out true since there is no expensive

# if "expensive" not in txt:
#     print("No, 'expensive' is NOT present.")

                # // Slicing String

# b = "Hello, World"
# print(b[2:5])         # This will output the letters in index 2 to 5

# print(b[:5])          # This will output upto index 5

# print(b[2:])          # This will output from index 2

# print(b[-5:-2])       # This will output index 2 to 5 from end of the string(backwards)
                
        
                # // Modify Strings

# a = " Hello, World!"

# print(a.upper())                # This will change all to uppercase

# print(a.lower())                # This will change all to lowercase

# print(a.strip())                # This will remove any whitespaces

# print(a.replace("H", "J"))      # This will replace the given letter or word

# print(a.split(","))             # This will split the words and represent as a list within []


                # // String Concatenation

# a = "Hello"
# b = "World"

# c = a + b

# print(c)        # We can combine or add strings

# print(a + " " + b)


                # // Format - Strings (f strings)

# age = 36
# txt = f"My name is John, I am {age}"

# print(txt)      # Using f strings we can add variables and other operations inside the curly brackets

# # The placeholder can include modifier values also
# # Modifier value can be added using : followed by a legal formating type
# # For example .2f is a (modifier) which means keep numbers with 2 decimal place.

# price = 58.678
# txt = f"The Price is {price:.2f}"

# print(txt)


# # Escape Characters are used when illegal characters are being used in a string
# # For Example

# text = "We are so-called \"Sri Lankans\" from the north."
# print(text) # Normally we cannot use "" inside the string, using escape characters it is possible.


# print(text.capitalize())        # Converts First Character to uppercase and rest to lowercase
# print(text.casefold())          # Converts string to lowercase
# print(text.center(50, "_"))     # Returns a centered string if the argument is longer than the string if not
#                         # If not it will return the same string

# print(text.count("r"))

# substring = "north"

# print(text.count(substring, 1, 50))     # Return how many times a character occurs in a string
#                         # We can also search for substrings

# print(text.encode())            # Returns Encoded string

# endswith()	Returns true if the string ends with the specified value
# expandtabs()	Sets the tab size of the string
# find()	Searches the string for a specified value and returns the position of where it was found
# format()	Formats specified values in a string
# format_map()	Formats specified values in a string
# index()	Searches the string for a specified value and returns the position of where it was found
# isalnum()	Returns True if all characters in the string are alphanumeric
# isalpha()	Returns True if all characters in the string are in the alphabet
# isascii()	Returns True if all characters in the string are ascii characters
# isdecimal()	Returns True if all characters in the string are decimals
# isdigit()	Returns True if all characters in the string are digits
# isidentifier()	Returns True if the string is an identifier
# islower()	Returns True if all characters in the string are lower case
# isnumeric()	Returns True if all characters in the string are numeric
# isprintable()	Returns True if all characters in the string are printable
# isspace()	Returns True if all characters in the string are whitespaces
# istitle()	Returns True if the string follows the rules of a title
# isupper()	Returns True if all characters in the string are upper case
# join()	Joins the elements of an iterable to the end of the string
# ljust()	Returns a left justified version of the string
# lower()	Converts a string into lower case
# lstrip()	Returns a left trim version of the string
# maketrans()	Returns a translation table to be used in translations
# partition()	Returns a tuple where the string is parted into three parts
# replace()	Returns a string where a specified value is replaced with a specified value
# rfind()	Searches the string for a specified value and returns the last position of where it was found
# rindex()	Searches the string for a specified value and returns the last position of where it was found
# rjust()	Returns a right justified version of the string
# rpartition()	Returns a tuple where the string is parted into three parts
# rsplit()	Splits the string at the specified separator, and returns a list
# rstrip()	Returns a right trim version of the string
# split()	Splits the string at the specified separator, and returns a list
# splitlines()	Splits the string at line breaks and returns a list
# startswith()	Returns true if the string starts with the specified value
# strip()	Returns a trimmed version of the string
# swapcase()	Swaps cases, lower case becomes upper case and vice versa
# title()	Converts the first character of each word to upper case
# translate()	Returns a translated string
# upper()	Converts a string into upper case
# zfill()	Fills the string with a specified number of 0 values at the beginning


        # //  Boolean Values

# a = 200
# b = 33

# if b > a:
#     print("b is greater than a")

# else:
#     print("a is greater than b")


# print(bool("Hello"))            # Almost any value is true
# print(bool(15))

# print(bool(""))                 # Except for Empty strings
# print(bool(0))                  # Except for 0
# print(bool(["apple", "cherry", "banana"]))      # Any list, tuple, set and dictionary are true except empty ones

# The following will return false

# print(bool(False))
# print(bool(None))
# print(bool(0))
# print(bool(""))
# print(bool(()))
# print(bool([]))
# print(bool({}))

# # We can create functions that return boolean value

# def myfunction():
#     return True

# print(myfunction())

# if myfunction():
#     print("Yes!")

# else:
#     print("No!")

# # Python has built in functions that return boolean value

# x = 200

# print(isinstance(x, str))       # This will return false since x is an integer.


                # // Python Operators

# +       # Addition
# -       # Subtraction
# *       # Multiplication
# /       # Division
# %       # Modulus
# **      # Exponentiation (Power of)
# //      # Floor division

# Operator                      # Example

# +=                              x += 3
# -=                              x -= 3
# *=                              x *= 3
# /=                              x /= 3
# %=                              x %= 3
# //=                             x //= 3
# **=                             x **= 3
# &=                              x &= 3
# |=                              x |= 3
# ^=                              x ^= 3
# >>=                             x >>= 3
# <<=                             x <<= 3
# :=                              print(x := 3)




# The Walrus operator

# numbers = [1, 2, 3, 4, 5]

# if (count := len(numbers)) > 3:
#     print(f"List has {count} elements")


# # Chaining Comparison Operators

# x = 5
# print( 1 < x < 5)

# print(1 < x and x < 10)

# # Logical Operators

# # and             # Returns True if both statements are true

# # or              # Returns True if one of either is true

# # not             # Reverse the result, returns false if the result is true

# # Identity Operators

# ''' Identity Operators are used to compare the objects, not if they are equal
# but if they are same object with same memory location '''

# is              # Returns True if both variables are the same object

# is not          # Returns True if both variables are not the same object

#%%

# x = ["apple", "banana"]
# y = ["apple", "banana"]
# z = x

# print(x is z)
# print(x is y)
# print(x == y)

#%%

                # //  Membership operators

# in      # Returns true if a sequence with the specified value present in the object
# not in  # Returns true if not present

fruits = ["apple", "banana", "cherry"]
print("pineapple" not in fruits)


                # // Bitwise Operators

# & 	AND	                Sets each bit to 1 if both bits are 1	x & y	
# |	OR	                Sets each bit to 1 if one of two bits is 1	x | y	
# ^	XOR	                Sets each bit to 1 if only one of two bits is 1	x ^ y	
# ~	NOT	                Inverts all the bits	~x	
# <<	Zero fill left shift	Shift left by pushing zeros in from the right and let the leftmost bits fall off	x << 2	
# >>	Signed right shift	Shift right by pushing copies of the leftmost bit in from the left, and let the rightmost bits fall off	x >> 2


                # // Operator Precedence

# Describes the order in which the operations are performed

# Parantheses has the highest precedence

        # Order

# parantheses                                                   ()
# Exponentiation                                                **
# Unary plus, Unary Minus, and bitwise NOT                      +x -x ~x
# multiplication, division, floor division and modulus          * / // %
# Addition and Subtraction                                      + -
# bitwise left and right shifts                                 << >>
# Bitwise AND                                                   &
# Bitwise XOR                                                   ^
# Bitwise OR                                                    |
# Comparisons, Identity and membership operators                ==, !=, >, >=, <, <=, is, is not, in, not in
# Logical NOT                                                   not
# AND                                                           and
# or                                                            OR


# if two operators has same precedence we evaluate from left to right

#print(5 + 4 - 7 + 3)

                # // Python LISTS

# Lists are used to store multiple items in a single variable
# Lists are one of four data types used to store collections of data, others are Tuple, set and dictionary

thislist = ["apple", "banana", "cherry"]
print(thislist)

# .. Features of lists

# Ordered - It means the items has a defined order and that will not change.
        # if we add any new item it will be placed at the end of the list

# Changeable - Means we can add, remove and change items in the list after it has been created

# Allow duplicates - Since the lists are indexed, the items can have same value.
# --------

# To determine the length of the list

print(len(thislist))  # We use len function to determine the length

# ---------

# List - List Data types

# List items can be any data types. Strings, integers and boolean data types
# Also one list can contain multiple or different data types

list1 = ["abc", 34, True, 40, "male"]
print(list1)
print(type(list1))              # Data type is list

# -------

# The list() Constructor

# It is also possible to use list() constructor when creating a new list

thisNextlist = list(("apple", "banana", "cherry"))
print(thisNextlist)

# -----------

# Python Collections (Arrays)


'''
There are four collection data types in the python programming language:

        - List - Ordered and changeable. Allows duplicate members
        - Tuple - Ordered and Unchangeable. Allows duplicate members.
        - Set - unordered, unchangeable but we can add or remove items whenever we like. No duplicate members
        - Dictionary- Ordered in Python 3.7 before that unordered. No duplicate members

        
'''

# Accessing List items

# List items can be accessed using Index

print(thislist[1])

'''The first item has the index of 0
if it is -1 it refers to the last item and -2 means it refers to 2nd last item
and so on. Essentially it means in reverse.
'''


# Range indexing

# print(thisNextlist[2:5])        # this means items from index 2 to 5 but 5 is not included because range doesn't account to itself
# print(thislist[:1])             # this means upto index 1
# print(thislist[1:])             # This means from 1
# print(thislist[-2,-1])          # this means from the second last element to the last element


# Checking the list

if "apple" in thislist:
    print("Yes apple is in the list")


# Changing List value


thislist[1] = "Grapes"
print(thislist)

# This way you can change the elements in the list

thislist = ["apple", "banana", "cherry", "orange", "Kiwi", "Mango"]
thislist[1:3] = ["Grapes", "Woodapple"]         # this will change the elements within the given range.
print(thislist)

thislist = ["apple", "banana", "cherry"]
thislist[1:2] = ["Blackcurrant", "Watermelon"]
print(thislist)
