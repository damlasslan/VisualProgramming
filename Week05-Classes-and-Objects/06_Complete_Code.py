# %%
# C1: Independent objects. Complete the missing operation.
# Define a class (a blueprint for objects).
class Sensor:
    # Define a reusable function; the indented lines form its body.
    def __init__(self, value):
        # Store or access state belonging to this object.
        self.value = value
a = Sensor(20)
b = Sensor(30)
raise RuntimeError("TODO: replace this line with the correct operation")

# %%
# C2: Update state. Complete the missing operation.
# Define a class (a blueprint for objects).
class Counter:
    # Define a reusable function; the indented lines form its body.
    def __init__(self):
        # Store or access state belonging to this object.
        self.count = 0
    # Define a reusable function; the indented lines form its body.
    def increment(self):
        # Store or access state belonging to this object.
        self.count += 1
c = Counter()
c.increment()
raise RuntimeError("TODO: replace this line with the correct operation")

# %%
# C3: Represent an object. Complete the missing operation.
# Define a class (a blueprint for objects).
class Sensor:
    # Define a reusable function; the indented lines form its body.
    def __init__(self, name):
        # Store or access state belonging to this object.
        self.name = name
    # Define a reusable function; the indented lines form its body.
    def __str__(self):
        # Send a result back to the caller.
        return self.name
raise RuntimeError("TODO: replace this line with the correct operation")

