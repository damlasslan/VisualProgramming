# %%
# Sensor monitoring project: Classes and Objects
class Sensor:  # define a class named Sensor (a blueprint for sensor objects)
    def __init__(self, name):  # __init__ runs automatically when an object is created; self is that new object
        self.name = name  # store the name inside the object
        self.readings = []  # each sensor has its own empty list of readings
    def add(self, value):  # a method that stores a new reading
        self.readings.append(value)  # add the reading to this sensor's list
    def average(self):  # a method that computes the mean reading
        return sum(self.readings)/len(self.readings) if self.readings else None  # the mean, or None when there are no readings
s = Sensor("S1")  # create an object; "S1" is passed to __init__
for value in [22, 25, 31]:  # go through three example readings
    s.add(value)  # store each reading in the sensor
print(s.name, s.average())  # print the sensor name and its mean

