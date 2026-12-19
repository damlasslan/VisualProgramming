# %%
# Represent feature rows
# Each inner list is one sample; each element is a feature.
X = [[22],[25],[31]]
# Display the result in the terminal.
print(X)

# %%
# Rule baseline
values = [22,25,31]
# Display the result in the terminal.
# A list comprehension builds a list by evaluating an expression for each item.
print([v>30 for v in values])

# %%
# Fit an anomaly model
# Import a specific library component.
from sklearn.ensemble import IsolationForest
# fit learns from training rows; random_state makes the example reproducible.
model = IsolationForest(random_state=42).fit([[20],[21],[22],[23],[24],[25]])
# Display the result in the terminal.
# predict returns 1 for inliers and -1 for outliers, not probabilities.
print(model.predict([[22],[50]]))

# %%
# Interpret predictions
# Import a specific library component.
from sklearn.ensemble import IsolationForest
# fit learns from training rows; random_state makes the example reproducible.
model = IsolationForest(random_state=42).fit([[20],[21],[22],[23],[24],[25]])
# Repeat the indented block for each item.
for label in model.predict([[22],[50]]):
    # Display the result in the terminal.
    print("Anomaly" if label == -1 else "Normal")

# %%
# Use a held-out example
# Import a specific library component.
from sklearn.ensemble import IsolationForest
train = [[20],[21],[22],[23],[24],[25]]
test = [[23],[60]]
model = IsolationForest(random_state=42).fit(train)
# Display the result in the terminal.
print(model.predict(test))

