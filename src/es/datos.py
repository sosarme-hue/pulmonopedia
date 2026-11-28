# Datos de Pulmonopedia (ES): historia, glosario, quiz y fuentes. Se reparten en tres archivos para poder editarlos por separado.
import os as _os, runpy as _runpy
HISTORIA, HISTORIA_PORTADA, HISTORIA_FUENTES, GLOSARIO, GLOS_LINKS, QUIZ_TEMAS, QUIZ, FUENTES, LIBROS = [], [], [], [], {}, {}, [], [], []
_d = _os.path.dirname(_os.path.abspath(__file__))
for _f in ("datos_historia.py", "datos_glosario.py", "datos_quiz.py"):
    _fp = _os.path.join(_d, _f)
    if _os.path.exists(_fp):
        globals().update({k: v for k, v in _runpy.run_path(_fp).items() if k.isupper()})
