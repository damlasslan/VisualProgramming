# %%
# Abstract contract
# Import a specific library component.
from abc import ABC, abstractmethod
# Define a class (a blueprint for objects).
class Sensor(ABC):
    @abstractmethod
    # Define a reusable function; the indented lines form its body.
    def read(self):
        pass
# Define a class (a blueprint for objects).
class Demo(Sensor):
    # Define a reusable function; the indented lines form its body.
    def read(self):
        # Send a result back to the caller.
        return 25
# Display the result in the terminal.
print(Demo().read())

# %%
# Check an object type
# Define a class (a blueprint for objects).
class Sensor:
    pass
# Define a class (a blueprint for objects).
class Demo(Sensor):
    pass
# Display the result in the terminal.
print(isinstance(Demo(), Sensor))

# %%
# Use a property
# Define a class (a blueprint for objects).
class Sensor:
    # Define a reusable function; the indented lines form its body.
    def __init__(self, value):
        # Store or access state belonging to this object.
        self._value = value
    @property
    # Define a reusable function; the indented lines form its body.
    def value(self):
        # Send a result back to the caller.
        return self._value
# Display the result in the terminal.
print(Sensor(25).value)

