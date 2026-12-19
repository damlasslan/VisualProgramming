# %%
# D1: Independent objects. Fix the undefined operation so the intended result appears.
# Define a class (a blueprint for objects).
class Sensor:
    # Define a reusable function; the indented lines form its body.
    def __init__(self, value):
        # Store or access state belonging to this object.
        self.value = value
a = Sensor(20)
b = Sensor(30)
undefined_operation()  # BUG: restore the intended operation

# %%
# D2: Update state. Fix the undefined operation so the intended result appears.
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
undefined_operation()  # BUG: restore the intended operation

# %%
# D3: Represent an object. Fix the undefined operation so the intended result appears.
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
undefined_operation()  # BUG: restore the intended operation

