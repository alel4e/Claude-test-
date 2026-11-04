# LAST_PASS for the Adult Health Unit 4 drill, in the engine's format (keys are exact question text).
# Written beside each question in qbank-*.py and collected by items-ah4.py.
import os, runpy
LAST_PASS = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "items-ah4.py"))["LAST_PASS"]
