# %%
# Sensor monitoring project: Classes and Objects
# Define a class (a blueprint for objects).
class Sensor:
    # Define a reusable function; the indented lines form its body.
    def __init__(self, name):
        # Store or access state belonging to this object.
        self.name = name
        # Store or access state belonging to this object.
        self.readings = []
    # Define a reusable function; the indented lines form its body.
    def add(self, value):
        # Store or access state belonging to this object.
        self.readings.append(value)
    # Define a reusable function; the indented lines form its body.
    def average(self):
        # Send a result back to the caller.
        return sum(self.readings)/len(self.readings) if self.readings else None
s = Sensor("S1")
# Repeat the indented block for each item.
for value in [22, 25, 31]:
    s.add(value)
# Display the result in the terminal.
print(s.name, s.average())

