# %%
# Compare a reading
temperature = 31  # a temperature reading
# > means greater than; < means less than; == tests equality.
print(temperature > 30)  # a comparison gives True or False

# %%
# Choose a branch
temperature = 31  # a temperature reading
if temperature > 30:  # if the reading is above 30 ...
    print("Warning")  # ... this indented line runs
else:  # otherwise (the condition was False) ...
    print("Normal")  # ... this indented line runs

# %%
# Multiple branches
score = 75  # an exam score
if score >= 90:  # first check: 90 or more?
    print("A")  # runs only for 90 or more
elif score >= 60:  # checked only if the first check was False
    print("Pass")  # runs for 60 to 89
else:  # otherwise (the condition was False) ...
    print("Retry")  # runs when no check above was True

# %%
# Repeat with range
# range(3) produces 0, 1, 2; the stop value is excluded.
for i in range(3):  # i takes the values 0, 1, 2 one after another
    print(i)  # print the current value of i

# %%
# Accumulate values
total = 0  # start the running total at 0
for i in range(1, 5):  # i takes the values 1, 2, 3, 4
    total += i  # add i to the total (same as total = total + i)
print(total)  # print the final total after the loop ends


# %%
# while repeats while its condition is True. Update the counter to stop.
count = 0  # start the counter at 0
while count < 3:  # repeat as long as count is less than 3
    print(count)  # print the current count
    count += 1  # increase the counter, otherwise the loop never stops
# %%
# and requires both conditions; or requires at least one; not reverses a Boolean.
value = 32  # a reading
active = True  # is the sensor switched on?
print(value > 30 and active)  # and: True only if both sides are True
print(value < 20 or value > 30)  # or: True if at least one side is True
print(not active)  # not: turns True into False and False into True
