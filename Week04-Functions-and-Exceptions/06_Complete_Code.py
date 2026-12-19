# %%
# C1: Use a default parameter. Complete the missing operation.
def alert(value, limit=30):  # limit is 30 unless the caller gives another value
    return value > limit  # send back True or False
raise RuntimeError("TODO: replace this line with the correct operation")  # placeholder: replace this line with your code

# %%
# C2: Use a standard module. Complete the missing operation.
import math  # load Python's built-in math module
raise RuntimeError("TODO: replace this line with the correct operation")  # placeholder: replace this line with your code

# %%
# C3: Catch invalid conversion. Complete the missing operation.
try:  # try the indented code ...
    value = float("abc")  # "abc" is not a number, so this raises ValueError
except ValueError:  # ... and if a ValueError happens, run this block instead of crashing
    raise RuntimeError("TODO: replace this line with the correct operation")  # placeholder: replace this line with your code

