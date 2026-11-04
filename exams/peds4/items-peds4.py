# NUR 333 Pediatrics Unit 4 - question bank (authoring file). Uses engine/author.py.
# IDs follow file order and saved progress is keyed to them: add NEW questions only at the END of the last part file.
import os
_here = os.path.dirname(os.path.abspath(__file__))
exec(compile(open(os.path.join(_here, "..", "..", "engine", "author.py"), encoding="utf-8").read(), "author.py", "exec"))
UNITS.update({"m": "Musculoskeletal", "o": "Hematologic & oncologic", "e": "Endocrine, metabolic & genetic",
              "b": "Child abuse & neglect", "d": "Care of the dying child"})
for _part in ("qbank-1-msk.py", "qbank-2-heme-onc.py", "qbank-3-endocrine.py", "qbank-4-abuse-dying.py"):
    exec(compile(open(os.path.join(_here, _part), encoding="utf-8").read(), _part, "exec"))
