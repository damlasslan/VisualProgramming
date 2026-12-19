# %%
# C1: Polymorphic calls. Complete the missing operation.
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
    raise RuntimeError("TODO: replace this line with the correct operation")

# %%
# C2: Encapsulate state by convention. Complete the missing operation.
# Define a class (a blueprint for objects).
class Sensor:
    # Define a reusable function; the indented lines form its body.
    def __init__(self):
        # Store or access state belonging to this object.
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
raise RuntimeError("TODO: replace this line with the correct operation")

# %%
# C3: Abstract contract. Complete the missing operation.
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
raise RuntimeError("TODO: replace this line with the correct operation")

