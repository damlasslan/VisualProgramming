# %%
# Part A: Streamlit
# Display text
# Streamlit runs the whole script again from top to bottom after every widget interaction.
import streamlit as st  # load Streamlit and call it st for short
st.title("Sensor Monitor")  # show a large title at the top of the page

# %%
# Read a number
import streamlit as st  # load Streamlit and call it st for short
value = st.number_input("Temperature", value=25.0)  # number box; returns the number currently in it
st.write(value)  # show the value on the page

# %%
# Use a slider
import streamlit as st  # load Streamlit and call it st for short
limit = st.slider("Limit", 20, 40, 30)  # slider from 20 to 40 that starts at 30; returns the chosen number
st.write(limit)  # show the chosen number on the page

# %%
# Display a warning
import streamlit as st  # load Streamlit and call it st for short
value = st.number_input("Temperature", value=31.0, key="warning_temperature")  # key gives this widget a unique name
if value > 30:  # check whether the temperature is above 30
    st.warning("High temperature")  # show a yellow warning box only when the check is true

# %%
# Display a metric
import streamlit as st  # load Streamlit and call it st for short
st.metric("Temperature", "25 C")  # show a label with a large value, like a dashboard tile

# %%
# Part B: AI demo with a ready-made model
# We use the model as a black box: fit() learns, predict() answers. Model theory is not part of this course.
# Represent feature rows
X = [[22], [25], [31]]  # a list of rows; each inner list is one sample with one feature (temperature)
print(X)  # show the rows in the terminal

# %%
# Rule baseline: a simple if-rule to compare with the model
values = [22, 25, 31]  # three temperature readings
print([v > 30 for v in values])  # build a list of True/False: is each reading above 30?

# %%
# Fit a ready-made anomaly model
from sklearn.ensemble import IsolationForest  # load one model class from scikit-learn
model = IsolationForest(random_state=42).fit([[20], [21], [22], [23], [24], [25]])  # learn what normal readings look like; random_state gives the same result every run
print(model.predict([[22], [50]]))  # ask the model about two new readings; 1 means normal, -1 means anomaly

# %%
# Interpret predictions
from sklearn.ensemble import IsolationForest  # load the model class
model = IsolationForest(random_state=42).fit([[20], [21], [22], [23], [24], [25]])  # train on normal readings
for label in model.predict([[22], [50]]):  # go through each answer the model gives
    print("Anomaly" if label == -1 else "Normal")  # turn -1/1 into a readable word

# %%
# Use a held-out example
from sklearn.ensemble import IsolationForest  # load the model class
train = [[20], [21], [22], [23], [24], [25]]  # readings used for learning
test = [[23], [60]]  # new readings the model has not seen
model = IsolationForest(random_state=42).fit(train)  # learn only from the training readings
print(model.predict(test))  # check the unseen readings
