# %%
# Sensor monitoring project: Pandas and Matplotlib
import pandas as pd  # load pandas (data tables) and call it pd
import matplotlib.pyplot as plt  # load the plotting module and call it plt
from pathlib import Path  # Path represents a file path and has helper methods
p = Path("readings.csv")  # the CSV file saved by the Week 11 project, if it is in this folder
df = pd.read_csv(p) if p.exists() else pd.DataFrame({"value":[22,25,31]})  # read the file if it exists, otherwise use example data
print(df.describe())  # count, mean, min, max and more for each column
# Configure or display the chart.
plt.plot(df["value"],marker="o")  # plot the readings
# Configure or display the chart.
plt.axhline(30,linestyle="--")  # a dashed horizontal line at the alert limit 30
# Configure or display the chart.
plt.show()  # open the chart window (close it to continue)

