# %%
# Create a class
# Define a class (a blueprint for objects).
# A class groups data and behavior.
class Sensor:
    # pass is a placeholder that does nothing.
    pass
s = Sensor()
# Display the result in the terminal.
# __name__ is the class name; type(s) returns its class.
print(type(s).__name__)

# %%
# Initialize an object
# Define a class (a blueprint for objects).
# A class groups data and behavior.
class Sensor:
    # Define a reusable function; the indented lines form its body.
    # __init__ initializes a new object; self refers to that object.
    def __init__(self, name):
        # Store or access state belonging to this object.
        self.name = name
s = Sensor("S1")
# Display the result in the terminal.
print(s.name)

# %%
# Define a method
# Define a class (a blueprint for objects).
# A class groups data and behavior.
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

# %%
# Independent objects
# Define a class (a blueprint for objects).
# A class groups data and behavior.
class Sensor:
    # Define a reusable function; the indented lines form its body.
    def __init__(self, value):
        # Store or access state belonging to this object.
        self.value = value
a = Sensor(20)
b = Sensor(30)
# Display the result in the terminal.
print(a.value, b.value)

# %%
# Update state
# Define a class (a blueprint for objects).
class Counter:
    # Define a reusable function; the indented lines form its body.
    def __init__(self):
        # Store or access state belonging to this object.
        self.count = 0
    # Define a reusable function; the indented lines form its body.
    def increment(self):
        # Store or access state belonging to this object.
        self.count += 1
c = Counter()
c.increment()
# Display the result in the terminal.
print(c.count)

