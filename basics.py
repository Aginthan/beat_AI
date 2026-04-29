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


        # //