# %%
# Inherit a method
# Define a class (a blueprint for objects).
class Sensor:
    # Define a reusable function; the indented lines form its body.
    def read(self):
        # Send a result back to the caller.
        return 25
# Define a class (a blueprint for objects).
# The subclass inherits behavior from Sensor.
class TemperatureSensor(Sensor):
    pass
# Display the result in the terminal.
print(TemperatureSensor().read())

# %%
# Override a method
# Define a class (a blueprint for objects).
class Sensor:
    # Define a reusable function; the indented lines form its body.
    def unit(self):
        # Send a result back to the caller.
        return "unknown"
# Define a class (a blueprint for objects).
# The subclass inherits behavior from Sensor.
class TemperatureSensor(Sensor):
    # Define a reusable function; the indented lines form its body.
    def unit(self):
        # Send a result back to the caller.
        return "C"
# Display the result in the terminal.
print(TemperatureSensor().unit())

# %%
# Initialize the parent
# Define a class (a blueprint for objects).
class Sensor:
    # Define a reusable function; the indented lines form its body.
    def __init__(self, name):
        # Store or access state belonging to this object.
        self.name = name
# Define a class (a blueprint for objects).
# The subclass inherits behavior from Sensor.
class TemperatureSensor(Sensor):
    # Define a reusable function; the indented lines form its body.
    def __init__(self, name):
        # super() calls the parent initializer.
        super().__init__(name)
        # Store or access state belonging to this object.
        self.unit = "C"
# Display the result in the terminal.
print(TemperatureSensor("S1").name)

# %%
# Polymorphic calls
# Define a class (a blueprint for objects).
class Temperature:
    # Define a reusable function; the indented lines form its body.
    def unit(self):
        # Send a result back to the caller.
        return "C"
# Define a class (a blueprint for objects).
class Humidity:
    # Define a reusable function; the indented lines form its body.
    def unit(self):
        # Send a result back to the caller.
        return "%"
# Repeat the indented block for each item.
for sensor in [Temperature(), Humidity()]:
    # Display the result in the terminal.
    print(sensor.unit())

# %%
# Encapsulate state by convention
# Define a class (a blueprint for objects).
class Sensor:
    # Define a reusable function; the indented lines form its body.
    def __init__(self):
        # Store or access state belonging to this object.
        # A leading underscore signals internal state by convention.
        self._value = 0
    # Define a reusable function; the indented lines form its body.
    def set_value(self, value):
        # Store or access state belonging to this object.
        self._value = value
    # Define a reusable function; the indented lines form its body.
    def read(self):
        # Send a result back to the caller.
        return self._value
s = Sensor()
s.set_value(25)
# Display the result in the terminal.
print(s.read())


# %%
# ABC defines an abstract base class. An abstract method must be implemented
# by a concrete subclass before it can be instantiated.
from abc import ABC, abstractmethod
class Sensor(ABC):
    # This decorator marks a method that subclasses must implement.
    @abstractmethod
    def read(self):
        pass
# The subclass inherits behavior from Sensor.
class TemperatureSensor(Sensor):
    def read(self):
        return 25
print(TemperatureSensor().read())
