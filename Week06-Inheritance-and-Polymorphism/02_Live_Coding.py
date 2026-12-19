# %%
# Inherit a method
class Sensor:  # the parent (base) class
    def read(self):  # a method that returns a reading
        return 25  # a fixed example reading
# The subclass inherits behavior from Sensor.
class TemperatureSensor(Sensor):  # a child class: it inherits everything from Sensor
    pass  # an empty body: pass does nothing
print(TemperatureSensor().read())  # read() is found in the parent class

# %%
# Override a method
class Sensor:  # the parent (base) class
    def unit(self):  # a method that returns the unit
        return "unknown"  # the parent's general answer
# The subclass inherits behavior from Sensor.
class TemperatureSensor(Sensor):  # a child class: it inherits everything from Sensor
    def unit(self):  # a method that returns the unit
        return "C"  # the child's own answer replaces the parent's (override)
print(TemperatureSensor().unit())  # the child's version runs

# %%
# Initialize the parent
class Sensor:  # the parent (base) class
    def __init__(self, name):  # set up a new object with a name
        self.name = name  # store the name
# The subclass inherits behavior from Sensor.
class TemperatureSensor(Sensor):  # a child class: it inherits everything from Sensor
    def __init__(self, name):  # set up a new object with a name
        # super() calls the parent initializer.
        super().__init__(name)  # run the parent's __init__ first so the name is stored
        self.unit = "C"  # then add data that only the child has
print(TemperatureSensor("S1").name)  # name was stored by the parent's __init__

# %%
# Polymorphic calls
class Temperature:  # one kind of sensor
    def unit(self):  # a method that returns the unit
        return "C"  # the child's own answer replaces the parent's (override)
class Humidity:  # another kind of sensor with the same method name
    def unit(self):  # a method that returns the unit
        return "%"  # humidity is measured in percent
for sensor in [Temperature(), Humidity()]:  # a list with two different kinds of objects
    print(sensor.unit())  # the same call works on both: polymorphism

# %%
# Encapsulate state by convention
class Sensor:  # the parent (base) class
    def __init__(self):  # set up a new sensor
        # A leading underscore signals internal state by convention.
        self._value = 0  # the underscore means: use the methods, do not touch this directly
    def set_value(self, value):  # a method to change the hidden value
        self._value = value  # store the new value
    def read(self):  # a method that returns a reading
        return self._value  # send back the stored value
s = Sensor()  # create a sensor
s.set_value(25)  # change the value through the method
print(s.read())  # read the value through the method


# %%
# ABC defines an abstract base class. An abstract method must be implemented
# by a concrete subclass before it can be instantiated.
from abc import ABC, abstractmethod  # load the tools for abstract base classes
class Sensor(ABC):  # an abstract class: you cannot create objects from it directly
    # This decorator marks a method that subclasses must implement.
    @abstractmethod  # mark the next method as abstract: every subclass must write its own version
    def read(self):  # a method that returns a reading
        pass  # an empty body: pass does nothing
# The subclass inherits behavior from Sensor.
class TemperatureSensor(Sensor):  # a child class: it inherits everything from Sensor
    def read(self):  # a method that returns a reading
        return 25  # a fixed example reading
print(TemperatureSensor().read())  # read() is found in the parent class
