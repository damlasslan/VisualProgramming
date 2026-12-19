# %%
# Sensor monitoring project: Conditions and Loops
# Repeat the indented block for each item.
for i in range(3):
    reading = float(input("Temperature: "))
    # Run the indented block only when the condition is true.
    if reading > 30:
        # Display the result in the terminal.
        print("Warning")
    # Run this block when the preceding condition is false.
    else:
        # Display the result in the terminal.
        print("Normal")

