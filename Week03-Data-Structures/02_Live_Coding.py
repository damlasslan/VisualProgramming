# %%
# Index a string
name = "Sensor"
# Display the result in the terminal.
# Index 0 is the first character; -1 is the last.
print(name[0], name[-1])

# %%
# Slice a string
name = "Sensor"
# Display the result in the terminal.
# A slice excludes the stop index; [:3] takes the first three characters.
print(name[:3])

# %%
# Create and extend a list
readings = [22, 25]
# append adds one item to the end of a mutable list.
readings.append(30)
# Display the result in the terminal.
print(readings)

# %%
# Summarize a list
readings = [22, 25, 30]
# Display the result in the terminal.
# min/max find extremes; sum adds values; len counts items.
print(min(readings), max(readings), sum(readings)/len(readings))

# %%
# Use a tuple
location = (10, 20)
# A tuple is immutable; unpacking assigns its two items to two names.
x, y = location
# Display the result in the terminal.
print(x, y)


# %%
# A dictionary maps unique keys to values. Use a key to retrieve its value.
sensor = {"name": "S1", "value": 25}
print(sensor["value"])
sensor["value"] = 27
print(sensor)
# %%
# A set stores unique values; its order is not guaranteed.
ids = {"S1", "S2", "S1"}
print(len(ids))
