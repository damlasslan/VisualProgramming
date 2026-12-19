# VS Code setup (Windows)
1. Install Python 3.11 or 3.12 and VS Code. Open the extracted student folder.
2. Install recommended extensions (Python, Pylance, Jupyter, Python Debugger).
3. In a Command Prompt terminal: `python -m venv .venv`, then `.venv\Scripts\activate`, then `python -m pip install -r requirements.txt`.
4. Select `.venv` using Python: Select Interpreter; select the same kernel for interactive cells.
5. Shift+Enter runs the selected line or block (depending on settings); Run Cell runs a # %% cell. Restart the kernel between independent exercises.
6. F9 sets a breakpoint; F5 starts debugging; F10 steps over; F11 steps into.
7. Run Tkinter examples individually and close the window before continuing. Run Streamlit apps from the terminal, not the interactive window.
8. Check Tkinter with `python -m tkinter`. Check dependencies with `python -m pip check`.
