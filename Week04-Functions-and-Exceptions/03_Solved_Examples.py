# %%
# Catch invalid conversion
try:  # try the indented code ...
    value = float("abc")  # "abc" is not a number, so this raises ValueError
except ValueError:  # ... and if a ValueError happens, run this block instead of crashing
    print("Invalid reading")  # runs only when the conversion failed

# %%
# Validate a list
def average(values):  # define a function that takes a list of numbers
    if not values:  # an empty list counts as False
        return None  # None means "no result"
    return sum(values)/len(values)  # sum divided by count
print(average([20, 30]))  # call the function with a two-item list

# %%
# Test a function
def double(x):  # define a function that doubles a number
    return x*2  # send back twice x
assert double(3) == 6  # a tiny test: stop with AssertionError if the result is not 6
print("Test passed")  # reached only if the assert above succeeded

