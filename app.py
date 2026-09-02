import runpy
import sys
from pathlib import Path

# Execute agrosense-app.py as main module
app_path = Path(__file__).parent / "agrosense-app.py"
runpy.run_path(str(app_path), run_name="__main__")
