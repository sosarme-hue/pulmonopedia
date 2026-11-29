"""Añade los exámenes tipo test a dist/ después de build.py (Alex, 29-11-2026).
5 preguntas gratuitas en /examenes/ y /en/exams/; el banco completo de 200 está en medpedia.net.
Lo llama build.py al final. Idempotente."""
import json, os, shutil, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EX = os.path.join(ROOT, "examenes")

ST = ('<section class="wrap section" id="%s" style="padding-bottom:0"><div class="dark2" style="padding:clamp(22px,4vw,36px);border-radius:18px;display:flex;flex-wrap:wrap;gap:18px 32px;align-items:center;justify-content:space-between"><div style="flex:1 1 420px"><span class="eyebrow" style="color:var(--gold)">%s</span><h2>%s</h2><p>%s</p></div><div class="actions" style="margin:0"><a class="btn primary" style="background:var(--gold);border-color:var(--gold);color:#fff" href="%s">%s</a><a class="btn" href="https://medpedia.net/">%s</a></div></div></section>\n')
HOME = {"index.html": ST % ("examenes", "Nuevo · Para estudiantes y profesionales", "Exámenes tipo test de neumología", "5 preguntas gratuitas de muestra, con cuatro respuestas y explicación, y un enlace a la ficha para repasar cada fallo. El examen completo de neumología (200 preguntas en diez bloques, con el resultado en tu correo) está disponible con la suscripción anual a <a href=\"https://medpedia.net/\" style=\"color:inherit;font-weight:700\">Medpedia</a> (45 €/año, todas las especialidades).", "./examenes/", "Hacer el examen de muestra →", "Suscribirse en Medpedia"),
        "en/index.html": ST % ("exams", "New · For students and professionals", "Respiratory medicine multiple-choice exams", "5 free sample questions with four answers and an explanation, plus a link to the article to review each mistake. The full respiratory medicine exam (200 questions across ten topics, with your result by email) comes with the annual <a href=\"https://medpedia.net/\" style=\"color:inherit;font-weight:700\">Medpedia</a> subscription (€45/year, all specialties).", "./exams/", "Take the sample exam →", "Subscribe on Medpedia")}
SEARCH = {"es": [{"t": "Exámenes tipo test de neumología", "d": "5 preguntas gratuitas de muestra con cuatro respuestas y explicación. El examen completo de 200 preguntas, en Medpedia.", "u": "examenes/", "k": "Exámenes", "n": "examen test MIR EIR preguntas estudiantes profesionales"}, {"t": "Banco de preguntas de neumología", "d": "Las preguntas gratuitas con soluciones y explicaciones.", "u": "examenes/banco/", "k": "Exámenes", "n": "preguntas test soluciones"}],
          "en": [{"t": "Respiratory medicine multiple-choice exams", "d": "5 free sample questions with four answers and an explanation. The full 200-question exam is on Medpedia.", "u": "exams/", "k": "Exams", "n": "exam test MCQ questions students professionals"}, {"t": "Respiratory medicine question bank", "d": "The free questions with answers and explanations.", "u": "exams/question-bank/", "k": "Exams", "n": "questions test answers"}]}

def run(out):
    os.makedirs(os.path.join(out, "assets"), exist_ok=True)
    for f in ("examenes.js", "examenes.css"):
        shutil.copy(os.path.join(EX, f), os.path.join(out, "assets", f))
    c = json.load(open(os.path.join(EX, "config.json"), encoding="utf-8"))
    c["site"], c["questions"] = os.path.abspath(out), os.path.join(EX, "preguntas")
    cfg = os.path.join(EX, ".config-run.json"); json.dump(c, open(cfg, "w", encoding="utf-8"), ensure_ascii=False)
    subprocess.run([sys.executable, os.path.join(EX, "build_examenes.py"), cfg], check=True)
    subprocess.run([sys.executable, os.path.join(EX, "patch_site.py"), os.path.abspath(out)], check=True)
    os.remove(cfg)
    for f, a, b in [("quiz/index.html", "más de 200 preguntas con cuatro respuestas y explicación.", "5 preguntas gratuitas de muestra; el examen completo de 200 preguntas está en <a href=\"https://medpedia.net/\">Medpedia</a>."),
                    ("en/quiz/index.html", "over 200 questions with four answers and an explanation.", "5 free sample questions; the full 200-question exam is on <a href=\"https://medpedia.net/\">Medpedia</a>.")]:
        p = os.path.join(out, f); s = open(p, encoding="utf-8").read(); open(p, "w", encoding="utf-8").write(s.replace(a, b))
    for f, block in HOME.items():
        p = os.path.join(out, f); s = open(p, encoding="utf-8").read()
        if 'id="exam' not in s:
            i = s.index('class="wrap hero"'); j = s.index("</section>", i) + len("</section>\n")
            open(p, "w", encoding="utf-8").write(s[:j] + block + s[j:])
    for lang, items in SEARCH.items():
        p = os.path.join(out, "assets", "search-%s.json" % lang); d = json.load(open(p, encoding="utf-8"))
        if not any(x.get("u") == items[0]["u"] for x in d): d += items
        json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False)
    sm = os.path.join(out, "sitemap.xml"); s = open(sm).read()
    site = c["domain"].rstrip("/") + "/"
    add = "".join("<url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n" % (site, u, c["date"]) for u in ("examenes/", "examenes/banco/", "en/exams/", "en/exams/question-bank/") if "<loc>%s%s</loc>" % (site, u) not in s)
    open(sm, "w").write(s.replace("</urlset>", add + "</urlset>"))
    print("exámenes añadidos")

if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "dist"))
