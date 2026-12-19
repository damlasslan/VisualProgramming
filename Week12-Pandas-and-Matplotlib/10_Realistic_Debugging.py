# %%
# Diagnose the problem. Explain the cause and fix it.
# Run only this cell; GUI examples require a desktop.
import pandas as pd
df = pd.DataFrame({"temperature": [20, 30]})
print(df["Temperature"].mean())
