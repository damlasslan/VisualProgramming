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
import builtins, contextlib, glob, io, json, os, re, signal, subprocess, sys, time
from pathlib import Path

EXPECTED_TO_FAIL = ("05_Debugging.py", "06_Complete_Code.py", "10_Realistic_Debugging.py")
ROOT = Path(__file__).resolve().parent.parent


def run_one(path):
    src = Path(path).read_text(encoding="utf-8")
    cells = [c for c in re.split(r"^# %%.*$", src, flags=re.M) if c.strip()]
    builtins.input = lambda prompt="": "5"
    os.environ.setdefault("MPLBACKEND", "Agg")
    try:
        import tkinter as tk

        def short_mainloop(self, n=0):
            root = self._root()
            end = time.time() + 1.5
            while time.time() < end:
                try:
                    root.update()
                except tk.TclError:
                    return
                time.sleep(0.02)
            try:
                root.destroy()
            except tk.TclError:
                pass
        tk.Misc.mainloop = short_mainloop
    except ImportError:
        pass

    def on_alarm(*_):
        raise TimeoutError("cell took longer than 20 s")
    if hasattr(signal, "SIGALRM"):
        signal.signal(signal.SIGALRM, on_alarm)
    ns = {"__name__": "__main__", "__file__": str(Path(path).resolve())}
    for i, cell in enumerate(cells, 1):
        rec = {"cell": i, "ok": True}
        if re.search(r"^\s*(import streamlit|from streamlit)", cell, re.M):
            from streamlit.testing.v1 import AppTest
            at = AppTest.from_string(cell, default_timeout=30).run()
            if at.exception:
                rec.update(ok=False, error="; ".join(str(e.message) for e in at.exception)[:200])
        else:
            if hasattr(signal, "SIGALRM"):
                signal.alarm(20)
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    exec(compile(cell, f"{path}:cell{i}", "exec"), ns)
            except BaseException as e:
                rec.update(ok=False, error=f"{type(e).__name__}: {e}"[:200])
            finally:
                if hasattr(signal, "SIGALRM"):
                    signal.alarm(0)
        print("RESULT " + json.dumps(rec), flush=True)


def main(patterns):
    folders = sorted({p for pat in (patterns or ["Week*"]) for p in glob.glob(str(ROOT / pat)) if os.path.isdir(p)})
    files = sorted(f for d in folders for f in Path(d).rglob("*.py"))
    total = passed = expected = 0
    unexpected = []
    for f in files:
        proc = subprocess.run([sys.executable, __file__, "--one", f.name], cwd=f.parent,
                              capture_output=True, text=True, timeout=300)
        results = [json.loads(l[7:]) for l in proc.stdout.splitlines() if l.startswith("RESULT ")]
        rel = f.relative_to(ROOT)
        if proc.returncode != 0 and not results:
            unexpected.append(f"{rel}: process failed: {proc.stderr.strip()[-200:]}")
        for r in results:
            total += 1
            if r["ok"]:
                passed += 1
            elif f.name in EXPECTED_TO_FAIL:
                expected += 1
            else:
                unexpected.append(f"{rel} cell {r['cell']}: {r['error']}")
    print(f"{len(files)} files, {total} cells: {passed} ran, {expected} failed on purpose (exercises), "
          f"{len(unexpected)} unexpected failures")
    for u in unexpected:
        print("  FAIL", u)
    return 1 if unexpected else 0


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--one":
        run_one(sys.argv[2])
    else:
        sys.exit(main(sys.argv[1:]))
