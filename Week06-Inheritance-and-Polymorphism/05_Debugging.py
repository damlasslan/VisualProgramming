# %%
# D1: Polymorphic calls. Fix the undefined operation so the intended result appears.
class Temperature:  # one kind of sensor
    def unit(self):  # a method that returns the unit
        return "C"  # the child's own answer replaces the parent's (override)
class Humidity:  # another kind of sensor with the same method name
    def unit(self):  # a method that returns the unit
        return "%"  # humidity is measured in percent
for sensor in [Temperature(), Humidity()]:  # a list with two different kinds of objects
    undefined_operation()  # BUG: restore the intended operation

# %%
# D2: Encapsulate state by convention. Fix the undefined operation so the intended result appears.
class Sensor:  # the parent (base) class
    def __init__(self):  # set up a new sensor
        self._value = 0  # the underscore means: use the methods, do not touch this directly
    def set_value(self, value):  # a method to change the hidden value
        self._value = value  # store the new value
    def read(self):  # a method that returns a reading
        return self._value  # send back the stored value
s = Sensor()  # create a sensor
s.set_value(25)  # change the value through the method
undefined_operation()  # BUG: restore the intended operation

# %%
# D3: Abstract contract. Fix the undefined operation so the intended result appears.
from abc import ABC, abstractmethod  # load the tools for abstract base classes
class Sensor(ABC):  # an abstract class: you cannot create objects from it directly
    @abstractmethod  # mark the next method as abstract: every subclass must write its own version
    def read(self):  # a method that returns a reading
        pass  # an empty body: pass does nothing
class Demo(Sensor):  # a concrete child class
    def read(self):  # a method that returns a reading
        return 25  # a fixed example reading
undefined_operation()  # BUG: restore the intended operation

