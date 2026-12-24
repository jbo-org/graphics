"""Run two frames of each demo through real, invisible GLFW windows on Linux."""
from pathlib import Path
import os
import shutil
import sys
import subprocess

root = Path(__file__).resolve().parents[1]
compiler = shutil.which("jbo") or sys.exit("the jbo compiler command must be on PATH")
for script in sorted((root / "examples").glob("*/main.jbo")):
    source = script.read_text()
    source = source.replace("ganai ready gi", "ready. ganai ready gi\n    glfwWindowHint(131076,0).")
    source = source.replace("ganai win != null gi", "win != null. ganai win != null gi")
    source = source.replace("cabna glfwWindowShouldClose(win) == 0 gasnu",
                            "ro frame = 0; frame < 2; frame += 1 gasnu")
    source = source.replace("\n        fanmo cabna.", "\n        fanmo ro.")
    source = source.replace(".present(win).", ".present(win). glGetError().")
    result = subprocess.run([compiler, "--package-path", root.parent, "--run", "-"],
                            input=source, cwd=script.parent, text=True,
                            capture_output=True, timeout=20)
    if result.returncode or result.stdout.splitlines() != ["1", "true", "0", "0"]:
        raise RuntimeError(f"{script}\n{result.stdout}\n{result.stderr}")
    print("GLFW smoke test passed for", script.parent.name)
