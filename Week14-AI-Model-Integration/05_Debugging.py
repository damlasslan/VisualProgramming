# %%
# D1: Interpret predictions. Fix the undefined operation so the intended result appears.
# Import a specific library component.
from sklearn.ensemble import IsolationForest
model = IsolationForest(random_state=42).fit([[20],[21],[22],[23],[24],[25]])
# Repeat the indented block for each item.
for label in model.predict([[22],[50]]):
    undefined_operation()  # BUG: restore the intended operation

# %%
# D2: Use a held-out example. Fix the undefined operation so the intended result appears.
# Import a specific library component.
from sklearn.ensemble import IsolationForest
train = [[20],[21],[22],[23],[24],[25]]
test = [[23],[60]]
model = IsolationForest(random_state=42).fit(train)
undefined_operation()  # BUG: restore the intended operation

# %%
# D3: Inspect anomaly scores. Fix the undefined operation so the intended result appears.
# Import a specific library component.
from sklearn.ensemble import IsolationForest
model = IsolationForest(random_state=42).fit([[20],[21],[22],[23],[24],[25]])
undefined_operation()  # BUG: restore the intended operation

