# Use a slider
import streamlit as st  # load Streamlit and call it st for short
limit = st.slider("Limit",20,40,30)  # slider from 20 to 40 that starts at 30
st.write(limit)  # show the chosen number
