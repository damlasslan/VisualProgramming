# %%
# Predict the output or visible behavior before running: Define and call a function
def greet():  # define a function named greet with no parameters
    print("Hello")  # the function body
greet()  # call the function

# %%
# Predict the output or visible behavior before running: Pass an argument
def greet(name):  # define greet with one parameter, name
    print("Hello", name)  # the function body uses the parameter
greet("Alex")  # call the function with an argument

# %%
# Predict the output or visible behavior before running: Return a value
def square(x):  # define a function that takes one number
    return x*x  # the value the function sends back
print(square(4))  # print the returned value

