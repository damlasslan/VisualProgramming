# %%
# Predict the output or visible behavior before running: Inherit a method
# Define a class (a blueprint for objects).
class Sensor:
    # Define a reusable function; the indented lines form its body.
    def read(self):
        # Send a result back to the caller.
        return 25
# Define a class (a blueprint for objects).
class TemperatureSensor(Sensor):
    pass
# Display the result in the terminal.
print(TemperatureSensor().read())

# %%
# Predict the output or visible behavior before running: Override a method
# Define a class (a blueprint for objects).
class Sensor:
    # Define a reusable function; the indented lines form its body.
    def unit(self):
        # Send a result back to the caller.
        return "unknown"
# Define a class (a blueprint for objects).
class TemperatureSensor(Sensor):
    # Define a reusable function; the indented lines form its body.
    def unit(self):
        # Send a result back to the caller.
        return "C"
# Display the result in the terminal.
print(TemperatureSensor().unit())

# %%
# Predict the output or visible behavior before running: Initialize the parent
# Define a class (a blueprint for objects).
class Sensor:
    # Define a reusable function; the indented lines form its body.
    def __init__(self, name):
        # Store or access state belonging to this object.
        self.name = name
# Define a class (a blueprint for objects).
class TemperatureSensor(Sensor):
    # Define a reusable function; the indented lines form its body.
    def __init__(self, name):
        super().__init__(name)
        # Store or access state belonging to this object.
        self.unit = "C"
# Display the result in the terminal.
print(TemperatureSensor("S1").name)

