# ROW_STEMS for the Maternal Newborn Unit 3 drill, in the engine's format (keys are exact question text).
# Written beside each question in qbank-*.py and collected by items-mn3.py.
import os, runpy
ROW_STEMS = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "items-mn3.py"))["ROW_STEMS"]
