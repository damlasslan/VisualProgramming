# %%
# Define and call a function
def greet():  # define a function named greet with no parameters
    print("Hello")  # the function body: print a greeting
greet()  # call the function: its body runs now

# %%
# Pass an argument
# name is a parameter; the argument is supplied when calling greet.
def greet(name):  # define greet with one parameter, name
    print("Hello", name)  # use the parameter inside the body
greet("Alex")  # call greet; the argument "Alex" goes into name

# %%
# Return a value
def square(x):  # define a function that takes one number
    return x*x  # send x times x back to the caller
print(square(4))  # call square(4) and print what it returns

# %%
# Use a default parameter
# A default parameter is used if the caller omits that argument.
def alert(value, limit=30):  # limit is 30 unless the caller gives another value
    return value > limit  # send back True or False
print(alert(31))  # call with one argument, so limit stays 30

# %%
# Use a standard module
import math  # load Python's built-in math module
print(math.sqrt(81))  # math.sqrt returns the square root


# %%
# try runs code that may fail. except handles the specified error.
try:  # try the indented code ...
    value = float("invalid")  # this conversion fails and raises ValueError
    print(value)  # skipped because the line above failed
except ValueError:  # ... and if a ValueError happens, run this block instead of crashing
    print("Please enter a number")  # a friendly message for the user
# %%
# assert checks a condition; it raises AssertionError if false.
def double(value):  # define a function that doubles a number
    return value * 2  # send back twice the value
assert double(3) == 6  # a tiny test: stop with AssertionError if the result is not 6
