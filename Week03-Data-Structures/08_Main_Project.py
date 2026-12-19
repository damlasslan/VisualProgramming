# %%
# Sensor monitoring project: Data Structures
readings = []  # start with an empty list
for i in range(3):  # ask for three readings
    readings.append(float(input("Temperature: ")))  # read a number and add it to the list
print("Average:", sum(readings)/len(readings))  # average = sum / count
print("Maximum:", max(readings))  # the largest reading

