# %%
# Step 1: fixed simulated readings
# No physical sensors are required.
sensor1 = 22.0  # simulated reading of sensor 1 (C)
sensor2 = 26.0  # simulated reading of sensor 2 (C)
sensor3 = 24.0  # simulated reading of sensor 3 (C)
average = (sensor1 + sensor2 + sensor3) / 3  # mean of the three readings
print("Mean temperature:", average, "C")  # print the mean with its unit

# %%
# Step 2: interactive readings
# Use valid numeric inputs for now; error handling comes later.
sensor1 = float(input("Sensor 1 (C): "))  # read sensor 1 from the keyboard as a decimal number
sensor2 = float(input("Sensor 2 (C): "))  # read sensor 2 the same way
sensor3 = float(input("Sensor 3 (C): "))  # read sensor 3 the same way
average = (sensor1 + sensor2 + sensor3) / 3  # mean of the three readings
print("Mean temperature:", round(average, 2), "C")  # print the mean rounded to 2 decimals
# Challenge: display the difference between sensor 1 and sensor 2.
