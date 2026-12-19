# %%
# Display a table
import streamlit as st  # load Streamlit and call it st for short
import pandas as pd  # load pandas and call it pd for short
st.dataframe(pd.DataFrame({"value": [22, 25, 31]}))  # build a one-column table and show it on the page

# %%
# Display a chart
import streamlit as st  # load Streamlit and call it st for short
st.line_chart([22, 25, 31])  # draw a line chart of the three readings

# %%
# Use session state (optional: needed for 08_Main_Project.py)
# Normal variables reset on every rerun; st.session_state keeps values between reruns.
import streamlit as st  # load Streamlit and call it st for short
if "count" not in st.session_state:  # first run: the counter does not exist yet
    st.session_state.count = 0  # create the counter with the value 0
if st.button("Add"):  # st.button returns True only in the run right after a click
    st.session_state.count += 1  # add one to the stored counter
st.write(st.session_state.count)  # show the current counter

# %%
# Wrap a prediction in a function
from sklearn.ensemble import IsolationForest  # load the model class
model = IsolationForest(random_state=42).fit([[20], [21], [22], [23], [24], [25]])  # train on normal readings
def classify(value):  # define a function that takes one temperature
    return "Anomaly" if model.predict([[value]])[0] == -1 else "Normal"  # predict one row, take its answer, turn it into a word
print(classify(50))  # call the function with 50 and show the result
