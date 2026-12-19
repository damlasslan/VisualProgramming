# %%
# D1: Repeat with range. Fix the undefined operation so the intended result appears.
for i in range(3):  # repeat three times with i = 0, 1, 2
    undefined_operation()  # BUG: restore the intended operation

# %%
# D2: Accumulate values. Fix the undefined operation so the intended result appears.
total = 0  # start the running total at 0
for i in range(1, 5):  # i takes the values 1, 2, 3, 4
    total += i  # add i to the total
undefined_operation()  # BUG: restore the intended operation

# %%
# D3: Repeat until condition changes. Fix the undefined operation so the intended result appears.
count = 3  # start counting down from 3
while count > 0:  # repeat while count is above 0
    print(count)  # print the current count
    undefined_operation()  # BUG: restore the intended operation

