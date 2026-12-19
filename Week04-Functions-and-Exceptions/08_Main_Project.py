# %%
# Sensor monitoring project: Functions and Exceptions
# Define a reusable function; the indented lines form its body.
def average(values):
    # Send a result back to the caller.
    return sum(values)/len(values) if values else None
readings = []
# Repeat the indented block for each item.
for i in range(3):
    # Attempt an operation that may fail.
    try:
        readings.append(float(input("Temperature: ")))
    # Handle the specified exception.
    except ValueError:
        # Display the result in the terminal.
        print("Invalid reading skipped")
# Display the result in the terminal.
print(average(readings))

