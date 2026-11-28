"""Páginas especiales: portada, historia, glosario, quiz, blog, fuentes, proyecto y 404."""
import html, json, os, re, runpy, unicodedata
from email.utils import format_datetime
from datetime import datetime, timezone

esc = html.escape


def slugify(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


L = {
    "es": dict(hist="historia", glos="glosario", fuentes="fuentes",
               eyebrow="Historia, conocimiento y salud", h1="Comprender los pulmones. <em>Respirar mejor.</em>",
               lead="Una enciclopedia para explorar el aparato respiratorio: sus enfermedades, la espirometría y las demás pruebas explicadas a fondo, las guías de actuación vigentes, los fármacos, las novedades de la investigación y la historia de quienes aprendieron a escuchar el pecho. Con fuentes en cada página.",
               note="1816: René Laennec enrolló unas hojas de papel para escuchar el pecho de una paciente sin apoyar la oreja. Así nació el estetoscopio, y con él la neumología moderna.",
               ph="Busca una enfermedad, una prueba, un inhalador…", btn="Buscar", qtry="Prueba con:", qchips=["asma", "EPOC", "espirometría", "neumonía", "apnea del sueño"],
               trust=["Enfermedades", "Espirometría", "Guías de actuación", "Novedades", "Con fuentes · Escrita por un médico · Gratuita"],
               core_e="El núcleo de Pulmonopedia", core_h="Enfermedades. Diagnóstico. Tratamiento.", core_p="Tres vías conectadas: comprender qué le ocurre al pulmón, saber cómo se estudia y conocer las opciones de tratamiento.",
               doors_e="Tres formas de entrar", doors_h="¿Qué necesitas hoy?",
               doors=[("Quiero entender un diagnóstico", "Enfermedades de la A a la Z", "enfermedades/", [("enfermedades/asma/", "Asma"), ("enfermedades/epoc/", "EPOC"), ("enfermedades/neumonia-adquirida-en-la-comunidad/", "Neumonía"), ("enfermedades/apnea-obstructiva-del-sueno/", "Apnea del sueño"), ("enfermedades/", "Ver todas →")]),
                      ("Me han hecho una espirometría", "Entender el informe", "diagnostico/", [("diagnostico/espirometria/", "Qué es la espirometría"), ("diagnostico/como-interpretar-una-espirometria/", "Cómo interpretarla"), ("diagnostico/prueba-broncodilatadora/", "Prueba broncodilatadora"), ("valores-normales/valores-de-referencia-de-la-espirometria/", "Valores de referencia"), ("diagnostico/", "Todas las pruebas →")]),
                      ("¿Cómo se trata?", "Guías de actuación", "guias-de-actuacion/", [("guias-de-actuacion/asma-en-el-adulto/", "Asma"), ("guias-de-actuacion/epoc-estable/", "EPOC estable"), ("guias-de-actuacion/neumonia-adquirida-en-la-comunidad/", "Neumonía"), ("guias-de-actuacion/crisis-de-asma/", "Crisis de asma"), ("guias-de-actuacion/", "Todas las guías →")])],
               bone_e="La prueba clave", bone_h="Un soplo<br>lo cuenta todo.", bone_p="La espirometría mide cuánto aire cabe en los pulmones y a qué velocidad sale. Es sencilla, barata y sin riesgo, y sin ella no se puede diagnosticar ni la EPOC ni, casi siempre, el asma. Te explicamos cómo prepararte, cómo se hace y cómo leer cada número del informe.", bone_btn="Todo sobre la espirometría",
               bone_link="diagnostico/espirometria/",
               bone_h2="Espirometría y función pulmonar", bone_p2="De la preparación a la interpretación: FEV1, FVC, cociente, LIN, z-score y el resto de pruebas de función pulmonar.",
               bone_sec="diagnostico", bone_keys=["como-interpretar-una-espirometria", "prueba-broncodilatadora", "curva-flujo-volumen"],
               bone_extra=[("diagnostico/capacidad-de-difusion-dlco/", "DLCO"), ("diagnostico/fraccion-exhalada-de-oxido-nitrico/", "FeNO"), ("diagnostico/volumenes-pulmonares-y-pletismografia/", "Pletismografía"), ("valores-normales/valores-de-referencia-de-la-espirometria/", "Valores de referencia")],
               res_h="Un número no es<br>un diagnóstico.", res_p="Una saturación del 93 % puede ser normal en una persona con EPOC y preocupante en un joven sano; un FEV1 del 80 % puede ser normal o no según la edad y la talla; un nódulo en la TC casi nunca es cáncer. Por eso explicamos cada valor con su contexto.", res_btn="Valores normales", res_link="valores-normales/",
               fam_e="Señales de alarma", fam_h="Cuándo no hay que esperar", fam_p="Una falta de aire intensa o que empeora deprisa, no poder decir una frase seguida, labios o uñas morados, dolor en el pecho al respirar, tos con mucha sangre, o una crisis de asma que no mejora con el inhalador de rescate. Son urgencias. Llama al 112.", fam_btn="Síntomas respiratorios de alarma", fam_link="preguntas-frecuentes/sintomas-respiratorios-de-alarma/",
               map_e="Áreas principales", map_h="Seis puertas a la neumología",
               hist_e="Una historia que se respira", hist_h="Del estetoscopio a los biológicos", hist_btn="Ver la historia completa →",
               blog_e="Blog", blog_h="Últimos artículos", blog_btn="Todas las entradas →",
               rec_e="Aprender y recordar", rec_h="Para repasar y jugar",
               rec=[("glosario/", "Glosario", "Las palabras de un informe de neumología o de una espirometría, explicadas en una o dos frases."), ("quiz/", "Quiz", "Diez preguntas al día, por tema, con la explicación de cada respuesta."), ("preguntas-frecuentes/", "Preguntas frecuentes", "Respuestas breves sobre tos, flemas, saturación, inhaladores, ronquidos, vapeo y viajes en avión.")],
               sci_e="Novedades y avances científicos", sci_h="La investigación, con perspectiva", sci_p="Lo nuevo, explicado en nuestra sección de novedades, y enlaces a las fuentes originales. Un estudio o un registro no demuestran por sí solos un beneficio clínico.",
               sci=[("Qué se está publicando", "Publicaciones recientes de neumología. Distingue ensayos, estudios observacionales, revisiones y editoriales.", "https://pubmed.ncbi.nlm.nih.gov/?term=respiratory+tract+diseases&sort=date", "PubMed"),
                    ("Tratamientos en evaluación", "Revisa fase, población, comparador, resultados y estado de los ensayos antes de hablar de un avance.", "https://clinicaltrials.gov/search?cond=Lung%20Diseases", "ClinicalTrials.gov"),
                    ("Guías y normativas", "Las normativas de la Sociedad Española de Neumología y Cirugía Torácica: comprueba ámbito, fecha y población.", "https://www.separ.es/", "SEPAR")],
               consult="Consultar", fuentes_btn="Todas las fuentes →",
               fuentes_title="Fuentes y biblioteca respiratoria", fuentes_desc="Recursos institucionales, sociedades científicas, guías, agencias del medicamento, bases de datos, historia y asociaciones de pacientes donde ampliar y contrastar lo que lees.",
               src_note="Las bases de datos localizan la evidencia, pero no son evidencia por sí mismas. Una fuente fiable no sustituye a tu equipo médico: si un síntoma, un resultado o una noticia te preocupa, coméntalo en tu centro de salud.",
               libros_h="Biblioteca de referencia", libros_p="Manuales y obras de consulta en los que nos apoyamos para escribir y revisar los contenidos.",
               who_t="Quién está detrás", who_h="Creada por un médico de familia",
               who_p="Alejandro Rosàs, médico de familia con <b>más de 38 años de experiencia en atención primaria</b> y especialista en Medicina Preventiva y Salud Pública. Colegiado en Barcelona, n.º 28574.",
               who_btn="Conocer al autor", ed_t="Neumología con contexto", ed_h="Sin milagros ni alarmismo",
               ed_p="Ni jarabes que «limpian los pulmones», ni miedo a los corticoides inhalados, ni el vapeo como solución mágica. Explicamos la evidencia, sus límites y cuándo consultar.", ed_btn="Nuestro enfoque editorial",
               hist_title="Historia de la neumología", hist_desc="Una línea de tiempo de la neumología, de Hipócrates y Galeno al estetoscopio de Laennec, el bacilo de Koch, los rayos X, el espirómetro, la estreptomicina, la ventilación mecánica, el trasplante pulmonar y los biológicos.",
               glos_title="Glosario de neumología", quiz_title="¿Cuánto sabes de los pulmones?", blog_title="Blog de Pulmonopedia",
               blog_desc="Historias, novedades y explicaciones de noticias sobre los pulmones y las enfermedades respiratorias, sin tecnicismos.",
               photo_alt="Retrato de René Laennec, el médico bretón que inventó el estetoscopio en 1816", photo_t="René Laennec",
               photo_c='René Laennec (1781-1826), inventor del estetoscopio. Retrato de autor desconocido, publicado por Fielding H. Garrison en 1914. Dominio público, vía <a href="@@PAGE@@" rel="noopener">Wikimedia Commons</a>. <a href="blog/laennec-la-imagen-de-la-portada/">La historia de la portada</a>',
               q_daily="Quiz diario", q_all="Todas", p404="Página no encontrada", p404d="La página que buscas no existe o ha cambiado de dirección.", back="Volver a la portada",
               pause="Pausar fotos", play="Reanudar fotos", photo_badge="1781–1826", photo_link="blog/laennec-la-imagen-de-la-portada/",
               glos_desc="{n} términos de neumología explicados de forma breve y clara, del acropaquias al volumen residual."),
    "en": dict(hist="history", glos="glossary", fuentes="sources",
               eyebrow="History, knowledge and health", h1="Understand the lungs. <em>Breathe better.</em>",
               lead="An encyclopedia to explore the respiratory system: its diseases, spirometry and other lung tests explained in depth, current treatment guides, medicines, research news and the history of those who learned to listen to the chest. With sources on every page.",
               note="1816: René Laennec rolled up a few sheets of paper to listen to a patient's chest without putting his ear to it. The stethoscope was born, and with it modern respiratory medicine.",
               photo_alt="Portrait of René Laennec, the Breton physician who invented the stethoscope in 1816", photo_t="René Laennec",
               photo_c='René Laennec (1781-1826), inventor of the stethoscope. Portrait by an unknown artist, published by Fielding H. Garrison in 1914. Public domain, via <a href="@@PAGE@@" rel="noopener">Wikimedia Commons</a>.',
               who_t="About", who_h="Created by a family doctor",
               who_p="Alejandro Rosàs, a family physician with <b>over 38 years in primary care</b> and a specialist in Preventive Medicine and Public Health. Licensed in Barcelona, no. 28574.",
               ph="Search a condition, a test, an inhaler…", btn="Search", qtry="Try:", qchips=["asthma", "COPD", "spirometry", "pneumonia", "sleep apnoea"],
               trust=["Conditions", "Spirometry", "Treatment guides", "Advances", "With sources · Written by a doctor · Free"],
               core_e="The core of Pulmonopedia", core_h="Conditions. Diagnosis. Treatment.", core_p="Three connected paths: understand what is happening to the lungs, learn how they are tested and know the treatment options.",
               doors_e="Three ways in", doors_h="What do you need today?",
               doors=[("I want to understand a diagnosis", "Conditions from A to Z", "enfermedades/", [("enfermedades/asma/", "Asthma"), ("enfermedades/epoc/", "COPD"), ("enfermedades/neumonia-adquirida-en-la-comunidad/", "Pneumonia"), ("enfermedades/apnea-obstructiva-del-sueno/", "Sleep apnoea"), ("enfermedades/", "See all →")]),
                      ("I have had a spirometry test", "Understanding the report", "diagnostico/", [("diagnostico/espirometria/", "What spirometry is"), ("diagnostico/como-interpretar-una-espirometria/", "How to read it"), ("diagnostico/prueba-broncodilatadora/", "Bronchodilator test"), ("valores-normales/valores-de-referencia-de-la-espirometria/", "Reference values"), ("diagnostico/", "All tests →")]),
                      ("How is it treated?", "Treatment guides", "guias-de-actuacion/", [("guias-de-actuacion/asma-en-el-adulto/", "Asthma"), ("guias-de-actuacion/epoc-estable/", "Stable COPD"), ("guias-de-actuacion/neumonia-adquirida-en-la-comunidad/", "Pneumonia"), ("guias-de-actuacion/crisis-de-asma/", "Asthma attacks"), ("guias-de-actuacion/", "All guides →")])],
               bone_e="The key test", bone_h="One breath<br>tells the story.", bone_p="Spirometry measures how much air your lungs hold and how fast it comes out. It is simple, cheap and safe, and without it neither COPD nor, in most cases, asthma can be diagnosed. We explain how to prepare, how it is done and how to read every number in the report.", bone_btn="All about spirometry",
               bone_link="diagnostico/espirometria/",
               bone_h2="Spirometry and lung function", bone_p2="From preparation to interpretation: FEV1, FVC, ratio, LLN, z-scores and the other lung function tests.",
               bone_sec="diagnostico", bone_keys=["como-interpretar-una-espirometria", "prueba-broncodilatadora", "curva-flujo-volumen"],
               bone_names={"como-interpretar-una-espirometria": "How to read spirometry", "prueba-broncodilatadora": "Bronchodilator test", "curva-flujo-volumen": "Flow-volume loop"},
               bone_extra=[("diagnostico/capacidad-de-difusion-dlco/", "DLCO"), ("diagnostico/fraccion-exhalada-de-oxido-nitrico/", "FeNO"), ("diagnostico/volumenes-pulmonares-y-pletismografia/", "Plethysmography"), ("valores-normales/valores-de-referencia-de-la-espirometria/", "Reference values")],
               res_h="A number is not<br>a diagnosis.", res_p="An oxygen saturation of 93% can be normal for someone with COPD and worrying in a healthy young person; an FEV1 of 80% may or may not be normal depending on age and height; a nodule on CT is almost never cancer. That is why we explain each value in context.", res_btn="Normal values", res_link="valores-normales/",
               fam_e="Warning signs", fam_h="When not to wait", fam_p="Severe or rapidly worsening breathlessness, being unable to finish a sentence, blue lips or nails, chest pain on breathing, coughing up a lot of blood, or an asthma attack that does not improve with the reliever inhaler. These are emergencies. Call 112 (or your local emergency number).", fam_btn="Breathing warning signs", fam_link="preguntas-frecuentes/sintomas-respiratorios-de-alarma/",
               hist_e="A history you can breathe", hist_h="From the stethoscope to biologics", hist_btn="Full timeline →",
               blog_e="Blog", blog_h="Latest posts", blog_btn="All posts →",
               rec_e="Learn and remember", rec_h="Review and play",
               rec=[("glosario/", "Glossary", "The words in a respiratory report or a spirometry test, explained in one or two sentences."), ("quiz/", "Quiz", "Ten questions a day, by topic, with an explanation for each answer."), ("preguntas-frecuentes/", "FAQ", "Short answers about cough, phlegm, oxygen saturation, inhalers, snoring, vaping and flying.")],
               sci_e="Research and news", sci_h="Research, in perspective", sci_p="What is new, explained in our advances section, and links to the original sources. A study or a registry does not prove a clinical benefit on its own.",
               sci=[("What is being published", "Recent respiratory medicine publications. Tell trials, observational studies, reviews and editorials apart.", "https://pubmed.ncbi.nlm.nih.gov/?term=respiratory+tract+diseases&sort=date", "PubMed"),
                    ("Treatments under evaluation", "Check the phase, population, comparator, results and status of trials before calling it a breakthrough.", "https://clinicaltrials.gov/search?cond=Lung%20Diseases", "ClinicalTrials.gov"),
                    ("Guidelines", "European Respiratory Society guidelines and statements: check scope, date and population.", "https://www.ersnet.org/guidelines/", "ERS · Guidelines")],
               consult="See", fuentes_btn="All sources →",
               ed_t="Respiratory medicine in context", ed_h="No miracles, no alarmism", ed_p="No syrups that «clean your lungs», no fear of inhaled steroids, no vaping as a magic fix. We explain the evidence, its limits and when to see a doctor.", ed_btn="Our editorial approach",
               eras=[("1816", "René Laennec", "The stethoscope lets doctors listen to the lungs and describe their diseases."),
                     ("1846", "John Hutchinson", "His spirometer measures vital capacity for the first time in thousands of people."),
                     ("1882", "Robert Koch", "He discovers the tubercle bacillus, the cause of tuberculosis."),
                     ("1952", "Bjørn Ibsen", "During the Copenhagen polio epidemic, positive-pressure ventilation is born, and with it intensive care.")],
               w={"fichas": "articles", "art": "articles", "chips": [("historia", "History"), ("glosario", "Glossary"), ("fuentes", "Sources")], "all": "All topics", "more": "More topics:", "rec": "Resource", "open": "Open", "in_es": " · in Spanish"},
               title="Pulmonopedia · An encyclopedia of respiratory medicine: the lungs and their diseases",
               who_btn="About the author", map_e="A map of respiratory medicine", map_h="Six doors into respiratory medicine", map_p="Eleven sections, from the basics to the newest treatments.",
               p404="Page not found", p404d="The page you are looking for does not exist or has moved.", back="Back to the home page", photo_badge="1781–1826", photo_link="blog/laennec-la-imagen-de-la-portada/",
               hist_title="History of respiratory medicine", hist_desc="A timeline of respiratory medicine, from Hippocrates and Galen to Laennec's stethoscope, Koch's bacillus, X-rays, the spirometer, streptomycin, mechanical ventilation, lung transplantation and biologics.",
               glos_title="Respiratory medicine glossary", glos_desc="{n} respiratory terms explained briefly and clearly, from acidosis to wheeze.",
               quiz_title="How much do you know about the lungs?", blog_title="Pulmonopedia blog",
               blog_desc="Stories, news and plain-language explanations about the lungs and respiratory diseases.",
               fuentes_title="Sources and respiratory library", fuentes_desc="Institutional resources, scientific societies, current guidelines, medicines agencies, databases, history and patient organisations where you can read more and check what you read.",
               src_note="Databases help you find the evidence, but they are not evidence in themselves. A reliable source does not replace your healthcare team: if a symptom, a result or a news story worries you, talk to your doctor.",
               libros_h="Reference library", libros_p="Textbooks and reference works we rely on to write and review our content.",
               q_daily="Daily quiz", q_all="All"),
}


def build(lang, g, allsec, search):
    T, page, write, md, prefix, SECTIONS, SRC, TODAY, MAIL, SITE = (g[k] for k in ("T", "page", "write", "md", "prefix", "SECTIONS", "SRC", "TODAY", "MAIL", "SITE"))
    fdate, has_img, isrc, credit, card_img = g["fdate"], g["has_img"], g["isrc"], g["credit"], g["card_img"]
    l = L[lang]
    t = T[lang]
    lp = "en/" if lang == "en" else ""
    if not os.path.exists(os.path.join(SRC, lang, "datos.py")):
        return build_lite(lang, g, search)
    data = runpy.run_path(os.path.join(SRC, lang, "datos.py"))

    # ---------- blog ----------
    posts = []
    bdir = os.path.join(SRC, lang, "blog")
    for fn in sorted(os.listdir(bdir), reverse=True):
        if fn.endswith(".md"):
            meta, body = g["read_md"](os.path.join(bdir, fn))
            meta["slug"] = fn[11:-3]
            meta["date"] = fn[:10]
            if lang == "en":
                body = re.sub(r"\]\(\.\./([a-z0-9-]+)/", lambda m: "](../" + g["PAIR"].get(f"blog/{m.group(1)}/", f"blog/{m.group(1)}/")[5:], g["to_en"](body))
            meta["body"] = body
            posts.append(meta)
    for p in posts:
        path = f"{lp}blog/{p['slug']}/"
        r = prefix(path)
        h = g["glos_link"](md(p["body"], lang), lang, r + lp).replace("@@R@@", r)
        hero = g["figure"](p["img"], p.get("img_alt", p["title"]), p.get("img_pie", ""), lang, "fig hero").replace("@@R@@", r) if p.get("img") else ""
        crumbs = f'<nav class="crumbs" aria-label="breadcrumb"><a href="../../">{t["home"]}</a> › <a href="../">Blog</a></nav>'
        others = "".join(f'<li><a href="../{o["slug"]}/">{esc(o["title"])}</a></li>' for o in posts if o is not p)
        out = f"""<header class="phead wrap">{crumbs}<span class="eyebrow">Blog · <time datetime="{p['date']}">{fdate(p['date'], lang)}</time></span><h1>{esc(p['title'])}</h1><p class="lead">{esc(p['desc'])}</p><p class="byline"><a href="../../{g['PROJECT'][lang][0][0]}/">{t['by']}</a></p></header>
<div class="wrap article"><article class="prose">{hero}{h}<p class="meta">{t['err']} <a href="mailto:{MAIL}">{MAIL}</a></p></article>
<aside class="aside"><div class="box"><h4>{t['posts']}</h4><ul>{others}</ul><p style="margin:10px 0 0"><a href="../">{t['allposts']} →</a></p></div></aside></div>"""
        write(path, page(lang, path, p["title"], p["desc"], out, ldtype="BlogPosting", og_type="article", og_img=p.get("img"),
                         extra_ld={"headline": p["title"], "datePublished": p["date"], "author": {"@type": "Person", "name": "Alejandro Rosàs"}}))
        search.append({"t": p["title"], "d": p["desc"], "u": path[len(lp):], "k": "Blog", "n": g["strip_tags"](h)[:400]})
    path = f"{lp}blog/"
    r = prefix(path)
    cards = "".join(f'<a class="card post" href="./{p["slug"]}/">{card_img(p.get("img"), r)}<span class="tag"><time datetime="{p["date"]}">{fdate(p["date"], lang)}</time></span><h3>{esc(p["title"])}</h3><p>{esc(p["desc"])}</p><span class="more">{t["read"]}</span></a>' for p in posts)
    write(path, page(lang, path, l["blog_title"], l["blog_desc"], f'<header class="phead wrap"><span class="eyebrow">Blog</span><h1>{l["blog_title"]}</h1><p class="lead">{l["blog_desc"]}</p><p><a href="./feed.xml">RSS</a></p></header><section class="wrap section" style="padding-top:0"><div class="grid">{cards}</div></section>', ldtype="Blog"))
    items = "".join(f"<item><title>{esc(p['title'])}</title><link>{SITE}{lp}blog/{p['slug']}/</link><guid>{SITE}{lp}blog/{p['slug']}/</guid><pubDate>{format_datetime(datetime.strptime(p['date'], '%Y-%m-%d').replace(hour=8, tzinfo=timezone.utc))}</pubDate><description>{esc(p['desc'])}</description></item>" for p in posts)
    write(f"{lp}blog/feed.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Pulmonopedia</title><link>{SITE}{lp}</link><description>{esc(l["blog_desc"])}</description><language>{lang}</language>{items}</channel></rss>\n')

    # ---------- historia ----------
    tl = data["HISTORIA"]
    path = f"{lp}{l['hist']}/"
    r = prefix(path)

    def _yr(y):
        m = re.search(r"\d{2,4}", y.replace(".", ""))
        n = int(m.group()) if m else 0
        return -n if "a. C." in y else n
    EN = lang == "en"
    if EN:
        tl = [tuple(g["to_en"](v) if isinstance(v, str) and i in (2, 3) else v for i, v in enumerate(x)) for x in tl]
    eras = [("all", "All"), ("e1", "Before 1900"), ("e2", "1900-1949"), ("e3", "1950-1999"), ("e4", "2000-today")] if EN else [("all", "Todo"), ("e1", "Antes de 1900"), ("e2", "1900-1949"), ("e3", "1950-1999"), ("e4", "2000-hoy")]

    def _era(y):
        n = _yr(y)
        return "e1" if n < 1900 else "e2" if n < 1950 else "e3" if n < 2000 else "e4"

    def _thumb(x):
        fn = x[4] if len(x) > 4 else None
        if not fn or not has_img(fn):
            return ""
        return (f'<figure class="tlimg"><img src="{isrc(fn, r)}" alt="{esc(x[1])}" loading="lazy" decoding="async"><figcaption>{credit(fn, lang)}</figcaption></figure>')
    lis = "".join(f'<li id="h{i}" data-era="{_era(x[0])}">{_thumb(x)}<span class="y">{esc(x[0])}</span><h3>{esc(x[1])}</h3><p class="sum">{x[2]}</p>' + (f'<details class="det"><summary>{"Read more" if EN else "Leer más"}</summary><p>{x[3]}</p></details>' if len(x) > 3 and x[3] else '') + '</li>' for i, x in enumerate(tl))
    dots = ""
    for i, x in enumerate(tl):
        n = _yr(x[0]); pos = 0 if n < 1800 else (n - 1800) / (2030 - 1800) * 100
        dots += f'<a class="tdot {_era(x[0])}" href="#h{i}" style="left:{pos:.1f}%" title="{esc(x[0])}: {esc(x[1])}"><span class="sr">{esc(x[0])}: {esc(x[1])}</span></a>'
    ticks = "".join(f'<span class="tick" style="left:{(y - 1800) / 230 * 100:.1f}%">{y}</span>' for y in (1800, 1850, 1900, 1950, 2000))
    chips = "".join(f'<button type="button" class="chip{" on" if k == "all" else ""}" data-era="{k}">{esc(v)}</button>' for k, v in eras)
    refs = "".join(f"<li>{x}</li>" for x in data["HISTORIA_FUENTES"])
    js = """<script>(function(){var c=document.querySelectorAll('.tlchips .chip'),li=document.querySelectorAll('ol.tl>li');c.forEach(function(b){b.addEventListener('click',function(){var e=b.getAttribute('data-era');c.forEach(function(x){x.classList.toggle('on',x===b)});li.forEach(function(l){l.style.display=(e==='all'||l.getAttribute('data-era')===e)?'':'none'})})});document.querySelectorAll('.tdot').forEach(function(d){d.addEventListener('click',function(){c[0].click();var t=document.querySelector(d.getAttribute('href'));if(t){var x=t.querySelector('details');if(x)x.open=true}})})})();</script>"""
    out = f"""<header class="phead wrap"><span class="eyebrow">{l['hist_e']}</span><h1>{l['hist_title']}</h1><p class="lead">{l['hist_desc']}</p></header>
<div class="wrap narrow"><div class="tlbar" aria-label="{"Visual timeline" if EN else "Cronología visual"}"><div class="track">{dots}</div><div class="ticks">{ticks}</div></div><p class="meta">{"Tap a dot to jump to a milestone, or filter by period." if EN else "Toca un punto para ir al hito, o filtra por época."}</p><div class="tlchips">{chips}</div></div>
<div class="wrap narrow prose"><ol class="tl">{lis}</ol><h2>{t['refs']}</h2><ol class="refs">{refs}</ol><p class="meta">{t['by']} · {t['upd']}: {fdate(TODAY, lang)}</p></div>{js}"""
    write(path, page(lang, path, l["hist_title"], l["hist_desc"], out, ldtype="Article", extra_ld={"headline": l["hist_title"]}))
    search.append({"t": l["hist_title"], "d": l["hist_desc"], "u": path[len(lp):], "k": l["hist_e"], "n": " ".join(x[1] for x in tl)})

    # ---------- glosario ----------
    gl = sorted(data["GLOSARIO"], key=lambda x: slugify(x[0]))
    path = f"{lp}{l['glos']}/"
    letters, blocks, cur = [], "", None
    gll = data.get("GLOS_LINKS", {})
    for term, d in gl:
        L0 = slugify(term)[0].upper()
        if L0 != cur:
            if cur:
                blocks += "</dl>"
            cur = L0
            letters.append(L0)
            blocks += f'<h2 id="{L0}">{L0}</h2><dl class="gl-list">'
        if term in gll:
            d = d + (f' <a href="{g["to_en"]("../" + gll[term])}">Read more</a>.' if EN else f' <a href="../{gll[term]}">Leer más</a>.')
        blocks += f'<dt id="{slugify(term)}">{esc(term)}</dt><dd>{d}</dd>'
        search.append({"t": term, "d": re.sub("<[^>]+>", "", d), "u": f"{l['glos']}/#{slugify(term)}", "k": "Glossary" if EN else "Glosario"})
    blocks += "</dl>"
    gdesc = l.get("glos_desc", "{n} términos").format(n=len(gl))
    nv = "".join(f'<a href="#{x}">{x}</a>' for x in letters)
    out = f"""<header class="phead wrap"><span class="eyebrow">{"Glossary" if EN else "Glosario"}</span><h1>{l['glos_title']}</h1><p class="lead">{gdesc}</p></header>
<div class="wrap narrow prose"><p class="glletras" style="display:flex;flex-wrap:wrap;gap:6px 12px;font-weight:600">{nv}</p>{blocks}<p class="meta">{t['by']} · {t['upd']}: {fdate(TODAY, lang)}</p></div>"""
    write(path, page(lang, path, l["glos_title"], gdesc, out, ldtype="DefinedTermSet"))
    search.append({"t": l["glos_title"], "d": gdesc, "u": path[len(lp):], "k": "", "n": ""})

    # ---------- quiz ----------
    qs = [dict(x) for x in data["QUIZ"]]
    temas = data["QUIZ_TEMAS"]
    path = f"{lp}quiz/"
    qdesc = (f"{len(qs)} questions with explanations. Play the daily 10-question quiz or choose a topic." if EN else f"{len(qs)} preguntas con explicación. Juega al quiz diario de 10 preguntas o elige un tema.")
    btns = f'<button class="on" data-m="diario">{l["q_daily"]}</button><button data-m="*">{l["q_all"]}</button>' + "".join(f'<button data-m="{k}">{esc(v)}</button>' for k, v in temas.items())
    out = f"""<header class="phead wrap"><span class="eyebrow">Quiz</span><h1>{l['quiz_title']}</h1><p class="lead">{qdesc}</p></header>
<div class="wrap narrow"><div class="filters" id="quiz-modes">{btns}</div>
<div class="quiz" id="bigquiz" data-all="{esc(json.dumps(qs, ensure_ascii=False))}"></div>{'<p class="note">This quiz is for learning only and does not replace medical advice. In an emergency, call 112 (Europe) or your local emergency number.</p>' if EN else ''}</div>"""
    write(path, page(lang, path, l["quiz_title"], qdesc, out, alt=("en/quiz/" if lang == "es" else "quiz/")))
    search.append({"t": l["quiz_title"], "d": qdesc, "u": path[len(lp):], "k": "Quiz", "n": ""})

    # ---------- proyecto ----------
    for slug, _ in g["PROJECT"][lang]:
        g["simple_page"](lang, slug, search)

    # ---------- fuentes ----------
    path = f"{lp}{l['fuentes']}/"
    groups = "".join(f'<h2>{esc(gname)}</h2><dl class="gl-list">' + "".join(f'<dt><a href="{u}" rel="noopener">{esc(nm)}</a> ↗</dt><dd>{esc(dd)}</dd>' for nm, u, dd in its) + "</dl>" for gname, its in data["FUENTES"])
    libros = "".join(f"<li>{b}</li>" for b in data["LIBROS"])
    out = f"""<header class="phead wrap"><span class="eyebrow">{t['refs']}</span><h1>{l['fuentes_title']}</h1><p class="lead">{l['fuentes_desc']}</p></header>
<div class="wrap narrow prose"><div class="note">{l['src_note']}</div>{groups}<h2>{l['libros_h']}</h2><p>{l['libros_p']}</p><ul>{libros}</ul><p class="meta">{t['upd']}: {fdate(TODAY, lang)}</p></div>"""
    write(path, page(lang, path, l["fuentes_title"], l["fuentes_desc"], out, ldtype="CollectionPage"))
    search.append({"t": l["fuentes_title"], "d": l["fuentes_desc"], "u": path[len(lp):], "k": t["refs"], "n": " ".join(nm for _, it in data["FUENTES"] for nm, _, _ in it)})

    # ---------- portada ----------
    if lang == "es":
        g["POSTS_ES"] = posts
        home(lang, g, allsec, posts, data)
    else:
        # Portada inglesa: misma estructura que la española, con las entradas del blog en inglés
        inv = {v: k for k, v in g["PAIR"].items()}
        eposts = [dict(p, slug=inv.get(f"blog/{p['slug']}/", f"blog/{p['slug']}/")[5:-1]) for p in posts]
        data_es = runpy.run_path(os.path.join(SRC, "es", "datos.py"))
        home("es", g, g["ALLSEC_ES"], eposts, data_es, mirror=True, en_posts=True)

    # ---------- 404 ----------
    if lang == "es":
        out = f'<header class="phead wrap"><span class="eyebrow">404</span><h1>{l["p404"]}</h1><p class="lead">{l["p404d"]}</p><p><a class="btn primary" href="/">{l["back"]}</a></p></header>'
        h = page(lang, "404.html", l["p404"], l["p404d"], out)
        h = h.replace('href="./', 'href="/').replace('src="./', 'src="/')
        write("404.html", h)


def mosaic(lang, g, allsec, r, lp, ui=None, lb="./"):
    """Mosaico de la portada: 3 fotos fijas y un repertorio que rota (app.js)."""
    l = L[ui or lang]
    ktxt = {s[1]: st[1] for s, st in zip(g["SECTIONS"][lang], g["SECTIONS"][ui or lang])}
    has_img, credit, IMG = g["has_img"], g["credit"], g["IMG"]
    pool = []
    for s in g["SECTIONS"][lang]:
        for it in allsec.get(s[0], []):
            k = it.get("img")
            if has_img(k) and IMG.get(k, {}).get("w") and IMG[k].get("file", "").lower().endswith((".jpg", ".jpeg")):
                c = IMG[k]
                pool.append({"i": f"{r}assets/img/{k}.jpg", "a": round(c["w"] / c["h"], 2), "t": it["title"], "k": s[1], "u": f"{lb}{s[0]}/{it['slug']}/", "c": credit(k, ui or lang, plain=True)})
    first = [x for x in pool if x["k"] == g["SECTIONS"][lang][0][1] and x["a"] >= 1.2][:1] + [x for x in pool if x["k"] == g["SECTIONS"][lang][6][1]][:1]
    for x in pool:
        x["k"] = ktxt.get(x["k"], x["k"])
    pg = IMG.get("portada-laennec", {}).get("page", "https://commons.wikimedia.org/")
    slots = f'<a class="visual" href="{lb}{l.get("photo_link", "")}"><img src="{r}assets/img/portada-laennec.jpg" alt="{esc(l["photo_alt"])}" decoding="async" fetchpriority="high" style="object-position:center 40%"><span><small>{l.get("photo_badge", "")}</small>{esc(l["photo_t"])}</span></a>'
    pool, first = [], []  # Una sola imagen en la portada, como en Cardiolopedia
    for x in first:
        slots += f'<a class="visual" href="{x["u"]}"><img src="{x["i"]}" alt="{esc(x["t"])}" title="{esc(x["c"])}" decoding="async"><span><small>{esc(x["k"])}</small>{esc(x["t"])}<em class="vc">{esc(x["c"])}</em></span></a>'
    return (f'<div class="mosaic"><div class="heroimgs{" solo" if not pool else ""}" data-pool="{esc(json.dumps(pool, ensure_ascii=False))}">{slots}</div>'
            f'<p class="hcred">{l["photo_c"].replace("@@PAGE@@", pg)}</p><button type="button" class="mpause" aria-pressed="false" data-pause="{l.get("pause", "Pause photos")}" data-play="{l.get("play", "Resume photos")}" hidden>{l.get("pause", "Pause photos")}</button></div>')

FAMS_ORDER = ["airways", "upper", "bronchiectasis", "infection", "tb", "interstitial", "rare", "cancer", "vascular", "pleura", "sleep", "failure", "occupational", "pediatric"]
DRUG_ROWS = [
    ("Agonistas beta-2", "Beta-2 agonists", "salbutamol · terbutalina · formoterol · salmeterol · vilanterol · indacaterol", "salbutamol · terbutaline · formoterol · salmeterol · vilanterol · indacaterol", ["farmacos/broncodilatadores-de-accion-corta", "farmacos/agonistas-beta2-de-accion-larga"]),
    ("Antimuscarínicos", "Antimuscarinics", "ipratropio · tiotropio · umeclidinio · glicopirronio · aclidinio", "ipratropium · tiotropium · umeclidinium · glycopyrronium · aclidinium", ["farmacos/antimuscarinicos-de-accion-larga"]),
    ("Corticoides inhalados", "Inhaled corticosteroids", "budesonida · beclometasona · fluticasona · ciclesonida · mometasona", "budesonide · beclometasone · fluticasone · ciclesonide · mometasone", ["farmacos/corticoides-inhalados", "farmacos/terapia-doble-y-triple-inhalada"]),
    ("Antileucotrienos", "Leukotriene receptor antagonists", "montelukast", "montelukast", ["farmacos/montelukast-y-antileucotrienos"]),
    ("Biológicos", "Biologics", "omalizumab · mepolizumab · reslizumab · benralizumab · dupilumab · tezepelumab", "omalizumab · mepolizumab · reslizumab · benralizumab · dupilumab · tezepelumab", ["farmacos/biologicos-del-asma", "farmacos/biologicos-en-la-epoc"]),
    ("Antifibróticos", "Antifibrotics", "nintedanib · pirfenidona · nerandomilast", "nintedanib · pirfenidone · nerandomilast", ["farmacos/antifibroticos"]),
    ("Moduladores de la CFTR", "CFTR modulators", "ivacaftor · elexacaftor/tezacaftor/ivacaftor · vanzacaftor/tezacaftor/deutivacaftor", "ivacaftor · elexacaftor/tezacaftor/ivacaftor · vanzacaftor/tezacaftor/deutivacaftor", ["farmacos/moduladores-de-cftr"]),
    ("Anticoagulantes", "Anticoagulants", "heparinas · apixabán · rivaroxabán · edoxabán · dabigatrán", "heparins · apixaban · rivaroxaban · edoxaban · dabigatran", ["farmacos/anticoagulantes-en-la-embolia-pulmonar"]),
    ("Antituberculosos", "TB medicines", "isoniazida · rifampicina · pirazinamida · etambutol · bedaquilina · pretomanid", "isoniazid · rifampicin · pyrazinamide · ethambutol · bedaquiline · pretomanid", ["farmacos/antituberculosos"]),
    ("Para dejar de fumar", "Stop-smoking medicines", "vareniclina · citisina · bupropión · terapia sustitutiva con nicotina", "varenicline · cytisine · bupropion · nicotine replacement", ["farmacos/farmacos-para-dejar-de-fumar"]),
]


def catalog_block(lang, g, allsec, base, ui):
    """Catálogo A-Z de 94 entidades respiratorias (idea de la portada propuesta por Alex), cada una enlazada a su ficha."""
    import json as _j, runpy as _rp
    root = os.path.dirname(os.path.abspath(__file__))
    fp = os.path.join(root, "tools", "chatgpt-home-db.json")
    if not os.path.exists(fp):
        return "", ""
    db = _j.load(open(fp, encoding="utf-8"))
    M = _rp.run_path(os.path.join(root, "tools", "catalogo94.py"))["MAP"]
    have = {it["slug"] for it in allsec.get("enfermedades", [])}
    i = 0 if ui == "es" else 1
    fams = db["profiles"]
    items = []
    for d in db["diseases"]:
        slug = M.get(d["id"])
        if slug not in have:
            continue
        items.append({"t": d["title"][i], "o": d["title"][1 - i], "d": d["desc"][i], "f": d["group"], "u": f"{base}enfermedades/{slug}/"})
    items.sort(key=lambda x: slugify(x["t"]))
    es = ui == "es"
    TIT = {}
    for ln in open(os.path.join(root, "CATALOGO.txt"), encoding="utf-8"):
        c = ln.rstrip("\n").split("|")
        if len(c) > 9 and not ln.startswith("#"):
            TIT[f"{c[0]}/{c[3]}"] = c[5] if es else c[6]
    chips = f'<button type="button" class="chip on" data-f="*">{"Todas" if es else "All"} <small>{len(items)}</small></button>' + "".join(
        f'<button type="button" class="chip" data-f="{k}">{esc(fams[k]["title"][i])} <small>{sum(1 for x in items if x["f"] == k)}</small></button>' for k in FAMS_ORDER if k in fams)
    cards = "".join(f'<a class="ccard" href="{x["u"]}" data-f="{x["f"]}" data-s="{esc(slugify(x["t"] + " " + x["o"]))}"><span class="tag">{esc(fams[x["f"]]["title"][i])}</span><h3>{esc(x["t"])}</h3><p>{esc(x["d"])}</p></a>' for x in items)
    nf = len([k for k in FAMS_ORDER if k in fams])
    head = (f'<span class="eyebrow">{"Catálogo respiratorio" if es else "Respiratory catalogue"}</span><h2>{"De las vías aéreas a la circulación pulmonar" if es else "From the airways to the pulmonary circulation"}</h2>')
    intro = (f"{len(items)} enfermedades, entidades y síndromes en {nf} familias. Busca por nombre en castellano o en inglés, o filtra por familia: cada entrada lleva a la ficha completa que la explica." if es
             else f"{len(items)} conditions, entities and syndromes in {nf} families. Search by name in English or Spanish, or filter by family: each entry leads to the full article that explains it.")
    js = """<script>(function(){var box=document.getElementById('catalogo');if(!box)return;var q=box.querySelector('input'),cs=box.querySelectorAll('.chip'),cards=box.querySelectorAll('.ccard'),n=box.querySelector('.ccount'),f='*';function norm(s){return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase()}var mb=box.querySelector('.cmore'),open=false;function run(){var t=norm(q.value.trim()),k=0,lim=(!open&&f==='*'&&!t)?16:1e9;cards.forEach(function(c){var ok=(f==='*'||c.dataset.f===f)&&(!t||c.dataset.s.indexOf(t.replace(/[^a-z0-9]+/g,'-'))>=0||norm(c.textContent).indexOf(t)>=0);if(ok)k++;c.hidden=!ok||k>lim});n.textContent=k;mb.hidden=k<=lim}mb.addEventListener('click',function(){open=true;run()});cs.forEach(function(b){b.addEventListener('click',function(){f=b.dataset.f;cs.forEach(function(x){x.classList.toggle('on',x===b)});run()})});q.addEventListener('input',run);run()})();</script>"""
    block = f"""<section class="section wrap" id="catalogo">
  <div class="shead"><div>{head}</div><a class="btn" href="{base}enfermedades/">{"Ver las fichas por grupos →" if es else "Browse articles by group →"}</a></div>
  <p style="margin:-6px 0 14px;color:var(--mute);max-width:760px">{intro}</p>
  <div class="csearch"><input type="search" placeholder="{"Filtrar: asma, sarcoidosis, neumotórax…" if es else "Filter: asthma, sarcoidosis, pneumothorax…"}" aria-label="{"Filtrar el catálogo" if es else "Filter the catalogue"}"><span><b class="ccount">{len(items)}</b> {"entradas" if es else "entries"}</span></div>
  <div class="tlchips cchips">{chips}</div>
  <div class="cgrid">{cards}</div>
  <p style="text-align:center;margin:16px 0 0"><button type="button" class="btn cmore">{"Ver las " if es else "Show all "}{len(items)}{" entradas" if es else " entries"}</button></p>
</section>{js}"""
    rows = "".join(f'<tr><th scope="row">{esc(a if es else b)}</th><td>{esc(c if es else d)}</td><td>' + " · ".join(f'<a href="{base}{u}/">{esc(TIT.get(u, u))}</a>' for u in links) + "</td></tr>" for a, b, c, d, links in DRUG_ROWS)
    drugs = f"""<section class="section wrap" id="familias-farmacos">
  <div class="shead"><div><span class="eyebrow">{"Medicamentos con contexto" if es else "Medicines in context"}</span><h2>{"Familias de fármacos respiratorios" if es else "Families of respiratory medicines"}</h2></div><a class="btn" href="{base}farmacos/">{"Todos los fármacos →" if es else "All medicines →"}</a></div>
  <div class="table-scroll"><table class="dtable"><thead><tr><th>{"Familia" if es else "Family"}</th><th>{"Ejemplos de principios activos" if es else "Examples of active ingredients"}</th><th>{"Fichas" if es else "Articles"}</th></tr></thead><tbody>{rows}</tbody></table></div>
  <p class="meta">{"Ejemplos orientativos, sin dosis ni pautas. La indicación y la seguridad se comprueban en la ficha técnica vigente (CIMA, EMA). No inicies, suspendas ni cambies medicación a partir de esta tabla." if es else "Illustrative examples, without doses or regimens. Indications and safety must be checked in the current product information. Do not start, stop or change medicines based on this table."}</p>
</section>"""
    return block, drugs


def home(lang, g, allsec, posts, data, mirror=False, en_posts=False):
    """Portada. Con mirror=True genera la portada inglesa con el contenido en español."""
    T, page, write, SECTIONS = g["T"], g["page"], g["write"], g["SECTIONS"]
    card_img, fdate = g["card_img"], g["fdate"]
    ui = "en" if mirror else lang
    l, t = L[ui], T[ui]
    W = dict(l.get("w", {}))
    if en_posts:
        W["in_es"] = ""
    lp = "en/" if ui == "en" else ""
    r = "./" if ui == "es" else "../"
    base = "../" if mirror else "./"
    secs, stx = SECTIONS[lang], SECTIONS[ui]
    n = lambda k: len(allsec.get(k, []))
    qchips = "".join(f'<button type="button" class="qchip" data-q="{esc(q)}">{esc(q)}</button>' for q in l["qchips"])
    corecards = "".join(f'<a class="card big" href="{base}{s[0]}/">{card_img(s[4], r)}<span class="tag">{esc(st[1])}</span><h3>{esc(st[2])}</h3><p>{esc(st[3])}</p><span class="more">{n(s[0])} {W.get("fichas", "fichas")} →</span></a>' for s, st in zip(secs[:3], stx[:3]))
    doors = "".join(f'<div class="door"><span class="tag">{a}</span><h3><a href="{base}{u0}">{b}</a></h3><ul>' + "".join(f'<li><a href="{base}{u}">{nm}</a></li>' for u, nm in links) + "</ul></div>" for a, b, u0, links in l["doors"])
    feat = [(s, st) for s, st in zip(secs[3:], stx[3:]) if allsec.get(s[0])]
    featcards = "".join(f'<a class="card" href="{base}{s[0]}/">{card_img(s[4], r)}<span class="tag">{esc(st[1])}</span><h3>{esc(st[2])}</h3><p>{esc(st[3])}</p><span class="more">{n(s[0])} {W.get("art", "artículos")} →</span></a>' for s, st in feat[:6])
    tchips = "".join(f'<a class="tchip" href="{base}{s[0]}/">{esc(st[1])} <small>{n(s[0])}</small></a>' for s, st in feat[6:]) + "".join(f'<a class="tchip" href="{base}{u}/">{esc(nm)}</a>' for u, nm in W.get("chips", [("historia", "Historia"), ("glosario", "Glosario"), ("fuentes", "Fuentes")]))
    bone = [it for it in allsec.get(l["bone_sec"], []) if it["slug"] in l["bone_keys"]]
    bonebtns = "".join(f'<a class="btn" style="text-align:left" href="{base}{l["bone_sec"]}/{it["slug"]}/">{esc(l.get("bone_names", {}).get(it["slug"], it.get("short", it["title"])))}</a>' for it in bone) + "".join(f'<a class="btn" style="text-align:left" href="{base}{u}">{esc(nm)}</a>' for u, nm in l["bone_extra"])
    hl = data["HISTORIA"]
    pick = l.get("eras") or [hl[i][:3] for i in data["HISTORIA_PORTADA"]]
    eras = "".join(f'<div class="era"><time>{esc(y)}</time><h3 style="color:#fff;margin:4px 0">{esc(h)}</h3><p>{re.sub("<[^>]+>", "", tx)[:150].rsplit(" ", 1)[0].rstrip(".,;:")}…</p></div>' for y, h, tx, *_ in pick)
    pcards = "".join(f'<a class="card post" href="{base}blog/{p["slug"]}/">{card_img(p.get("img"), r)}<span class="tag"><time datetime="{p["date"]}">{fdate(p["date"], ui)}</time>{W.get("in_es", "")}</span><h3>{esc(p["title"])}</h3><p>{esc(p["desc"])}</p><span class="more">{t["read"]}</span></a>' for p in posts[:3])
    reccards = "".join(f'<a class="card" href="{({"quiz/": "./quiz/", "preguntas-frecuentes/": "./faq/"}.get(u, base + u) if mirror else base + u)}"><span class="tag">{W.get("rec", "Recurso")}</span><h3>{h}</h3><p>{d}</p><span class="more">{W.get("open", "Abrir")} →</span></a>' for u, h, d in l["rec"])
    scicards = "".join(f'<a class="card" href="{u}" rel="noopener"><span class="tag">{l["consult"]} · {esc(src)}</span><h3>{esc(h)}</h3><p>{esc(d)}</p><span class="more">{esc(src)} ↗</span></a>' for h, d, u, src in l["sci"])
    hp, fp = (L["es"]["hist"], L["es"]["fuentes"]) if mirror else (l["hist"], l["fuentes"])
    pb = "./" if mirror else base
    catblock, drugblock = catalog_block(lang, g, allsec, base, ui)
    body = f"""<section class="wrap hero">
  <div>
    <span class="eyebrow">{l['eyebrow']}</span>
    <h1>{l['h1']}</h1>
    <p class="lead">{l['lead']}</p>
    <form class="search" role="search" onsubmit="return false"><input type="search" id="q" placeholder="{l['ph']}" aria-label="{l['btn']}" autocomplete="off"><button type="submit">{l['btn']}</button><div class="results" id="results" hidden></div></form>
    <p class="qchips"><span>{l['qtry']}</span>{qchips}</p>
    <p class="hnote">{l['note']}</p>
  </div>
  {mosaic(lang, g, allsec, r, lp, ui, base)}
</section>
<div class="wrap"><div class="trust">{''.join(f'<span><b>{x}</b></span>' for x in l['trust'][:-1])}<span>{l['trust'][-1]}</span></div></div>

<section class="section wrap" id="nucleo">
  <div class="shead"><div><span class="eyebrow">{l['core_e']}</span><h2>{l['core_h']}</h2></div><p>{l['core_p']}</p></div>
  <div class="grid feat">{corecards}</div>
</section>

{catblock}

<section class="section wrap">
  <div class="shead"><div><span class="eyebrow">{l['doors_e']}</span><h2>{l['doors_h']}</h2></div></div>
  <div class="doors">{doors}</div>
</section>

<section class="wrap section"><div class="split2">
  <div class="dark2"><span class="eyebrow" style="color:#a5dce2">{l['bone_e']}</span><h2>{l['bone_h']}</h2><p>{l['bone_p']}</p><a class="btn" href="{base}{l['bone_link']}">{l['bone_btn']}</a></div>
  <div class="fam"><h2>{l['bone_h2']}</h2><p>{l['bone_p2']}</p><div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:10px">{bonebtns}</div></div>
</div></section>

<section class="section wrap" id="mapa">
  <div class="shead"><div><span class="eyebrow">{l['map_e']}</span><h2>{l['map_h']}</h2></div><a class="btn" href="{base}temas/">{W.get("all", "Todos los temas")} →</a></div>
  <div class="grid feat">{featcards}</div>
  <div class="tchips"><span>{W.get("more", "Más temas:")}</span>{tchips}</div>
</section>

<section class="wrap section"><div class="split2">
  <div class="dark2"><h2>{l['res_h']}</h2><p>{l['res_p']}</p><a class="btn" href="{base}{l['res_link']}">{l['res_btn']}</a></div>
  <div class="fam"><span class="eyebrow">{l['fam_e']}</span><h2>{l['fam_h']}</h2><p>{l['fam_p']}</p><a class="btn primary" href="{base}{l['fam_link']}">{l['fam_btn']}</a></div>
</div></section>

{drugblock}

<section class="darkband"><div class="wrap section">
  <div class="shead"><div><span class="eyebrow">{l['hist_e']}</span><h2 style="color:#fff">{l['hist_h']}</h2></div><a class="btn" href="{base}{hp}/">{l['hist_btn']}</a></div>
  <div class="eras">{eras}</div>
</div></section>

<section class="section wrap">
  <div class="shead"><div><span class="eyebrow">{l['blog_e']}</span><h2>{l['blog_h']}</h2></div><a class="btn" href="{base}blog/">{l['blog_btn']}</a></div>
  <div class="grid">{pcards}</div>
</section>

<section class="section wrap">
  <div class="shead"><div><span class="eyebrow">{l['rec_e']}</span><h2>{l['rec_h']}</h2></div></div>
  <div class="grid">{reccards}</div>
</section>

<section class="section wrap">
  <div class="shead"><div><span class="eyebrow">{l['sci_e']}</span><h2>{l['sci_h']}</h2></div><a class="btn" href="{base}{fp}/">{l['fuentes_btn']}</a></div>
  <p style="margin:-6px 0 16px;color:var(--mute);max-width:720px">{l['sci_p']}</p>
  <div class="grid">{scicards}</div>
</section>

<section class="wrap" style="margin-bottom:22px"><div class="door" style="background:var(--soft2);display:grid;grid-template-columns:auto 1fr auto;gap:22px;align-items:center" id="autor">
  <span class="sym" style="width:64px;height:64px;border:1.5px solid var(--accent2);border-radius:50%;display:grid;place-items:center;font:30px var(--serif);color:var(--accent2)">AR</span>
  <div><span class="tag">{l['who_t']}</span><h3 style="margin:6px 0">{l['who_h']}</h3><p style="margin:0;color:var(--mute)">{l['who_p']}</p></div>
  <a class="btn" href="{pb}{g['PROJECT'][ui][0][0]}/">{l['who_btn']}</a>
</div></section>
<section class="wrap"><div class="door" style="display:flex;justify-content:space-between;gap:20px;align-items:center;flex-wrap:wrap">
  <div><span class="tag">{l['ed_t']}</span><h3>{l['ed_h']}</h3><p style="margin:0;color:var(--mute)">{l['ed_p']}</p></div>
  <a class="btn primary" href="{pb}{g['PROJECT'][ui][1][0]}/">{l['ed_btn']}</a>
</div></section>"""
    if mirror:
        # Portada inglesa: cada enlace a una página española va a su equivalente inglés si existe
        PAIR, avail_en = g["PAIR"], g["avail"]("en")

        def _map(m):
            es_path = m.group(1)
            en = PAIR.get(es_path)
            if en and (en.split("/")[0] in avail_en or en == "topics/"):
                return f'href="./{en}"'
            return f'href="../{es_path}" hreflang="es"'
        body = re.sub(r'href="\.\./([a-z0-9][a-z0-9/-]*/)"', _map, body)
    title = l.get("title", "Pulmonopedia · Enciclopedia de neumología: los pulmones y sus enfermedades")
    write(lp, page(ui, lp, title, t["desc"], body, full_title=True, og_img="portada-laennec"))


def build_lite(lang, g, search):
    """Edición inglesa inicial: portada y páginas del proyecto; el resto enlaza a la versión en castellano."""
    T, page, write = g["T"], g["page"], g["write"]
    l = L[lang]
    t = T[lang]
    for slug, _ in g["PROJECT"][lang]:
        if os.path.exists(os.path.join(g["SRC"], lang, "pages", slug + ".md")):
            g["simple_page"](lang, slug, search)
    qf = os.path.join(g["SRC"], lang, "quiz.py")
    if os.path.exists(qf):
        qd = runpy.run_path(qf)
        qs, temas, path = [dict(x) for x in qd["QUIZ"]], qd["QUIZ_TEMAS"], f"{lang}/quiz/"
        qdesc = f"{len(qs)} questions with explanations. Play the daily 10-question quiz or choose a topic."
        btns = '<button class="on" data-m="diario">Daily quiz</button><button data-m="*">All</button>' + "".join(f'<button data-m="{k}">{esc(v)}</button>' for k, v in temas.items())
        out = f"""<header class="phead wrap"><span class="eyebrow">Quiz</span><h1>How much do you know about the lungs?</h1><p class="lead">{qdesc}</p></header>
<div class="wrap narrow"><div class="filters" id="quiz-modes">{btns}</div>
<div class="quiz" id="bigquiz" data-all="{esc(json.dumps(qs, ensure_ascii=False))}"></div><p class="note">This quiz is for learning only and does not replace medical advice. In an emergency, call 112 (Europe) or your local emergency number.</p></div>"""
        write(path, page(lang, path, "How much do you know about the lungs?", qdesc, out, alt="quiz/"))
        search.append({"t": "Lung quiz", "d": qdesc, "u": "quiz/", "k": "Quiz", "n": ""})
    if g.get("ALLSEC_ES") and os.path.exists(os.path.join(g["SRC"], "es", "datos.py")):
        data = runpy.run_path(os.path.join(g["SRC"], "es", "datos.py"))
        posts = g.get("POSTS_ES") or []
        home("es", g, g["ALLSEC_ES"], posts, data, mirror=True)
        return
    es_secs = g["SECTIONS"]["es"]
    card_img = g["card_img"]
    cards = "".join(f'<a class="card" href="../{es[0]}/" hreflang="es">{card_img(es[4], "../")}<span class="tag">{esc(en[1])}</span><h3>{esc(en[2])}</h3><p>{esc(en[3])}</p><span class="more">Read in Spanish →</span></a>' for es, en in zip(es_secs, g["SECTIONS"][lang]))
    body = f"""<section class="wrap hero">
  <div>
    <span class="eyebrow">{l['eyebrow']}</span>
    <h1>{l['h1']}</h1>
    <p class="lead">{l['lead']}</p>
    <div class="note" style="margin:18px 0 0">The English edition is on its way. Every section is already available in Spanish.</div>
    <div class="actions"><a class="btn primary" href="../" hreflang="es">Visit the Spanish edition →</a></div>
    <p class="hnote">{l['note']}</p>
  </div>
  <figure class="arch"><img src="../assets/img/portada-laennec.jpg" alt="{l['photo_alt']}" decoding="async" fetchpriority="high" style="object-position:center 30%"><figcaption><b>{l['photo_t']}</b>{l['photo_c']}</figcaption></figure>
</section>
<section class="section wrap">
  <div class="shead"><div><span class="eyebrow">{l['map_e']}</span><h2>{l['map_h']}</h2></div><p>{l['map_p']}</p></div>
  <div class="grid feat">{cards}</div>
</section>
<section class="wrap" style="margin-bottom:22px"><div class="door" style="background:var(--soft2);display:grid;grid-template-columns:auto 1fr auto;gap:22px;align-items:center" id="autor">
  <span class="sym" style="width:64px;height:64px;border:1.5px solid var(--accent2);border-radius:50%;display:grid;place-items:center;font:30px var(--serif);color:var(--accent2)">AR</span>
  <div><span class="tag">{l['who_t']}</span><h3 style="margin:6px 0">{l['who_h']}</h3><p style="margin:0;color:var(--mute)">{l['who_p']}</p></div>
  <a class="btn" href="./about/">{l['who_btn']}</a>
</div></section>"""
    write("en/", page(lang, "en/", "Pulmonopedia · An encyclopedia of respiratory medicine: the lungs and their diseases", t["desc"], body, full_title=True, og_img="portada-laennec"))
