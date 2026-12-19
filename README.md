# AID204 Visual Programming with Python

12 teaching weeks, Week 8 midterm review, Week 13 Streamlit with a short ready-made AI demo, and Week 14 project presentations. Every line of code has an English comment that explains it. Install Python and VS Code with Python and Jupyter extensions. Create a virtual environment and install requirements with python -m pip install -r requirements.txt. Tkinter requires a desktop display and may require python3-tk on Linux. Run GUI and Streamlit examples individually. Use a fresh kernel for independent cells. The project evolves as weekly snapshots, not a single production application.


## Checking the materials
From the repository root, with the virtual environment active:

```
python tools/check_cells.py
python tools/check_comments.py
cd Final_Project
python -m unittest -v test_project test_apps
```

`tools/check_cells.py` runs every `# %%` cell (input() answers "5", Tkinter windows close by themselves, Streamlit cells run headless). Cells in `05_Debugging`, `06_Complete_Code` and `10_Realistic_Debugging` fail on purpose until students fix them. GitHub Actions runs the same checks on every push.
