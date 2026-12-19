# %%
# Group records
import pandas as pd  # load pandas (data tables) and call it pd
df = pd.DataFrame({"sensor":["S1","S1","S2"],"value":[22,24,31]})  # a table with two readings from S1 and one from S2
print(df.groupby("sensor")["value"].mean())  # optional: group rows by sensor and take each group's mean

# %%
# Draw a line chart
import matplotlib.pyplot as plt  # load the plotting module and call it plt
# Configure or display the chart.
plt.plot([22,25,31],marker="o")  # with only y values, x is 0, 1, 2; marker draws a dot at each point
# Configure or display the chart.
plt.ylabel("Temperature C")  # label the y axis
# Configure or display the chart.
plt.show()  # open the chart window (close it to continue)

# %%
# Draw a bar chart
import matplotlib.pyplot as plt  # load the plotting module and call it plt
# Configure or display the chart.
plt.bar(["S1","S2"],[22,31])  # a bar chart: one bar per sensor
# Configure or display the chart.
plt.ylabel("Temperature C")  # label the y axis
# Configure or display the chart.
plt.show()  # open the chart window (close it to continue)

