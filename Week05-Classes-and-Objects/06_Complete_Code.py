# %%
# C1: Independent objects. Complete the missing operation.
class Sensor:  # define a class named Sensor (a blueprint for sensor objects)
    def __init__(self, value):  # __init__ runs when an object is created
        self.value = value  # store the value inside the object
a = Sensor(20)  # first object with its own value
b = Sensor(30)  # second object with a different value
raise RuntimeError("TODO: replace this line with the correct operation")  # placeholder: replace this line with your code

# %%
# C2: Update state. Complete the missing operation.
class Counter:  # define a class that counts
    def __init__(self):  # set up a new counter
        self.count = 0  # every new counter starts at 0
    def increment(self):  # a method that changes the object's state
        self.count += 1  # add one to this object's count
c = Counter()  # create a counter object
c.increment()  # call the method once
raise RuntimeError("TODO: replace this line with the correct operation")  # placeholder: replace this line with your code

# %%
# C3: Represent an object. Complete the missing operation.
class Sensor:  # define a class named Sensor (a blueprint for sensor objects)
    def __init__(self, name):  # __init__ runs automatically when an object is created; self is that new object
        self.name = name  # store the name inside the object
    def __str__(self):  # __str__ decides how print() shows the object
        return self.name  # show the object as its name
raise RuntimeError("TODO: replace this line with the correct operation")  # placeholder: replace this line with your code

