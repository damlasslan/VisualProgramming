# %%
# D1: Polymorphic calls. Fix the undefined operation so the intended result appears.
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
    undefined_operation()  # BUG: restore the intended operation

# %%
# D2: Encapsulate state by convention. Fix the undefined operation so the intended result appears.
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
undefined_operation()  # BUG: restore the intended operation

# %%
# D3: Abstract contract. Fix the undefined operation so the intended result appears.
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
undefined_operation()  # BUG: restore the intended operation

