# %%
# 01 First program
# Python executes these statements in order.
# A comment starts with # and is ignored by Python.
# print() displays a value. Quotes mark text.
print("Hello, Python!")  # show the text Hello, Python! in the terminal
print("AI and Data Engineering")  # show a second line of text

# %%
# 02 Variables
# = assigns the value on the right to the name on the left.
student_name = "Alex"  # store the text Alex in the variable student_name
student_age = 20  # store the whole number 20 in student_age
print(student_name, student_age)  # print both values separated by a space
# Assign a new value to the same name.
student_age = 21  # replace the old value 20 with 21
print(student_age)  # print the new value

# %%
# 03 Data types
# str: text; int: whole number; float: decimal number; bool: True or False.
name = "Sensor A"  # str: text inside quotes
count = 3  # int: a whole number
temperature = 24.5  # float: a number with a decimal point
is_active = True  # bool: True or False
# type() reports the type of a value.
print(type(name), type(count), type(temperature), type(is_active))  # print the type of each variable

# %%
# 04 Arithmetic
a = 12  # first number
b = 5  # second number
# + adds, - subtracts, * multiplies, / divides.
print(a + b, a - b, a * b, a / b)  # add, subtract, multiply, divide (/ always gives a float)
# // gives floor division; % gives remainder; ** raises to a power.
print(a // b, a % b, a ** 2)  # whole-number division, remainder, a to the power 2
# Parentheses change the order of operations.
print((a + b) * 2)  # the addition in parentheses runs first

# %%
# 05 User input
# input() pauses and returns the typed text as a string.
name = input("Name: ")  # wait for the user to type; the result is always text (str)
print("Hello,", name)  # greet the user with the typed name

# %%
# 06 Convert input
# int() converts valid whole-number text to an integer.
# float() converts valid numeric text to a floating-point number.
quantity = int(input("Quantity: "))  # read text and convert it to a whole number
price = float(input("Unit price: "))  # read text and convert it to a decimal number
print("Total:", quantity * price)  # multiply the two numbers and print the total

# %%
# 07 Display a rounded result
# round(value, digits) rounds a number for display.
a = 23.5  # first reading
b = 24.8  # second reading
c = 25.1  # third reading
average = (a + b + c) / 3  # add the readings, then divide by how many there are
print("Average:", round(average, 2))  # print the average rounded to 2 decimal places

# %%
# 08 Formatted text
# An f-string inserts the value of an expression inside braces.
value = 24.5  # a temperature reading
print(f"Temperature: {value} C")  # the f before the quotes puts the value of {value} into the text
