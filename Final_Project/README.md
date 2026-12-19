# Intelligent Sensor Monitoring System
Open this folder in VS Code. Use Python 3.11 or 3.12 and select your interpreter.

```
python -m venv .venv
```
Activate on Windows with `.venv\Scripts\activate` (Command Prompt), then:
```
python -m pip install -r requirements.txt
python -m unittest -v test_project test_apps
python desktop.py
python -m streamlit run web_app.py
```
Run the desktop and web commands in separate terminals if desired. Both use readings.db in this folder. No hardware or credentials needed. Click Sample, then Inject anomaly. Desktop Start timer samples every second; Stop cancels it. The web app refreshes on interaction. The model is trained on simulated normal data and is not validated for real-world safety decisions.

## Learning path
Weeks 1–3: readings, arithmetic, lists; 4–6: functions, classes; 7: desktop; 9–10: timer and canvas; 11: SQLite; 12: DataFrame and charts; 13: web dashboard and the ready-made anomaly model; 14: project presentations. Every line of code has a comment that explains it. The AI model is optional in student projects.

Extra tests for the two apps: `python -m unittest -v test_apps` (the desktop test needs a screen).
