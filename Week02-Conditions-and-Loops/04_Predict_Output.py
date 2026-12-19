# %%
# Predict the output or visible behavior before running: Compare a reading
temperature = 31
# Display the result in the terminal.
print(temperature > 30)

# %%
# Predict the output or visible behavior before running: Choose a branch
temperature = 31
# Run the indented block only when the condition is true.
if temperature > 30:
    # Display the result in the terminal.
    print("Warning")
# Run this block when the preceding condition is false.
else:
    # Display the result in the terminal.
    print("Normal")

# %%
# Predict the output or visible behavior before running: Multiple branches
score = 75
# Run the indented block only when the condition is true.
if score >= 90:
    # Display the result in the terminal.
    print("A")
# Check another condition if the previous one was false.
elif score >= 60:
    # Display the result in the terminal.
    print("Pass")
# Run this block when the preceding condition is false.
else:
    # Display the result in the terminal.
    print("Retry")

