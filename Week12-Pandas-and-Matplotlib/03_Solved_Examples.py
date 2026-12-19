# %%
# Group records
# Load a library to use its functions.
import pandas as pd
df = pd.DataFrame({"sensor":["S1","S1","S2"],"value":[22,24,31]})
# Display the result in the terminal.
print(df.groupby("sensor")["value"].mean())

# %%
# Draw a line chart
# Load a library to use its functions.
import matplotlib.pyplot as plt
# Configure or display the chart.
plt.plot([22,25,31],marker="o")
# Configure or display the chart.
plt.ylabel("Temperature C")
# Configure or display the chart.
plt.show()

# %%
# Draw a bar chart
# Load a library to use its functions.
import matplotlib.pyplot as plt
# Configure or display the chart.
plt.bar(["S1","S2"],[22,31])
# Configure or display the chart.
plt.ylabel("Temperature C")
# Configure or display the chart.
plt.show()

