# %%
# D1: Use a default parameter. Fix the undefined operation so the intended result appears.
# Define a reusable function; the indented lines form its body.
def alert(value, limit=30):
    # Send a result back to the caller.
    return value > limit
undefined_operation()  # BUG: restore the intended operation

# %%
# D2: Use a standard module. Fix the undefined operation so the intended result appears.
# Load a library to use its functions.
import math
undefined_operation()  # BUG: restore the intended operation

# %%
# D3: Catch invalid conversion. Fix the undefined operation so the intended result appears.
# Attempt an operation that may fail.
try:
    value = float("abc")
# Handle the specified exception.
except ValueError:
    undefined_operation()  # BUG: restore the intended operation

