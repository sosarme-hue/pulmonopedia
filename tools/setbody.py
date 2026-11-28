# Uso: python3 setbody.py archivo.md < cuerpo  (opcional: REL="..." en el entorno para cambiar rel:)
import sys, os, re
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
m = re.match(r"(---\n.*?\n---\n)", s, re.S); fm = m.group(1)
if os.environ.get("REL"): fm = re.sub(r"^rel: .*$", "rel: " + os.environ["REL"], fm, flags=re.M)
open(p, "w", encoding="utf-8").write(fm + sys.stdin.read().lstrip("\n"))
print(p, len((fm + "").split()), "ok")
