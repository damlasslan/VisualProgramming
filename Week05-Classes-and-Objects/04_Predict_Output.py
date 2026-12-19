# %%
# Predict the output or visible behavior before running: Create a class
class Sensor:  # define a class named Sensor (a blueprint for sensor objects)
    pass  # an empty body: pass does nothing
s = Sensor()  # create one object from the class
print(type(s).__name__)  # print something about the object's class

# %%
# Predict the output or visible behavior before running: Initialize an object
class Sensor:  # define a class named Sensor (a blueprint for sensor objects)
    def __init__(self, name):  # __init__ runs automatically when an object is created; self is that new object
        self.name = name  # store the name inside the object
s = Sensor("S1")  # create an object; "S1" is passed to __init__
print(s.name)  # print an attribute

# %%
# Predict the output or visible behavior before running: Define a method
class Sensor:  # define a class named Sensor (a blueprint for sensor objects)
    def __init__(self, value):  # __init__ runs when an object is created
        self.value = value  # store the value inside the object
    def read(self):  # a method: a function that belongs to the class
        return self.value  # send back the stored value
print(Sensor(25).read())  # create an object and call its method

