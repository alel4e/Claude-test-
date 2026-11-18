# NUR 343 Mother-Baby (Maternal & Women's Health) Unit 4 - question bank (authoring file). Uses engine/author.py.
# IDs follow file order and saved progress is keyed to them: add NEW questions only at the END of the last part file.
import os
_here = os.path.dirname(os.path.abspath(__file__))
exec(compile(open(os.path.join(_here, "..", "..", "engine", "author.py"), encoding="utf-8").read(), "author.py", "exec"))
UNITS.update({"m": "Medication math", "i": "IPV & trauma-informed care", "k": "Contraception & abortion care",
              "f": "Infertility & genetics", "s": "Sexuality, anatomy & communication", "n": "Inclusive & special populations",
              "a": "Adolescent pregnancy", "l": "Pregnancy loss & bereavement", "p": "Prenatal & antepartum assessment",
              "o": "Postpartum care & education", "z": "Perimenopause & menopause", "x": "STI screening & teaching",
              "w": "Women's health screening", "r": "Reproductive health conditions"})
for _part in ("qbank-1.py", "qbank-2.py", "qbank-3.py"):
    exec(compile(open(os.path.join(_here, _part), encoding="utf-8").read(), _part, "exec"))
