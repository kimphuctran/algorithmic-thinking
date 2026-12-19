"""Run the student companion offline with Python 3.10+ and an optional C99 compiler."""

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
LABS = ROOT / "labs"
# Ignore installed packages and user Python settings. Keep assertions enabled.
PYTHON = [sys.executable, "-I", "-B", "-S", "-X", "utf8"]


def check_notebook(path, work):
    """Run plain Python cells in order, preserving cell numbers in tracebacks."""
    notebook = json.loads(path.read_text(encoding="utf-8"))
    commands = []
    for index, cell in enumerate(notebook["cells"], start=1):
        if cell["cell_type"] == "code":
            source = "".join(cell["source"])
            label = f"{path.name} cell {index}"
            commands.append(f"exec(compile({source!r}, {label!r}, 'exec'))")
    if not commands:
        raise ValueError(f"{path.name} has no code cells")
    # Use one fresh interpreter per notebook. Cells share only that notebook's state.
    subprocess.run(
        [*PYTHON, "-"], input="\n".join(commands).encode("utf-8"), cwd=work,
        stdout=subprocess.DEVNULL, check=True, timeout=120,
    )
    print(f"  {path.name} ({len(commands)} cells)", flush=True)
    return len(commands)


def check_queue(work):
    expected = b"B"
    script = ROOT / "code" / "first_queue.py"
    if subprocess.check_output([*PYTHON, script], cwd=work).strip() != expected:
        raise AssertionError("The first shortest queue should be B")
    compiler = shutil.which("cc") or shutil.which("gcc") or shutil.which("clang")
    if compiler is None:
        print("Python queue passed. Skipping C99 because no compiler was found.")
        return
    binary = Path(work) / "queue.exe"
    source = ROOT / "code" / "queue.c"
    subprocess.run([compiler, "-std=c99", "-Wall", "-Wextra", source, "-o", binary],
                   cwd=work, check=True)
    if subprocess.check_output([binary], cwd=work).strip() != expected:
        raise AssertionError("C and Python disagree on the first shortest queue")
    print("Both Python and C99 select queue B.")


def main():
    if sys.version_info < (3, 10):
        raise SystemExit("Please use Python 3.10 or later.")
    scripts = [p for folder in ("code", "labs", "tests", "tools")
               for p in (ROOT / folder).rglob("*.py")]
    for path in scripts:
        compile(path.read_bytes(), str(path), "exec")
    print(f"Syntax checked in {len(scripts)} Python files.", flush=True)

    for folder in (LABS / "lab08", ROOT / "tests"):
        subprocess.run([*PYTHON, "-m", "unittest", "discover", "-s", folder, "-v"],
                       check=True, cwd=ROOT)

    notebooks = sorted(LABS.glob("*.ipynb"))
    if len(notebooks) != 26:
        raise ValueError(f"Expected 26 student notebooks, found {len(notebooks)}")
    total = 0
    for path in notebooks:
        with tempfile.TemporaryDirectory() as work:
            total += check_notebook(path, work)
    with tempfile.TemporaryDirectory() as work:
        check_queue(work)
    print(f"Passed all {len(notebooks)} notebooks ({total} code cells).")


if __name__ == "__main__":
    main()
