# %%
# Look up a dictionary key
sensor = {"id": "S1", "value": 25}  # a dictionary describing one sensor
print(sensor["value"])  # get the value stored under the key "value"

# %%
# Remove duplicates with a set
ids = ["S1", "S1", "S2"]  # a list with a duplicate
print(sorted(set(ids)))  # set() removes duplicates, sorted() returns them as a sorted list

# %%
# Loop through records
records = [{"id":"S1","value":22},{"id":"S2","value":31}]  # a list of dictionaries, one per sensor
for record in records:  # take each dictionary in turn
    print(record["id"], record["value"])  # print two fields of the current record

