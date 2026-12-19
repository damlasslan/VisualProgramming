# %%
# C1: Read CSV. Complete the missing operation.
import csv, io  # load csv and io (io lets a string act like a file)
f = io.StringIO("sensor,value\nS1,25\n")  # a fake file in memory with two lines
for row in csv.DictReader(f):  # DictReader turns each line into a dict using the header row as keys
    raise RuntimeError("TODO: replace this line with the correct operation")  # placeholder: replace this line with your code

# %%
# C2: Encode JSON. Complete the missing operation.
import json  # load the module for JSON text
raise RuntimeError("TODO: replace this line with the correct operation")  # placeholder: replace this line with your code

# %%
# C3: Decode JSON. Complete the missing operation.
import json  # load the module for JSON text
raise RuntimeError("TODO: replace this line with the correct operation")  # placeholder: replace this line with your code

