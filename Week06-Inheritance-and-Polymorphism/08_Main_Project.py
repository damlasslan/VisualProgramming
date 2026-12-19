# %%
# Sensor monitoring project: Inheritance and Polymorphism
from abc import ABC, abstractmethod  # load the tools for abstract base classes
class Sensor(ABC):  # an abstract class: you cannot create objects from it directly
    @abstractmethod  # mark the next method as abstract: every subclass must write its own version
    def alert(self, value):  # every sensor type decides when to alert
        pass  # an empty body: pass does nothing
class Temperature(Sensor):  # a child class for temperature
    def alert(self, value):  # every sensor type decides when to alert
        return value > 30  # temperature alert above 30
class Humidity(Sensor):  # a child class for humidity
    def alert(self, value):  # every sensor type decides when to alert
        return value > 70  # humidity alert above 70
for sensor, value in [(Temperature(), 31), (Humidity(), 65)]:  # pairs of (sensor object, reading)
    print(type(sensor).__name__, sensor.alert(value))  # print the class name and that sensor's alert result

