# %%
# Step 1: fixed simulated readings
# No physical sensors are required.
sensor1 = 22.0
sensor2 = 26.0
sensor3 = 24.0
average = (sensor1 + sensor2 + sensor3) / 3
print("Mean temperature:", average, "C")

# %%
# Step 2: interactive readings
# Use valid numeric inputs for now; error handling comes later.
sensor1 = float(input("Sensor 1 (C): "))
sensor2 = float(input("Sensor 2 (C): "))
sensor3 = float(input("Sensor 3 (C): "))
average = (sensor1 + sensor2 + sensor3) / 3
print("Mean temperature:", round(average, 2), "C")
# Challenge: display the difference between sensor 1 and sensor 2.
