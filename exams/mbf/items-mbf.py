# NUR Maternal-Newborn FINAL - question bank. Combines the Unit 3 and Unit 4 drill banks (topics and concept ids remapped)
# with new Unit 1-2 questions and the 200-question practice quiz. Uses engine/author.py.
# IDs follow file order and saved progress is keyed to them: add NEW questions only at the END of the last part file.
import os, runpy
_here = os.path.dirname(os.path.abspath(__file__))
exec(compile(open(os.path.join(_here, "..", "..", "engine", "author.py"), encoding="utf-8").read(), "author.py", "exec"))
_T3 = {"Antepartum care": "Antepartum care", "Intrapartum care": "Intrapartum care", "High-risk OB": "High-risk OB"}
_T4 = {"Medication math": "High-risk OB", "IPV & trauma-informed care": "Women's health", "Contraception & abortion care": "Sexuality & family planning",
       "Infertility & genetics": "Special populations", "Sexuality, anatomy & communication": "Sexuality & family planning",
       "Inclusive & special populations": "Special populations", "Adolescent pregnancy": "Special populations", "Pregnancy loss & bereavement": "Special populations",
       "Prenatal & antepartum assessment": "Antepartum care", "Postpartum care & education": "Postpartum care", "Perimenopause & menopause": "Women's health",
       "STI screening & teaching": "Women's health", "Women's health screening": "Women's health", "Reproductive health conditions": "Women's health"}
UNITS.update({"c": "Contemporary MN nursing", "n": "Newborn care", "o": "Postpartum care", "t": "Maternal & newborn nutrition", "b": "Breastfeeding",
              "g": "Pregnancy changes", "d": "Fetal development", "e": "Fetal monitoring", "f": "Feto-pelvic relationships", "y": "Women's health",
              "3a": "Antepartum care", "3i": "Intrapartum care", "3h": "High-risk OB"})
_P4MAP = {"m": "High-risk OB", "i": "Women's health", "k": "Sexuality & family planning", "f": "Special populations", "s": "Sexuality & family planning",
          "n": "Special populations", "a": "Special populations", "l": "Special populations", "p": "Antepartum care", "o": "Postpartum care",
          "z": "Women's health", "x": "Women's health", "w": "Women's health", "r": "Women's health"}
UNITS.update({"4" + k: v for k, v in _P4MAP.items()})


def _merge(path, topic_map, prefix):
    d = runpy.run_path(path)
    for it in d["ITEMS"]:
        ITEMS.append((topic_map[it[0]],) + tuple(it[1:]))
    for name, dest in (("EXPLAIN", EXPLAIN), ("MISC", MISC), ("ROW_STEMS", ROW_STEMS), ("NUMERIC", NUMERIC), ("KEYWORDS", KEYWORDS)):
        dest.update(d.get(name, {}))
    LAST_PASS.extend(d.get("LAST_PASS", []))
    for cid, qs in d["CMAP"].items():
        CMAP.setdefault(prefix + cid, []).extend(qs)


_merge(os.path.join(_here, "..", "mn3", "items-mn3.py"), _T3, "3")
_merge(os.path.join(_here, "..", "mb4", "items-mb4.py"), _T4, "4")
for _part in ("qbank-u12.py", "qbank-quiz.py"):
    exec(compile(open(os.path.join(_here, _part), encoding="utf-8").read(), _part, "exec"))
