# %%
# Sensor monitoring project: Data Structures
readings = []
# Repeat the indented block for each item.
for i in range(3):
    readings.append(float(input("Temperature: ")))
# Display the result in the terminal.
print("Average:", sum(readings)/len(readings))
# Display the result in the terminal.
print("Maximum:", max(readings))

