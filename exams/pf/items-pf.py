# NUR 333 Pediatric Final - question bank (authoring file). Uses engine/author.py.
# IDs follow file order and saved progress is keyed to them: add NEW questions only at the END of the last part file.
import os
_here = os.path.dirname(os.path.abspath(__file__))
exec(compile(open(os.path.join(_here, "..", "..", "engine", "author.py"), encoding="utf-8").read(), "author.py", "exec"))
UNITS.update({"h": "High Risk Newborn", "c": "Concepts", "p": "Health Promotion & Maintenance", "y": "Care of the Hospitalized Child",
              "x": "Communicable Diseases", "r": "Respiratory", "k": "Cardiac", "n": "Renal", "g": "GI", "s": "Derm", "u": "Neuro",
              "m": "Musculoskeletal", "e": "Endocrine/Genetic/Metabolic", "o": "Hem/Onc", "b": "Abuse/Neglect", "d": "Death"})
_P4 = os.path.join(_here, "..", "peds4")
for _part in (os.path.join(_here, "qbank-conv.py"),
              os.path.join(_P4, "qbank-1-msk.py"), os.path.join(_P4, "qbank-2-heme-onc.py"),
              os.path.join(_P4, "qbank-3-endocrine.py"), os.path.join(_P4, "qbank-4-abuse-dying.py"),
              os.path.join(_here, "qbank-new.py")):
    exec(compile(open(_part, encoding="utf-8").read(), os.path.basename(_part), "exec"))
