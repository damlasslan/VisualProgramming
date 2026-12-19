# %%
# Sensor monitoring project: Streamlit Dashboard
# Load a library to use its functions.
import streamlit as st
# Load a library to use its functions.
import pandas as pd
# Render an element in the browser app.
st.title("Sensor Monitor")
# Run the indented block only when the condition is true.
if "readings" not in st.session_state:
    # Render an element in the browser app.
    st.session_state.readings = [22,25,31]
value = st.number_input("Temperature",value=25.0)
limit = st.slider("Alert limit",20,40,30)
# Run the indented block only when the condition is true.
if st.button("Add reading"):
    # Render an element in the browser app.
    st.session_state.readings.append(value)
df = pd.DataFrame({"value":st.session_state.readings})
# Render an element in the browser app.
st.metric("Average",round(df.value.mean(),2))
# Render an element in the browser app.
st.line_chart(df)
# Render an element in the browser app.
st.dataframe(df[df.value>limit])

