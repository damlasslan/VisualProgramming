"""Streamlit dashboard: same database and model as the desktop app (Week 13).
Start with: python -m streamlit run web_app.py"""
import streamlit as st  # web dashboard library
import pandas as pd  # tables for the chart and export
from core import Sensor, Store, AnomalyDetector, threshold_alert  # shared logic from core.py

st.title("Intelligent Sensor Monitoring")  # page title
st.caption("Simulated educational data - not a validated safety system.")  # small grey note
store = Store()  # the same readings.db that desktop.py uses


@st.cache_resource  # train the model once and reuse it on every rerun
def detector():  # returns the shared AI model
    return AnomalyDetector()  # created only on the first call


normal = st.button("Sample")  # True right after the user clicks Sample
unusual = st.button("Inject anomaly")  # True right after the user clicks Inject anomaly
if normal or unusual:  # one of the buttons was clicked
    store.add(Sensor().read(unusual))  # take a reading and save it
rows = store.history()  # every saved reading
if rows:  # at least one reading exists
    latest = rows[-1]  # the newest reading
    st.metric("Temperature (C)", latest.temperature)  # big number tile
    st.metric("Humidity (%)", latest.humidity)  # second tile
    st.write("Threshold alert:", threshold_alert(latest))  # rule result
    st.write("AI anomaly:", detector().unusual(latest))  # model result
    df = pd.DataFrame([r.to_dict() for r in rows])  # one table row per reading
    st.line_chart(df[["temperature", "humidity"]])  # chart of the two number columns
    st.dataframe(df)  # the full table
    st.download_button("Export CSV", df.to_csv(index=False), "readings.csv", "text/csv")  # button to download the table
else:  # no readings yet
    st.info("Press Sample to collect the first reading.")  # blue hint box
