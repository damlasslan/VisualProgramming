# %%
# Repeat until condition changes
count = 3  # start counting down from 3
while count > 0:  # repeat while count is above 0
    print(count)  # print the current count
    count -= 1  # decrease by one (same as count = count - 1)

# %%
# Combine conditions
temperature = 32  # a temperature reading
humidity = 80  # a humidity reading (%)
print(temperature > 30 and humidity > 70)  # True only when both readings are high

# %%
# Skip a value
for i in range(5):  # i takes the values 0 to 4
    if i == 2:  # == tests whether two values are equal
        continue  # skip the rest of this round and go to the next i
    print(i)  # print i (never reached when i is 2)

