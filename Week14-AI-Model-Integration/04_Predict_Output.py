# %%
# Predict the output or visible behavior before running: Represent feature rows
X = [[22],[25],[31]]
# Display the result in the terminal.
print(X)

# %%
# Predict the output or visible behavior before running: Rule baseline
values = [22,25,31]
# Display the result in the terminal.
print([v>30 for v in values])

# %%
# Predict the output or visible behavior before running: Fit an anomaly model
# Import a specific library component.
from sklearn.ensemble import IsolationForest
model = IsolationForest(random_state=42).fit([[20],[21],[22],[23],[24],[25]])
# Display the result in the terminal.
print(model.predict([[22],[50]]))

