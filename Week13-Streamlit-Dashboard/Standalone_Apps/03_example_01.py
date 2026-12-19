# Display a table
# Load a library to use its functions.
import streamlit as st
# Load a library to use its functions.
import pandas as pd
# Render an element in the browser app.
st.dataframe(pd.DataFrame({"value":[22,25,31]}))
