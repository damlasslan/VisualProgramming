# %%
# Catch invalid conversion
# Attempt an operation that may fail.
try:
    value = float("abc")
# Handle the specified exception.
except ValueError:
    # Display the result in the terminal.
    print("Invalid reading")

# %%
# Validate a list
# Define a reusable function; the indented lines form its body.
def average(values):
    # Run the indented block only when the condition is true.
    if not values:
        # Send a result back to the caller.
        return None
    # Send a result back to the caller.
    return sum(values)/len(values)
# Display the result in the terminal.
print(average([20, 30]))

# %%
# Test a function
# Define a reusable function; the indented lines form its body.
def double(x):
    # Send a result back to the caller.
    return x*2
assert double(3) == 6
# Display the result in the terminal.
print("Test passed")

