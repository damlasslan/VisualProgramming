# %%
# Represent an object
class Sensor:  # define a class named Sensor (a blueprint for sensor objects)
    def __init__(self, name):  # __init__ runs automatically when an object is created; self is that new object
        self.name = name  # store the name inside the object
    def __str__(self):  # __str__ decides how print() shows the object
        return self.name  # show the object as its name
print(Sensor("S1"))  # print calls __str__ automatically

# %%
# Store objects in a list
class Sensor:  # define a class named Sensor (a blueprint for sensor objects)
    def __init__(self, value):  # __init__ runs when an object is created
        self.value = value  # store the value inside the object
sensors = [Sensor(20), Sensor(30)]  # a list that holds two objects
print(sum(s.value for s in sensors)/len(sensors))  # average of the value attribute of every object

# %%
# Compose objects
class Sensor:  # define a class named Sensor (a blueprint for sensor objects)
    def __init__(self, value):  # __init__ runs when an object is created
        self.value = value  # store the value inside the object
class Monitor:  # a second class that will hold a Sensor
    def __init__(self, sensor):  # a Monitor gets a Sensor object when it is created
        self.sensor = sensor  # store the Sensor object inside the Monitor
print(Monitor(Sensor(25)).sensor.value)  # go from the monitor to its sensor to the sensor's value

