# %%
# D1: Independent objects. Fix the undefined operation so the intended result appears.
class Sensor:  # define a class named Sensor (a blueprint for sensor objects)
    def __init__(self, value):  # __init__ runs when an object is created
        self.value = value  # store the value inside the object
a = Sensor(20)  # first object with its own value
b = Sensor(30)  # second object with a different value
undefined_operation()  # BUG: restore the intended operation

# %%
# D2: Update state. Fix the undefined operation so the intended result appears.
class Counter:  # define a class that counts
    def __init__(self):  # set up a new counter
        self.count = 0  # every new counter starts at 0
    def increment(self):  # a method that changes the object's state
        self.count += 1  # add one to this object's count
c = Counter()  # create a counter object
c.increment()  # call the method once
undefined_operation()  # BUG: restore the intended operation

# %%
# D3: Represent an object. Fix the undefined operation so the intended result appears.
class Sensor:  # define a class named Sensor (a blueprint for sensor objects)
    def __init__(self, name):  # __init__ runs automatically when an object is created; self is that new object
        self.name = name  # store the name inside the object
    def __str__(self):  # __str__ decides how print() shows the object
        return self.name  # show the object as its name
undefined_operation()  # BUG: restore the intended operation

