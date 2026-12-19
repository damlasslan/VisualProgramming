# %%
# D1: Use a default parameter. Fix the undefined operation so the intended result appears.
def alert(value, limit=30):  # limit is 30 unless the caller gives another value
    return value > limit  # send back True or False
undefined_operation()  # BUG: restore the intended operation

# %%
# D2: Use a standard module. Fix the undefined operation so the intended result appears.
import math  # load Python's built-in math module
undefined_operation()  # BUG: restore the intended operation

# %%
# D3: Catch invalid conversion. Fix the undefined operation so the intended result appears.
try:  # try the indented code ...
    value = float("abc")  # "abc" is not a number, so this raises ValueError
except ValueError:  # ... and if a ValueError happens, run this block instead of crashing
    undefined_operation()  # BUG: restore the intended operation

