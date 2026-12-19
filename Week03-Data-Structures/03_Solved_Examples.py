# %%
# Look up a dictionary key
sensor = {"id": "S1", "value": 25}
# Display the result in the terminal.
print(sensor["value"])

# %%
# Remove duplicates with a set
ids = ["S1", "S1", "S2"]
# Display the result in the terminal.
print(sorted(set(ids)))

# %%
# Loop through records
records = [{"id":"S1","value":22},{"id":"S2","value":31}]
# Repeat the indented block for each item.
for record in records:
    # Display the result in the terminal.
    print(record["id"], record["value"])

