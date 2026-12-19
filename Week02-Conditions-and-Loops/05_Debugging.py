# %%
# D1: Repeat with range. Fix the undefined operation so the intended result appears.
# Repeat the indented block for each item.
for i in range(3):
    undefined_operation()  # BUG: restore the intended operation

# %%
# D2: Accumulate values. Fix the undefined operation so the intended result appears.
total = 0
# Repeat the indented block for each item.
for i in range(1, 5):
    total += i
undefined_operation()  # BUG: restore the intended operation

# %%
# D3: Repeat until condition changes. Fix the undefined operation so the intended result appears.
count = 3
# Repeat while the condition is true.
while count > 0:
    # Display the result in the terminal.
    print(count)
    undefined_operation()  # BUG: restore the intended operation

