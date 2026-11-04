# NUR 253 Adult Health II Unit 4 - question bank (authoring file). Uses engine/author.py.
# IDs follow file order and saved progress is keyed to them: add NEW questions only at the END of the last part file.
import os
_here = os.path.dirname(os.path.abspath(__file__))
exec(compile(open(os.path.join(_here, "..", "..", "engine", "author.py"), encoding="utf-8").read(), "author.py", "exec"))
UNITS.update({"h": "Hepatitis", "c": "Cirrhosis & liver failure", "y": "Hypothyroidism", "t": "Hyperthyroidism",
              "p": "Hypoparathyroidism", "q": "Hyperparathyroidism", "v": "HIV", "x": "AIDS", "a": "Allergies & anaphylaxis"})
for _part in ("qbank-1-liver.py", "qbank-2-thyroid.py", "qbank-3-hiv-aids.py", "qbank-4-allergy.py"):
    exec(compile(open(os.path.join(_here, _part), encoding="utf-8").read(), _part, "exec"))
