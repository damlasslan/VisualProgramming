# %%
# Repeat until condition changes
count = 3
# Repeat while the condition is true.
while count > 0:
    # Display the result in the terminal.
    print(count)
    count -= 1

# %%
# Combine conditions
temperature = 32
humidity = 80
# Display the result in the terminal.
print(temperature > 30 and humidity > 70)

# %%
# Skip a value
# Repeat the indented block for each item.
for i in range(5):
    # Run the indented block only when the condition is true.
    if i == 2:
        continue
    # Display the result in the terminal.
    print(i)

