# %%
# Predict the output or visible behavior before running: Create a class
# Define a class (a blueprint for objects).
class Sensor:
    pass
s = Sensor()
# Display the result in the terminal.
print(type(s).__name__)

# %%
# Predict the output or visible behavior before running: Initialize an object
# Define a class (a blueprint for objects).
class Sensor:
    # Define a reusable function; the indented lines form its body.
    def __init__(self, name):
        # Store or access state belonging to this object.
        self.name = name
s = Sensor("S1")
# Display the result in the terminal.
print(s.name)

# %%
# Predict the output or visible behavior before running: Define a method
# Define a class (a blueprint for objects).
class Sensor:
    # Define a reusable function; the indented lines form its body.
    def __init__(self, value):
        # Store or access state belonging to this object.
        self.value = value
    # Define a reusable function; the indented lines form its body.
    def read(self):
        # Send a result back to the caller.
        return self.value
# Display the result in the terminal.
print(Sensor(25).read())

