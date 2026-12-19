# %%
# Create a class
# A class groups data and behavior.
class Sensor:  # define a class named Sensor (a blueprint for sensor objects)
    # pass is a placeholder that does nothing.
    pass  # an empty body: pass does nothing
s = Sensor()  # create one object from the class
# __name__ is the class name; type(s) returns its class.
print(type(s).__name__)  # print the name of the object's class

# %%
# Initialize an object
# A class groups data and behavior.
class Sensor:  # define a class named Sensor (a blueprint for sensor objects)
    # __init__ initializes a new object; self refers to that object.
    def __init__(self, name):  # __init__ runs automatically when an object is created; self is that new object
        self.name = name  # store the name inside the object
s = Sensor("S1")  # create an object; "S1" is passed to __init__
print(s.name)  # read the attribute stored in the object

# %%
# Define a method
# A class groups data and behavior.
class Sensor:  # define a class named Sensor (a blueprint for sensor objects)
    def __init__(self, value):  # __init__ runs when an object is created
        self.value = value  # store the value inside the object
    def read(self):  # a method: a function that belongs to the class
        return self.value  # send back the stored value
print(Sensor(25).read())  # create an object and call its method in one line

# %%
# Independent objects
# A class groups data and behavior.
class Sensor:  # define a class named Sensor (a blueprint for sensor objects)
    def __init__(self, value):  # __init__ runs when an object is created
        self.value = value  # store the value inside the object
a = Sensor(20)  # first object with its own value
b = Sensor(30)  # second object with a different value
print(a.value, b.value)  # each object keeps its own data

# %%
# Update state
class Counter:  # define a class that counts
    def __init__(self):  # set up a new counter
        self.count = 0  # every new counter starts at 0
    def increment(self):  # a method that changes the object's state
        self.count += 1  # add one to this object's count
c = Counter()  # create a counter object
c.increment()  # call the method once
print(c.count)  # print the stored count

