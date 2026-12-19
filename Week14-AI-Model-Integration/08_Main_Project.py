# %%
# Sensor monitoring project: AI Model Integration
# Load a library to use its functions.
import streamlit as st
# Import a specific library component.
from sklearn.ensemble import IsolationForest
# Render an element in the browser app.
st.title("AI Sensor Monitor")
train = [[20],[21],[22],[23],[24],[25],[26],[27]]
model = IsolationForest(random_state=42).fit(train)
value = st.number_input("Temperature",value=25.0)
# Run the indented block only when the condition is true.
if st.button("Analyze"):
    label = model.predict([[value]])[0]
    # Render an element in the browser app.
    st.write("AI: Anomaly" if label == -1 else "AI: Normal")
    # Render an element in the browser app.
    st.write("Rule: Warning" if value > 30 else "Rule: Normal")
    # Render an element in the browser app.
    st.caption("Synthetic training data; demonstration only, not a validated safety system.")

