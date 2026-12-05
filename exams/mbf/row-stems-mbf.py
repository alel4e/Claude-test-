# ROW_STEMS for the Maternal-Newborn final drill (keys are exact question text), collected by items-mbf.py.
import os, runpy
ROW_STEMS = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "items-mbf.py"))["ROW_STEMS"]
