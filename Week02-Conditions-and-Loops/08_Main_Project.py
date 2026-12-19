# %%
# Sensor monitoring project: Conditions and Loops
for i in range(3):  # ask for three readings
    reading = float(input("Temperature: "))  # read one temperature as a decimal number
    if reading > 30:  # above the alert limit?
        print("Warning")  # yes: print a warning
    else:  # no ...
        print("Normal")  # ... print Normal

