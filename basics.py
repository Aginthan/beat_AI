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

# %%

# x = ["apple", "banana"]
# y = ["apple", "banana"]
# z = x

# print(x is z)
# print(x is y)
# print(x == y)

# %%

# //  Membership operators

# in      # Returns true if a sequence with the specified value present in the object
# not in  # Returns true if not present

# fruits = ["apple", "banana", "cherry"]
# print("pineapple" not in fruits)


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

# print(5 + 4 - 7 + 3)

# // Python LISTS

# Lists are used to store multiple items in a single variable
# Lists are one of four data types used to store collections of data, others are Tuple, set and dictionary

# thislist = ["apple", "banana", "cherry"]
# print(thislist)

# # .. Features of lists

# # Ordered - It means the items has a defined order and that will not change.
#         # if we add any new item it will be placed at the end of the list

# # Changeable - Means we can add, remove and change items in the list after it has been created

# # Allow duplicates - Since the lists are indexed, the items can have same value.
# # --------

# # To determine the length of the list

# print(len(thislist))  # We use len function to determine the length

# # ---------

# # List - List Data types

# # List items can be any data types. Strings, integers and boolean data types
# # Also one list can contain multiple or different data types

# list1 = ["abc", 34, True, 40, "male"]
# print(list1)
# print(type(list1))              # Data type is list

# # -------

# # The list() Constructor

# # It is also possible to use list() constructor when creating a new list

# thisNextlist = list(("apple", "banana", "cherry"))
# print(thisNextlist)

# # -----------

# # Python Collections (Arrays)


"""
There are four collection data types in the python programming language:

        - List - Ordered and changeable. Allows duplicate members
        - Tuple - Ordered and Unchangeable. Allows duplicate members.
        - Set - unordered, unchangeable but we can add or remove items whenever we like. No duplicate members
        - Dictionary- Ordered in Python 3.7 before that unordered. No duplicate members


"""

# # Accessing List items

# # List items can be accessed using Index

# print(thislist[1])

"""The first item has the index of 0
if it is -1 it refers to the last item and -2 means it refers to 2nd last item
and so on. Essentially it means in reverse.
"""


# # Range indexing

# # print(thisNextlist[2:5])        # this means items from index 2 to 5 but 5 is not included because range doesn't account to itself
# # print(thislist[:1])             # this means upto index 1
# # print(thislist[1:])             # This means from 1
# # print(thislist[-2,-1])          # this means from the second last element to the last element


# # Checking the list

# if "apple" in thislist:
#     print("Yes apple is in the list")


# # Changing List value


# thislist[1] = "Grapes"
# print(thislist)

# # This way you can change the elements in the list

# thislist = ["apple", "banana", "cherry", "orange", "Kiwi", "Mango"]
# thislist[1:3] = ["Grapes", "Woodapple"]         # this will change the elements within the given range.
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# thislist[1:2] = ["Blackcurrant", "Watermelon"]
# print(thislist)

# Insert Items

"""Without replacing any of the existing values, we can use insert() method to insert new list item.
always this adds list items at specified index.
"""

#  thislist.insert(2, "Woodapple")
#  print(thislist)


"""
 Add List Items

 Append Items

 To add we use append()

 Append always add at the end of the list

 """
# thislist = ["apple", "banana", "cherry"]
# thislist.append("orange")
# print(thislist)

"""
Extend List-

        To append elements from another list to the current list, we use extend()

"""
# tropical = ["mango", "pineapple", "papaya"]
# thislist.extend(tropical)
# print(thislist)

"""
 Add Any iterable-
        extend() method not only appends list, we can also add iterable objects like tuples,
        dictionaries, sets and etc.
"""

# thislist = ["apple", "banana", "cherry"]
# thistuple = ("kiwi", "orange")
# thislist.extend(thistuple)
# print(thislist)

"""
Remove List Items-
        remove() method removes the specified item.
        If there is more than one item with the specified value. It removes the first
        occuring one.

"""

# thislist = ["apple", "banana", "cherry"]
# thislist.remove("apple")
# print(thislist)

"""
        We can also remove using specified index
        using pop(). If we don't specify index pop() will remove the
        last item
"""

# thislist.insert(0, "apple")
# thislist.pop(1)
# print(thislist)

"""
        The 'del' keyword also removes elements based on index.
"""

# del thislist[0]
# print(thislist)

"""
        We can also remove an entire list using 'del'
"""

# del thislist
# print(thislist)

"""
        Clear the list-
                We use clear() to empty the list. The list still remains but there is no content

"""


# thislist = ["apple", "banana", "cherry"]
# thislist.clear()
# print(thislist)

"""
                PYTHON LOOP LISTS

                        We can loop through list using for loop:

                        For Loops
"""


thislist = ["apple", "banana", "cherry"]

# for x in thislist:
#     print(x)


# for i in range(len(thislist)):
#     print(thislist[i])

"""
        While Loops

"""

# i = 0
# while i < len(thislist):
#     print(thislist[i])
#     i += 1

"""This loop runs until certain condition is met"""


"""
        List Comprehension-
                Offers a shorter syntax when you want to create a new list based on the
                of an existing list.

"""
# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
# newlist = []

"""
        Without list comprehensions we have to use for loops
"""

# for x in fruits:
#     if "a" in x:
#         newlist.append(x)

# print(newlist)

"""
        With list comprehension

"""

# newlist = [x for x in fruits if "a" in x]
# print(newlist)


"""
        The syntax meaning-
                newlist = [expression for item in iterable if condition == True]


 More examples
"""

# newlist = [x for x in fruits if x != "apple"]

# print(newlist)

"""
This one leaves apple because of x != "apple"
"""


# newlist = [x for x in fruits]
# print(newlist)

"""
The iterable can be any iterable object, like a list, tuple, set etc.

 We can use the range() function to create iterables
"""

# newlist = [x for x in range(10)]
# print(newlist)

# newlist = [x for x in range(10) if x < 5]
# print(newlist)


"""
We can use expressions to manipulate before it ends up to a new list
This snippet below demonstrates how to capitalize before changing to a newlist
"""

# newlist = [x.upper() for x in fruits]
# print(newlist)


"""
Return orange instead of banana

The below expression say if x is not banana return but if it is banana return orange.
"""


# newlist = [x if x != "banana" else "orange" for x in fruits]
# print(newlist)


"""
                PYTHON - SORT LISTS

                        Sort List Alphanumerically

                        List objects have a sort() method that will sort the list
                        alphanumerically, ascending, by default


"""

# thislist = ["interstellar", "project hailmary", "solaris", "space odyessy"]
# thislist.sort()
# print(thislist)

"""
Sorting in descending order

"""

# thislist.sort(reverse=True)
# print(thislist)


"""
We can also sort numbers


"""

# thislist = [88, 99, 20, 10, 23]
# thislist.sort()
# print(thislist)

"""
sorting in descending order
"""

# thislist.sort(reverse=True)
# print(thislist)


"""
Customizing Sort Function -
                You can also customize your own function by using the keyword argument
                "key = function"

                This function will return a number that will be used to sort the list
                (the lowest number first)


"""


# def myfunc(n):
#     return abs(n - 50)


# thislist = [100, 50, 65, 82, 23]
# thislist.sort(key=myfunc)
# print(thislist)


# n = 2.1
# print(abs(n - 1))  # Returns Absolute value for example if abs(-1) = 1

"""
By default the sort() method is case sensitive, resulting in all capital letters being
sorted before lower case.
We can use built in functions as key functions when sorting the list


"""
# thislist = ["Kohli", "Williamson", "sangakara", "gill"]
# thislist.sort(key=str.lower)
# print(thislist)


# thislist = [100, 50, 65, 82, 23]
# thislist.reverse()
# print(thislist)


"""
Python - Copy Lists

lists cannot be copied simply list2 = list1, because list2 will only be a reference to list1
any changes made in list1 automatically also be made to list2

We can use built in copy() to copy a list
"""

# thislist = ["apple", "banana", "cherry"]
# mylist = thislist.copy()
# print(mylist)

"""

We can also copy list using list()


"""
# nextlist = list(mylist)
# print(nextlist)


"""

We can also copy a list using : (slice) operator


"""
# thirdlist = mylist[:]
# print(thirdlist)


"""

Python - Join Lists

There are several ways to join the lists.
The easiest way is using + operator

"""

# thislist = ["Hello", "Hi", "Hru"]
# nextlist = ["Sony", "LG", "Samsung"]

# combinelist = thislist + nextlist
# print(combinelist)


"""

Also we can use append()
but we have to use for loop to each one by one.

"""
# for x in nextlist:
#     thislist.append(x)

# print(thislist)

"""
We can also use extend() to join lists
"""
# thislist.extend(nextlist)
# print(thislist)


"""
Python List Methods


append()	:Adds an element at the end of the list
clear()	    :Removes all the elements from the list
copy()	    :Returns a copy of the list
count()	    :Returns the number of elements with the specified value
extend()	:Add the elements of a list (or any iterable), to the end of the current list
index()	    :Returns the index of the first element with the specified value
insert()	:Adds an element at the specified position
pop()	    :Removes the element at the specified position
remove()	:Removes the item with the specified value
reverse()	:Reverses the order of the list
sort()	    :Sorts the list

"""

"""

        Python Tuples

        Tuples are used to store multiple items in a single variable.
        A tuple is a collection which is ordered and unchangeable.

"""

# thistuple = ("apple", "banana", "cherry")
# print(thistuple)


"""
        Tuple Items are ordered, unchangeable, and allow duplicate values.

            - Ordered: Items have defined order and cannot be changed.
            - Unchangeable: Cannot add or remove items after it has been created.
            - Allow Duplicates: Since they are indexed, they can have same value.
"""

# print(len(thistuple))
"""
 When you want to create a tuple with one item
 make sure you add a comma at the end of the item
"""

# unituple = ("Oranges",)
# print(unituple)
# print(type(unituple))

"""
 Tuple can contain any data types
    - Integers
    - Strings
    - Boolean


 Also it can contain multiple data types at the same time.
"""


"""
        Tuple constructor - tuple()
        It is also possible to use tuple() constructor to make a tuple.


"""


# nexttuple = tuple(("starwars", "startrek", "moonfall"))
# print(nexttuple)


"""
        Python collections (Arrays)
            - There are four collection types of data types in python programming
                - Lists
                - Tuple
                - Set
                - Dictionary

        Tuples can also be accessed as the same way as list using indexes


"""

# if "starwars" in nexttuple:
#     print(f"Yes {nexttuple[0]} is in the tuple")
# else:
#     print("NOOOOOOOOOOOOO")


"""
    Python Update Tuples -
        Tuples are unchangeable or immutable but there are workarounds.
        For example we can convert a tuple into a list then change the element and change it
        back to a tuple.
"""

# x = ("apple", "banana", "cherry")
# y = list(x)
# y[1] = "Mango"
# x = tuple(y)
# print(x)


"""
Add items to a tuple

You can add items to a tuple by converting it to a list,
adding the item, and then converting it back to a tuple.

"""

# y = list(x)
# y.append("woodapple")
# x = tuple(y)
# print(x)


"""
    We can also add tuples
"""

# y = ("dragon fruit",)
# # x = x + y
# x += y
# print(x)

"""


        Unpack Tuples
"""
# fruits = ("apple", "banana", "cherry")  # Packing
# (green, yellow, red) = fruits
# print(green)
# print(yellow)
# print(red)

"""
        If the number of variables is less than the number of values, you can add an * to the
        variable name and the values will be assigned to the variable as a list.


"""

fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")
(green, yellow, *red) = fruits
print(yellow)
print(green)
print(red)
