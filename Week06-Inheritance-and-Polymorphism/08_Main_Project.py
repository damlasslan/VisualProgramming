# %%
# Sensor monitoring project: Inheritance and Polymorphism
# Import a specific library component.
from abc import ABC, abstractmethod
# Define a class (a blueprint for objects).
class Sensor(ABC):
    @abstractmethod
    # Define a reusable function; the indented lines form its body.
    def alert(self, value):
        pass
# Define a class (a blueprint for objects).
class Temperature(Sensor):
    # Define a reusable function; the indented lines form its body.
    def alert(self, value):
        # Send a result back to the caller.
        return value > 30
# Define a class (a blueprint for objects).
class Humidity(Sensor):
    # Define a reusable function; the indented lines form its body.
    def alert(self, value):
        # Send a result back to the caller.
        return value > 70
# Repeat the indented block for each item.
for sensor, value in [(Temperature(), 31), (Humidity(), 65)]:
    # Display the result in the terminal.
    print(type(sensor).__name__, sensor.alert(value))

