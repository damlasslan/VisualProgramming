# %%
# Predict the output or visible behavior before running: Compare a reading
temperature = 31  # a temperature reading
print(temperature > 30)  # print the result of the comparison

# %%
# Predict the output or visible behavior before running: Choose a branch
temperature = 31  # a temperature reading
if temperature > 30:  # check the reading
    print("Warning")  # branch 1
else:  # otherwise
    print("Normal")  # branch 2

# %%
# Predict the output or visible behavior before running: Multiple branches
score = 75  # an exam score
if score >= 90:  # first check
    print("A")  # branch for the first check
elif score >= 60:  # second check
    print("Pass")  # branch for the second check
else:  # otherwise
    print("Retry")  # branch when no check is True

