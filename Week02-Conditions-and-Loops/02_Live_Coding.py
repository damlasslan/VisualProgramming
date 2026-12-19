# %%
# Compare a reading
temperature = 31
# Display the result in the terminal.
# > means greater than; < means less than; == tests equality.
print(temperature > 30)

# %%
# Choose a branch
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
# Multiple branches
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

# %%
# Repeat with range
# Repeat the indented block for each item.
# range(3) produces 0, 1, 2; the stop value is excluded.
for i in range(3):
    # Display the result in the terminal.
    print(i)

# %%
# Accumulate values
total = 0
# Repeat the indented block for each item.
for i in range(1, 5):
    total += i
# Display the result in the terminal.
print(total)


# %%
# while repeats while its condition is True. Update the counter to stop.
count = 0
while count < 3:
    print(count)
    count += 1  # Same as count = count + 1
# %%
# and requires both conditions; or requires at least one; not reverses a Boolean.
value = 32
active = True
print(value > 30 and active)
print(value < 20 or value > 30)
print(not active)
