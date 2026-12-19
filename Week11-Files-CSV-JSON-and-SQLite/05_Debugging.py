# %%
# D1: Read CSV. Fix the undefined operation so the intended result appears.
# Load a library to use its functions.
import csv, io
f = io.StringIO("sensor,value\nS1,25\n")
# Repeat the indented block for each item.
for row in csv.DictReader(f):
    undefined_operation()  # BUG: restore the intended operation

# %%
# D2: Encode JSON. Fix the undefined operation so the intended result appears.
# Load a library to use its functions.
import json
undefined_operation()  # BUG: restore the intended operation

# %%
# D3: Decode JSON. Fix the undefined operation so the intended result appears.
# Load a library to use its functions.
import json
undefined_operation()  # BUG: restore the intended operation

