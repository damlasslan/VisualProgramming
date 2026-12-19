# %%
# Sensor monitoring project: Functions and Exceptions
def average(values):  # define a function that takes a list of numbers
    return sum(values)/len(values) if values else None  # the average, or None for an empty list
readings = []  # start with an empty list
for i in range(3):  # ask for three readings
    try:  # try the indented code ...
        readings.append(float(input("Temperature: ")))  # convert the typed text and add it to the list
    except ValueError:  # ... and if a ValueError happens, run this block instead of crashing
        print("Invalid reading skipped")  # tell the user the input was not a number
print(average(readings))  # print the average of the valid readings

