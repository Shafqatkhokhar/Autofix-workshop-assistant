"""One command to regenerate everything: python scripts/build_data.py"""
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
for script in ("generate_notes.py", "load_store.py"):
    subprocess.run([sys.executable, str(here / script)], check=True)
