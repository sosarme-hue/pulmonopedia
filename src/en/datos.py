# Pulmonopedia data (EN): history, glossary, quiz and sources. Internal paths are written in Spanish and converted at build time.
import os as _os, runpy as _runpy
HISTORIA, HISTORIA_PORTADA, HISTORIA_FUENTES, GLOSARIO, GLOS_LINKS, QUIZ_TEMAS, QUIZ, FUENTES, LIBROS, GLOS_ES = [], [], [], [], {}, {}, [], [], [], {}
_d = _os.path.dirname(_os.path.abspath(__file__))
for _f in ("datos_historia.py", "datos_glosario.py", "quiz.py"):
    _fp = _os.path.join(_d, _f)
    if _os.path.exists(_fp):
        globals().update({k: v for k, v in _runpy.run_path(_fp).items() if k.isupper()})
_es = _os.path.join(_d, "..", "es", "datos_glosario.py")
if GLOS_ES and _os.path.exists(_es):
    _esl = _runpy.run_path(_es).get("GLOS_LINKS", {})
    GLOS_LINKS = {en: _esl[es] for en, es in GLOS_ES.items() if es in _esl}
