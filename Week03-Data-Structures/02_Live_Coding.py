# %%
# Index a string
name = "Sensor"  # a string is a sequence of characters
# Index 0 is the first character; -1 is the last.
print(name[0], name[-1])  # first and last character

# %%
# Slice a string
name = "Sensor"  # a string is a sequence of characters
# A slice excludes the stop index; [:3] takes the first three characters.
print(name[:3])  # characters from index 0 up to (not including) 3

# %%
# Create and extend a list
readings = [22, 25]  # a list holds several values in order
# append adds one item to the end of a mutable list.
readings.append(30)  # add 30 to the end of the list
print(readings)  # print the whole list

# %%
# Summarize a list
readings = [22, 25, 30]  # three readings
# min/max find extremes; sum adds values; len counts items.
print(min(readings), max(readings), sum(readings)/len(readings))  # smallest, largest and average value

# %%
# Use a tuple
location = (10, 20)  # a tuple: like a list, but it cannot be changed
# A tuple is immutable; unpacking assigns its two items to two names.
x, y = location  # unpacking: x gets 10, y gets 20
print(x, y)  # print both values


# %%
# A dictionary maps unique keys to values. Use a key to retrieve its value.
sensor = {"name": "S1", "value": 25}  # a dictionary of key: value pairs
print(sensor["value"])  # look up the value stored under the key "value"
sensor["value"] = 27  # change the value stored under that key
print(sensor)  # print the whole dictionary
# %%
# A set stores unique values; its order is not guaranteed.
ids = {"S1", "S2", "S1"}  # a set keeps only one copy of each value
print(len(ids))  # count the unique values
