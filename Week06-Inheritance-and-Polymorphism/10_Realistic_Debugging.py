# %%
# Diagnose the problem. Explain the cause and fix it.
# Run only this cell; GUI examples require a desktop.
class Sensor:  # the parent (base) class
    def unit(self):  # a method that returns the unit
        return "unknown"  # the parent's general answer
class Temperature(Sensor):  # a child class for temperature
    def units(self):  # the child's method for the unit
        return "C"  # the child's own answer replaces the parent's (override)
print(Temperature().unit())  # goal: print the temperature unit
