# ROW_STEMS for the Peds Unit 4 drill, in the engine's format (keys are exact question text).
# Written beside each question in qbank-*.py and collected by items-peds4.py.
import os, runpy
ROW_STEMS = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "items-peds4.py"))["ROW_STEMS"]
