# ROW_STEMS for the NUR 333 final drill (keys are exact question text), collected by items-pf.py.
import os, runpy
ROW_STEMS = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "items-pf.py"))["ROW_STEMS"]
