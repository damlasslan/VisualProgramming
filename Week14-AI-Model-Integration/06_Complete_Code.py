# %%
# C1: Interpret predictions. Complete the missing operation.
# Import a specific library component.
from sklearn.ensemble import IsolationForest
model = IsolationForest(random_state=42).fit([[20],[21],[22],[23],[24],[25]])
# Repeat the indented block for each item.
for label in model.predict([[22],[50]]):
    raise RuntimeError("TODO: replace this line with the correct operation")

# %%
# C2: Use a held-out example. Complete the missing operation.
# Import a specific library component.
from sklearn.ensemble import IsolationForest
train = [[20],[21],[22],[23],[24],[25]]
test = [[23],[60]]
model = IsolationForest(random_state=42).fit(train)
raise RuntimeError("TODO: replace this line with the correct operation")

# %%
# C3: Inspect anomaly scores. Complete the missing operation.
# Import a specific library component.
from sklearn.ensemble import IsolationForest
model = IsolationForest(random_state=42).fit([[20],[21],[22],[23],[24],[25]])
raise RuntimeError("TODO: replace this line with the correct operation")

