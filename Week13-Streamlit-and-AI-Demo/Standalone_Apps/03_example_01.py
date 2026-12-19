# Display a table
import streamlit as st  # load Streamlit and call it st for short
import pandas as pd  # load pandas and call it pd for short
st.dataframe(pd.DataFrame({"value":[22,25,31]}))  # build a one-column table and show it
