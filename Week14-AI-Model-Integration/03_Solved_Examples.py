# %%
# Inspect anomaly scores
# Import a specific library component.
from sklearn.ensemble import IsolationForest
model = IsolationForest(random_state=42).fit([[20],[21],[22],[23],[24],[25]])
# Display the result in the terminal.
print(model.decision_function([[22],[50]]))

# %%
# Compare with known labels
# Import a specific library component.
from sklearn.metrics import confusion_matrix
# Display the result in the terminal.
print(confusion_matrix([0,0,1,1],[0,1,1,1]))

# %%
# Wrap prediction in a function
# Import a specific library component.
from sklearn.ensemble import IsolationForest
model = IsolationForest(random_state=42).fit([[20],[21],[22],[23],[24],[25]])
# Define a reusable function; the indented lines form its body.
def classify(value):
    # Send a result back to the caller.
    return "Anomaly" if model.predict([[value]])[0] == -1 else "Normal"
# Display the result in the terminal.
print(classify(50))

