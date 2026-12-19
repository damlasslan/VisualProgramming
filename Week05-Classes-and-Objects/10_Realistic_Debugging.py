# %%
# Diagnose the problem. Explain the cause and fix it.
# Run only this cell; GUI examples require a desktop.
class Sensor:  # define a class named Sensor (a blueprint for sensor objects)
    def __init__(self, value):  # __init__ runs when an object is created
        value = value  # store the value
s = Sensor(25)  # create a sensor with the value 25
print(s.value)  # print the stored value
