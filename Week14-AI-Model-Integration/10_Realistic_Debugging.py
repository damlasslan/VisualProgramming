# %%
# Diagnose the problem. Explain the cause and fix it.
# Run only this cell; GUI examples require a desktop.
from sklearn.ensemble import IsolationForest
model = IsolationForest(random_state=42)
model.fit([20, 21, 22, 50])
