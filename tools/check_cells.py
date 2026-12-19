"""Smoke-test every "# %%" cell in the weekly folders.

Usage (from the repository root):
    python tools/check_cells.py            # all weeks
    python tools/check_cells.py Week07*    # some folders

Each file runs in its own process, cells in order, like a fresh kernel.
input() returns "5", Tkinter windows close after about 1.5 s,
matplotlib uses the Agg backend and Streamlit cells run with AppTest.
Cells in 05_Debugging, 06_Complete_Code and 10_Realistic_Debugging are
exercises that fail on purpose, so their errors are reported but allowed.
GUI cells need a display: on Linux use  xvfb-run -a python tools/check_cells.py
"""
import builtins, contextlib, glob, io, json, os, re, signal, subprocess, sys, time  # standard-library modules used below
from pathlib import Path  # file path helper

EXPECTED_TO_FAIL = ("05_Debugging.py", "06_Complete_Code.py", "10_Realistic_Debugging.py")  # exercise files that fail on purpose
ROOT = Path(__file__).resolve().parent.parent  # repository root folder
HAS_ALARM = hasattr(signal, "SIGALRM")  # time limits work on Linux and macOS, not on Windows


def short_mainloop(self, n=0):  # replacement for Tk.mainloop that returns after about 1.5 s
    import tkinter as tk  # Tkinter is loaded only when a cell uses it
    root = self._root()  # the main window of the widget
    end = time.time() + 1.5  # stop time
    while time.time() < end:  # keep the window alive for a moment
        try:  # the window may be closed by the cell itself
            root.update()  # process pending events and timers
        except tk.TclError:  # the window is already gone
            return  # nothing more to do
        time.sleep(0.02)  # wait a little between updates
    try:  # close the window if it is still open
        root.destroy()  # destroy the main window
    except tk.TclError:  # already closed
        pass  # ignore


def on_alarm(*_):  # called when a cell runs too long
    raise TimeoutError("cell took longer than 20 s")  # stop the cell with an error


def run_one(path):  # run all cells of one file and print one result line per cell
    src = Path(path).read_text(encoding="utf-8")  # the file's text
    cells = [c for c in re.split(r"^# %%.*$", src, flags=re.M) if c.strip()]  # split at # %% markers, drop empty parts
    builtins.input = lambda prompt="": "5"  # every input() call answers "5"
    os.environ.setdefault("MPLBACKEND", "Agg")  # matplotlib draws without opening windows
    try:  # Tkinter may be missing
        import tkinter as tk  # load Tkinter
        tk.Misc.mainloop = short_mainloop  # windows close by themselves
    except ImportError:  # no Tkinter on this Python
        pass  # GUI cells will fail and be reported
    if HAS_ALARM:  # time limits are available
        signal.signal(signal.SIGALRM, on_alarm)  # call on_alarm when the time limit is reached
    ns = {"__name__": "__main__", "__file__": str(Path(path).resolve())}  # shared variables, like one kernel
    for i, cell in enumerate(cells, 1):  # cells are numbered from 1
        rec = {"cell": i, "ok": True}  # result of this cell
        if re.search(r"^\s*(import streamlit|from streamlit)", cell, re.M):  # a Streamlit cell
            from streamlit.testing.v1 import AppTest  # runs Streamlit code without a browser
            at = AppTest.from_string(cell, default_timeout=30).run()  # run the cell as a tiny app
            if at.exception:  # the app showed an error
                rec.update(ok=False, error="; ".join(str(e.message) for e in at.exception)[:200])  # keep the message
        else:  # ordinary Python or Tkinter cell
            if HAS_ALARM:  # time limits are available
                signal.alarm(20)  # at most 20 seconds per cell
            try:  # the cell may raise an error
                with contextlib.redirect_stdout(io.StringIO()):  # hide the cell's printed output
                    exec(compile(cell, f"{path}:cell{i}", "exec"), ns)  # run the cell's code
            except BaseException as e:  # any error, including SystemExit
                rec.update(ok=False, error=f"{type(e).__name__}: {e}"[:200])  # keep the error type and message
            finally:  # always switch the time limit off
                if HAS_ALARM:  # time limits are available
                    signal.alarm(0)  # cancel the alarm
        print("RESULT " + json.dumps(rec), flush=True)  # one machine-readable line per cell


def main(patterns):  # run every file in the chosen folders and print a summary
    folders = sorted({p for pat in (patterns or ["Week*"]) for p in glob.glob(str(ROOT / pat)) if os.path.isdir(p)})  # matching folders
    files = sorted(f for d in folders for f in Path(d).rglob("*.py"))  # every .py file inside them
    total = passed = expected = 0  # counters
    unexpected = []  # messages for real failures
    for f in files:  # one process per file keeps files independent
        proc = subprocess.run([sys.executable, __file__, "--one", f.name], cwd=f.parent,  # run this script on one file
                              capture_output=True, text=True, timeout=300)  # collect its output, at most 5 minutes
        results = [json.loads(line[7:]) for line in proc.stdout.splitlines() if line.startswith("RESULT ")]  # parse result lines
        rel = f.relative_to(ROOT)  # short path for messages
        if proc.returncode != 0 and not results:  # the process crashed before any cell ran
            unexpected.append(f"{rel}: process failed: {proc.stderr.strip()[-200:]}")  # report the end of the error output
        for r in results:  # look at each cell
            total += 1  # count the cell
            if r["ok"]:  # it ran
                passed += 1  # count a success
            elif f.name in EXPECTED_TO_FAIL:  # an exercise that should fail
                expected += 1  # count it separately
            else:  # a real problem
                unexpected.append(f"{rel} cell {r['cell']}: {r['error']}")  # report it
    print(f"{len(files)} files, {total} cells: {passed} ran, {expected} failed on purpose (exercises), "  # summary line
          f"{len(unexpected)} unexpected failures")  # continued
    for u in unexpected:  # list every real problem
        print("  FAIL", u)  # one line each
    return 1 if unexpected else 0  # non-zero exit code fails CI


if __name__ == "__main__":  # run only when started as a script
    if len(sys.argv) == 3 and sys.argv[1] == "--one":  # child process mode: one file
        run_one(sys.argv[2])  # run that file's cells
    else:  # normal mode
        sys.exit(main(sys.argv[1:]))  # check the folders and exit with the result code
