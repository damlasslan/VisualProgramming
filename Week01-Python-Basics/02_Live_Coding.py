# %%
# 01 First program
# Python executes these statements in order.
# A comment starts with # and is ignored by Python.
# print() displays a value. Quotes mark text.
print("Hello, Python!")
print("AI and Data Engineering")

# %%
# 02 Variables
# = assigns the value on the right to the name on the left.
student_name = "Alex"
student_age = 20
print(student_name, student_age)
# Assign a new value to the same name.
student_age = 21
print(student_age)

# %%
# 03 Data types
# str: text; int: whole number; float: decimal number; bool: True or False.
name = "Sensor A"
count = 3
temperature = 24.5
is_active = True
# type() reports the type of a value.
print(type(name), type(count), type(temperature), type(is_active))

# %%
# 04 Arithmetic
a = 12
b = 5
# + adds, - subtracts, * multiplies, / divides.
print(a + b, a - b, a * b, a / b)
# // gives floor division; % gives remainder; ** raises to a power.
print(a // b, a % b, a ** 2)
# Parentheses change the order of operations.
print((a + b) * 2)

# %%
# 05 User input
# input() pauses and returns the typed text as a string.
name = input("Name: ")
print("Hello,", name)

# %%
# 06 Convert input
# int() converts valid whole-number text to an integer.
# float() converts valid numeric text to a floating-point number.
quantity = int(input("Quantity: "))
price = float(input("Unit price: "))
print("Total:", quantity * price)

# %%
# 07 Display a rounded result
# round(value, digits) rounds a number for display.
a = 23.5
b = 24.8
c = 25.1
average = (a + b + c) / 3
print("Average:", round(average, 2))

# %%
# 08 Formatted text
# An f-string inserts the value of an expression inside braces.
value = 24.5
print(f"Temperature: {value} C")
