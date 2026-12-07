#!/usr/bin/env python3
"""Run nosetests and save output to security-headers-done (Task 23)."""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
os.environ.setdefault(
    "DATABASE_URI", "postgresql://postgres:postgres@localhost:5432/postgres"
)

result = subprocess.run(
    ["nosetests", "-v", "--with-spec", "--spec-color", "--with-coverage", "--cover-package=service"],
    capture_output=True,
    text=True,
    check=False,
)

out = ROOT / "security-headers-done"
out.write_text(result.stdout + ("\n" + result.stderr if result.stderr else ""), encoding="utf-8")
print(f"Wrote {out.name} (exit {result.returncode})")
sys.exit(result.returncode)