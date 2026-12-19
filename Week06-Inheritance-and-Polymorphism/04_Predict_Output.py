# %%
# Predict the output or visible behavior before running: Inherit a method
class Sensor:  # the parent (base) class
    def read(self):  # a method that returns a reading
        return 25  # a fixed example reading
class TemperatureSensor(Sensor):  # a child class: it inherits everything from Sensor
    pass  # an empty body: pass does nothing
print(TemperatureSensor().read())  # call the method on a child object

# %%
# Predict the output or visible behavior before running: Override a method
class Sensor:  # the parent (base) class
    def unit(self):  # a method that returns the unit
        return "unknown"  # the parent's general answer
class TemperatureSensor(Sensor):  # a child class: it inherits everything from Sensor
    def unit(self):  # a method that returns the unit
        return "C"  # the child's own version
print(TemperatureSensor().unit())  # call the method on a child object

# %%
# Predict the output or visible behavior before running: Initialize the parent
class Sensor:  # the parent (base) class
    def __init__(self, name):  # set up a new object with a name
        self.name = name  # store the name
class TemperatureSensor(Sensor):  # a child class: it inherits everything from Sensor
    def __init__(self, name):  # set up a new object with a name
        super().__init__(name)  # call the parent's __init__
        self.unit = "C"  # then add data that only the child has
print(TemperatureSensor("S1").name)  # print an attribute

