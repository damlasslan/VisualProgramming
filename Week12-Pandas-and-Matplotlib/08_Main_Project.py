# %%
# Sensor monitoring project: Pandas and Matplotlib
# Load a library to use its functions.
import pandas as pd
# Load a library to use its functions.
import matplotlib.pyplot as plt
# Import a specific library component.
from pathlib import Path
p = Path("readings.csv")
df = pd.read_csv(p) if p.exists() else pd.DataFrame({"value":[22,25,31]})
# Display the result in the terminal.
print(df.describe())
# Configure or display the chart.
plt.plot(df["value"],marker="o")
# Configure or display the chart.
plt.axhline(30,linestyle="--")
# Configure or display the chart.
plt.show()

