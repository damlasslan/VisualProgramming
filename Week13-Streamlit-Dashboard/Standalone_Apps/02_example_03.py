# Use a slider
# Load a library to use its functions.
import streamlit as st
limit = st.slider("Limit",20,40,30)
# Render an element in the browser app.
st.write(limit)
