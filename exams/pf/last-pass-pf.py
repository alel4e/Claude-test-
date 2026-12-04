# LAST_PASS for the NUR 333 final drill (keys are exact question text), collected by items-pf.py.
import os, runpy
LAST_PASS = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "items-pf.py"))["LAST_PASS"]
