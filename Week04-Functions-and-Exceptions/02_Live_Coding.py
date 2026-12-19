# %%
# Define and call a function
# Define a reusable function; the indented lines form its body.
def greet():
    # Display the result in the terminal.
    print("Hello")
greet()

# %%
# Pass an argument
# Define a reusable function; the indented lines form its body.
# name is a parameter; the argument is supplied when calling greet.
def greet(name):
    # Display the result in the terminal.
    print("Hello", name)
greet("Alex")

# %%
# Return a value
# Define a reusable function; the indented lines form its body.
def square(x):
    # Send a result back to the caller.
    return x*x
# Display the result in the terminal.
print(square(4))

# %%
# Use a default parameter
# Define a reusable function; the indented lines form its body.
# A default parameter is used if the caller omits that argument.
def alert(value, limit=30):
    # Send a result back to the caller.
    return value > limit
# Display the result in the terminal.
print(alert(31))

# %%
# Use a standard module
# Load a library to use its functions.
import math
# Display the result in the terminal.
print(math.sqrt(81))


# %%
# try runs code that may fail. except handles the specified error.
try:
    value = float("invalid")
    print(value)
except ValueError:
    print("Please enter a number")
# %%
# assert checks a condition; it raises AssertionError if false.
def double(value):
    return value * 2
assert double(3) == 6
