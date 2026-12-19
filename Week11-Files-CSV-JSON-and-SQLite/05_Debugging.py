# %%
# D1: Read CSV. Fix the undefined operation so the intended result appears.
import csv, io  # load csv and io (io lets a string act like a file)
f = io.StringIO("sensor,value\nS1,25\n")  # a fake file in memory with two lines
for row in csv.DictReader(f):  # DictReader turns each line into a dict using the header row as keys
    undefined_operation()  # BUG: restore the intended operation

# %%
# D2: Encode JSON. Fix the undefined operation so the intended result appears.
import json  # load the module for JSON text
undefined_operation()  # BUG: restore the intended operation

# %%
# D3: Decode JSON. Fix the undefined operation so the intended result appears.
import json  # load the module for JSON text
undefined_operation()  # BUG: restore the intended operation

