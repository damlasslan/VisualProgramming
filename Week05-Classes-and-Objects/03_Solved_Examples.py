# %%
# Represent an object
# Define a class (a blueprint for objects).
class Sensor:
    # Define a reusable function; the indented lines form its body.
    def __init__(self, name):
        # Store or access state belonging to this object.
        self.name = name
    # Define a reusable function; the indented lines form its body.
    def __str__(self):
        # Send a result back to the caller.
        return self.name
# Display the result in the terminal.
print(Sensor("S1"))

# %%
# Store objects in a list
# Define a class (a blueprint for objects).
class Sensor:
    # Define a reusable function; the indented lines form its body.
    def __init__(self, value):
        # Store or access state belonging to this object.
        self.value = value
sensors = [Sensor(20), Sensor(30)]
# Display the result in the terminal.
print(sum(s.value for s in sensors)/len(sensors))

# %%
# Compose objects
# Define a class (a blueprint for objects).
class Sensor:
    # Define a reusable function; the indented lines form its body.
    def __init__(self, value):
        # Store or access state belonging to this object.
        self.value = value
# Define a class (a blueprint for objects).
class Monitor:
    # Define a reusable function; the indented lines form its body.
    def __init__(self, sensor):
        # Store or access state belonging to this object.
        self.sensor = sensor
# Display the result in the terminal.
print(Monitor(Sensor(25)).sensor.value)

