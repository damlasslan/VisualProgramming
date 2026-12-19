# %%
# Abstract contract
from abc import ABC, abstractmethod  # load the tools for abstract base classes
class Sensor(ABC):  # an abstract class: you cannot create objects from it directly
    @abstractmethod  # mark the next method as abstract: every subclass must write its own version
    def read(self):  # a method that returns a reading
        pass  # an empty body: pass does nothing
class Demo(Sensor):  # a concrete child class
    def read(self):  # a method that returns a reading
        return 25  # a fixed example reading
print(Demo().read())  # Demo wrote read(), so it can be created and used

# %%
# Check an object type
class Sensor:  # the parent (base) class
    pass  # an empty body: pass does nothing
class Demo(Sensor):  # a concrete child class
    pass  # an empty body: pass does nothing
print(isinstance(Demo(), Sensor))  # isinstance checks whether the object belongs to a class or its parents

# %%
# Use a property
class Sensor:  # the parent (base) class
    def __init__(self, value):  # set up a new sensor with a value
        self._value = value  # store the new value
    @property  # lets the next method be read like an attribute, without ()
    def value(self):  # the property's name
        return self._value  # send back the stored value
print(Sensor(25).value)  # no () needed because value is a property

