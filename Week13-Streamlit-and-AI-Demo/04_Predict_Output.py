# %%
# Predict the output or visible behavior before running: Display text
import streamlit as st  # load Streamlit and call it st for short
st.title("Sensor Monitor")  # show a title on the page

# %%
# Predict the output or visible behavior before running: Read a number
import streamlit as st  # load Streamlit and call it st for short
value = st.number_input("Temperature", value=25.0)  # number box with a starting value
st.write(value)  # show the value on the page

# %%
# Predict the output or visible behavior before running: Use a slider
import streamlit as st  # load Streamlit and call it st for short
limit = st.slider("Limit", 20, 40, 30)  # slider with a minimum, maximum and starting value
st.write(limit)  # show the chosen number on the page

# %%
# Predict the output or visible behavior before running: Fit an anomaly model
from sklearn.ensemble import IsolationForest  # load the model class
model = IsolationForest(random_state=42).fit([[20], [21], [22], [23], [24], [25]])  # train on six readings
print(model.predict([[22], [50]]))  # ask the model about two readings
