# %%
# Diagnose the problem. Explain the cause and fix it.
# Run with: python -m streamlit run 10_Realistic_Debugging.py
import streamlit as st  # load Streamlit and call it st for short
st.slider("Temperature", 0, 50)  # first slider for temperature
st.slider("Temperature", 0, 50)  # second slider for temperature

# %%
# Diagnose the problem. Explain the cause and fix it.
from sklearn.ensemble import IsolationForest  # load the model class
model = IsolationForest(random_state=42)  # create the model
model.fit([20, 21, 22, 50])  # train it on four temperature readings
