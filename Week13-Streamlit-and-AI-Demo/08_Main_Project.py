# %%
# Sensor monitoring project: Streamlit dashboard with a ready-made AI check
# Run from the terminal: python -m streamlit run 08_Main_Project.py
import streamlit as st  # load Streamlit and call it st for short
import pandas as pd  # load pandas and call it pd for short
from sklearn.ensemble import IsolationForest  # load the anomaly model class
st.title("Sensor Monitor")  # page title
if "readings" not in st.session_state:  # first run: no stored readings yet
    st.session_state.readings = [22, 25, 31]  # start with three example readings
value = st.number_input("Temperature", value=25.0)  # number box for a new reading
limit = st.slider("Alert limit", 20, 40, 30)  # slider for the rule's alert limit
if st.button("Add reading"):  # True only in the run right after a click
    st.session_state.readings.append(value)  # store the new reading so it survives reruns
df = pd.DataFrame({"value": st.session_state.readings})  # put all readings in a one-column table
st.metric("Average", round(df.value.mean(), 2))  # show the average rounded to 2 decimals
st.line_chart(df)  # draw the readings as a line chart
st.dataframe(df[df.value > limit])  # show only the rows above the alert limit
train = [[20], [21], [22], [23], [24], [25], [26], [27]]  # synthetic normal readings for the model
model = IsolationForest(random_state=42).fit(train)  # learn what normal looks like
label = model.predict([[value]])[0]  # ask the model about the value in the number box
st.write("AI: Anomaly" if label == -1 else "AI: Normal")  # show the model's answer as a word
st.write("Rule: Warning" if value > limit else "Rule: Normal")  # show the simple rule's answer next to it
st.caption("Synthetic training data; demonstration only, not a validated safety system.")  # small grey note
