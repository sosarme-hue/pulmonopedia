#!/usr/bin/env python3
"""Pulmonopedia · generador estático (misma base que Cardiolopedia, Neurolopedia, Hormonapedia, Geneticapedia y Oncolopedia).

Uso: python3 build.py  ->  escribe la web en dist/
Contenido en src/es/<sección>/NN-slug.md (cabecera --- clave: valor ---).
Imágenes: assets/img/<clave>.jpg con sus créditos en src/imagenes.json.
"""
import html, json, os, re, runpy, shutil, sys
import markdown

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src")
OUT = os.path.join(ROOT, "dist")
SITE = "https://pulmonopedia.com/"
TODAY = "2026-11-28"
MAIL = "partenopides@gmail.com"
V = "1"
NAME = "Pulmonopedia"

# ----- secciones: (slug, menú, título, descripción, imagen de la tarjeta) -----
SECTIONS = {
    "es": [
        ("enfermedades", "Enfermedades", "Enfermedades respiratorias", "Asma, EPOC, bronquiectasias, neumonía, gripe, COVID-19, tuberculosis, fibrosis pulmonar, sarcoidosis, cáncer de pulmón, embolia pulmonar, hipertensión pulmonar, derrame pleural, neumotórax, apnea del sueño, silicosis y más: qué son, cómo se notan, cómo se diagnostican, cómo se tratan y cuándo consultar.", "epoc"),
        ("diagnostico", "Diagnóstico", "Espirometría y pruebas respiratorias", "Espirometría explicada a fondo, prueba broncodilatadora, pletismografía, DLCO, FeNO, provocación bronquial, marcha de 6 minutos, pulsioximetría, gasometría, radiografía, TC, cribado, broncoscopia, EBUS, estudios de sueño y análisis: para qué sirve cada prueba y cómo se interpreta.", "espirometria"),
        ("tratamientos", "Tratamientos", "Respirar mejor: tratamientos y técnicas", "Inhaladores y su técnica, cámaras, oxigenoterapia, ventilación no invasiva, CPAP, rehabilitación respiratoria, vacunas, tratamiento del tabaquismo, cirugía y radioterapia del cáncer de pulmón, inmunoterapia, válvulas endobronquiales y trasplante.", "tecnica"),
        ("guias-de-actuacion", "Guías de actuación", "Guías de actuación terapéutica", "Resúmenes prácticos y actualizados de las guías GEMA, GINA, GOLD, GesEPOC, SEPAR, ERS, BTS y OMS: asma, crisis de asma, EPOC, agudizaciones, neumonía, tuberculosis, embolia pulmonar, fibrosis, cáncer de pulmón, apnea, tos crónica, oxigenoterapia y tabaquismo.", "guia-asma"),
        ("deshabituacion-tabaquica", "Dejar de fumar", "Deshabituación tabáquica: dejar de fumar con ayuda", "Todo para dejar de fumar con las mejores opciones: por qué engancha la nicotina, test de dependencia, síndrome de abstinencia, plan paso a paso, apoyo psicológico, parches y chicles, vareniclina, citisina, bupropión, cigarrillo electrónico, recaídas, peso, embarazo, EPOC, salud mental, jóvenes y dónde pedir ayuda.", "dejar-fumar"),
        ("farmacos", "Fármacos", "Los medicamentos del aparato respiratorio", "Broncodilatadores, corticoides inhalados, inhaladores combinados, biológicos del asma y la EPOC, montelukast, antibióticos, antituberculosos, antivirales, antifibróticos, moduladores de la CFTR, fármacos de la hipertensión pulmonar y para dejar de fumar.", "salbutamol"),
        ("novedades", "Novedades", "Novedades y avances", "Lo último que ha cambiado la neumología, con los ensayos y su estado de aprobación: biológicos en la EPOC, ensifentrina, brensocatib, nerandomilast, sotatercept, vacunas frente al VRS, tirzepatida en la apnea, nuevos moduladores de la fibrosis quística, cribado e inmunoterapia del cáncer de pulmón.", "n-biologicos"),
        ("valores-normales", "Valores normales", "Valores normales, escalas y cuestionarios", "Valores de referencia de la espirometría, saturación de oxígeno, gasometría, frecuencia respiratoria, pico flujo, FeNO, eosinófilos, DLCO, índice de apnea-hipopnea y escalas como mMRC, CAT, ACT, BODE, CURB-65 o Wells.", "saturacion"),
        ("el-pulmon", "El pulmón", "Cómo funcionan los pulmones", "Anatomía del aparato respiratorio, vías aéreas, alvéolos e intercambio de gases, pleura, diafragma, mecánica y control de la respiración, defensas del pulmón, circulación pulmonar y el pulmón del feto, del deportista y del anciano.", "pulmones"),
        ("personajes", "Personajes", "Las personas detrás de la neumología", "De Laennec y su estetoscopio a Hutchinson y el espirómetro, Koch y la tuberculosis, Röntgen, Killian y la broncoscopia, Waksman, Doll y Hill, Ibsen, Mary Ellen Avery, Aoyagi, Sullivan y Joel Cooper.", "p-laennec"),
        ("cuidar-los-pulmones", "Cuidar los pulmones", "Cuidar los pulmones cada día", "Dejar de fumar, vapeo, ejercicio, alimentación, contaminación, el aire de casa y el radón, vacunas, viajar con una enfermedad respiratoria y técnicas de respiración: lo que de verdad protege los pulmones y lo que es un mito.", "dejar-fumar"),
        ("preguntas-frecuentes", "Preguntas frecuentes", "Preguntas frecuentes", "Respuestas cortas y claras a las dudas más habituales: síntomas de alarma, tos, flemas, saturación, espirometría, nódulos, inhaladores, deporte, ronquidos, vapeo, tuberculosis, embarazo y viajes en avión.", "ambulancia"),
    ],
    "en": [
        ("conditions", "Conditions", "Lung and respiratory conditions", "Asthma, COPD, bronchiectasis, pneumonia, flu, COVID-19, tuberculosis, pulmonary fibrosis, sarcoidosis, lung cancer, pulmonary embolism, pulmonary hypertension, pleural effusion, pneumothorax, sleep apnoea, silicosis and more.", "epoc"),
        ("diagnosis", "Diagnosis", "Spirometry and lung tests", "Spirometry explained in depth, bronchodilator testing, plethysmography, DLCO, FeNO, challenge tests, the six-minute walk, oximetry, blood gases, X-ray, CT, screening, bronchoscopy, EBUS, sleep studies and laboratory tests.", "espirometria"),
        ("treatments", "Treatments", "Breathing better: treatments and techniques", "Inhalers and technique, spacers, oxygen, non-invasive ventilation, CPAP, pulmonary rehabilitation, vaccines, stop-smoking treatment, lung cancer surgery and radiotherapy, immunotherapy, endobronchial valves and transplantation.", "tecnica"),
        ("treatment-guides", "Treatment guides", "Treatment guides", "Practical, up-to-date summaries of GINA, GOLD, ERS, ATS, BTS, NICE and WHO guidelines: asthma, asthma attacks, COPD and flare-ups, pneumonia, tuberculosis, pulmonary embolism, fibrosis, lung cancer, sleep apnoea, chronic cough, oxygen and smoking cessation.", "guia-asma"),
        ("quit-smoking", "Quit smoking", "Quitting smoking: stop-smoking treatment in depth", "Everything you need to quit with the best options: why nicotine is addictive, dependence tests, withdrawal, a step-by-step plan, behavioural support, patches and gum, varenicline, cytisine, bupropion, e-cigarettes, relapse, weight, pregnancy, COPD, mental health, young people and where to get help.", "dejar-fumar"),
        ("medicines", "Medicines", "Respiratory medicines", "Bronchodilators, inhaled steroids, combination inhalers, biologics for asthma and COPD, montelukast, antibiotics, TB medicines, antivirals, antifibrotics, CFTR modulators, pulmonary hypertension medicines and stop-smoking medicines.", "salbutamol"),
        ("advances", "Advances", "News and advances", "What has recently changed in respiratory medicine, with the trials and approval status: biologics in COPD, ensifentrine, brensocatib, nerandomilast, sotatercept, RSV vaccines, tirzepatide for sleep apnoea, new CFTR modulators, lung cancer screening and immunotherapy.", "n-biologicos"),
        ("normal-values", "Normal values", "Normal values, scores and questionnaires", "Spirometry reference values, oxygen saturation, blood gases, respiratory rate, peak flow, FeNO, eosinophils, DLCO, the apnoea-hypopnoea index and scores such as mMRC, CAT, ACT, BODE, CURB-65 and Wells.", "saturacion"),
        ("the-lungs", "The lungs", "How the lungs work", "Anatomy of the respiratory system, airways, alveoli and gas exchange, pleura, diaphragm, the mechanics and control of breathing, lung defences, the pulmonary circulation and the lungs through life.", "pulmones"),
        ("people", "People", "The people behind respiratory medicine", "From Laennec and his stethoscope to Hutchinson's spirometer, Koch and tuberculosis, Röntgen, Killian and bronchoscopy, Waksman, Doll and Hill, Ibsen, Mary Ellen Avery, Aoyagi, Sullivan and Joel Cooper.", "p-laennec"),
        ("lung-health", "Lung health", "Looking after your lungs", "Stopping smoking, vaping, exercise, diet, air pollution, indoor air and radon, vaccines, travelling with lung disease and breathing techniques: what really protects the lungs and what is a myth.", "dejar-fumar"),
        ("faq", "FAQ", "Frequently asked questions", "Short, clear answers about warning signs, cough, phlegm, oxygen saturation, spirometry, nodules, inhalers, exercise, snoring, vaping, tuberculosis, pregnancy and flying.", "ambulancia"),
    ],
}
EXTRA = {
    "es": [("historia", "Historia"), ("glosario", "Glosario"), ("quiz", "Quiz"), ("fuentes", "Fuentes"), ("blog", "Blog")],
    "en": [("history", "History"), ("glossary", "Glossary"), ("quiz", "Quiz"), ("sources", "Sources"), ("blog", "Blog")],
}
PROJECT = {
    "es": [("quien-esta-detras", "Quién está detrás"), ("enfoque-editorial", "Enfoque editorial"), ("aviso-legal", "Aviso legal"), ("privacidad", "Privacidad"), ("cookies", "Cookies")],
    "en": [("about", "About"), ("editorial-approach", "Editorial approach"), ("legal-notice", "Legal notice"), ("privacy", "Privacy"), ("cookies", "Cookies")],
}
MEGA = {
    "es": [("Salud", ["enfermedades", "diagnostico", "tratamientos", "guias-de-actuacion", "deshabituacion-tabaquica", "farmacos", "preguntas-frecuentes"]),
           ("Ciencia", ["el-pulmon", "valores-normales", "novedades"]),
           ("Historia y vida", ["historia", "personajes", "cuidar-los-pulmones"]),
           ("Recursos", ["glosario", "quiz", "blog", "fuentes"])],
    "en": [("Health", ["conditions", "diagnosis", "treatments", "treatment-guides", "quit-smoking", "medicines", "faq"]),
           ("Science", ["the-lungs", "normal-values", "advances"]),
           ("History and life", ["history", "people", "lung-health"]),
           ("Resources", ["glossary", "quiz", "blog", "sources"])],
}
TOPNAV = {"es": ["enfermedades", "diagnostico", "tratamientos", "guias-de-actuacion", "deshabituacion-tabaquica", "novedades", "blog"],
          "en": ["conditions", "diagnosis", "treatments", "treatment-guides", "quit-smoking", "advances", "blog"]}
PAIR = {"": "", "quien-esta-detras/": "about/", "enfoque-editorial/": "editorial-approach/", "aviso-legal/": "legal-notice/",
        "privacidad/": "privacy/", "cookies/": "cookies/", "historia/": "history/", "glosario/": "glossary/", "quiz/": "quiz/", "fuentes/": "sources/", "blog/": "blog/", "temas/": "topics/"}
for (a, *_), (b, *_) in zip(SECTIONS["es"], SECTIONS["en"]):
    PAIR[a + "/"] = b + "/"

T = {
    "es": dict(skip="Saltar al contenido", menu="Menú", other="EN", other_full="English", otherlang="en", tagline="Comprender los pulmones. Respirar mejor.",
               desc="Enciclopedia de neumología en castellano: asma, EPOC, neumonía, tuberculosis, fibrosis pulmonar, cáncer de pulmón, apnea del sueño, espirometría y pruebas respiratorias explicadas a fondo, guías de actuación, fármacos, novedades e historia. Con fuentes y escrita por un médico.",
               foot="Enciclopedia divulgativa de neumología y salud respiratoria. No ofrece diagnóstico ni consejo médico individual.",
               help="¿Tos que no se va, ahogo al caminar, pitos en el pecho o ronquidos con pausas? Habla con tu <b>médico de familia</b>: es quien mejor puede valorarte y, si hace falta, derivarte a <b>neumología</b>. Ante una falta de aire intensa o brusca, labios morados, dolor en el pecho al respirar o tos con mucha sangre, llama al <b>112</b>. <a href=\"@@BASE@@preguntas-frecuentes/sintomas-respiratorios-de-alarma/\" style=\"display:inline\">Síntomas de alarma</a>",
               sec="Secciones", proj="Proyecto", net="Red de webs", read="Leer →", upd="Actualizado", refs="Fuentes",
               err="¿Has visto un error? Escríbenos a", by="Texto: Alejandro Rosàs, médico de familia",
               author="Creada por Alejandro Rosàs, médico de familia con más de 38 años de experiencia en atención primaria, especialista en Medicina Preventiva y Salud Pública (col. 28574, Barcelona).",
               lic='© 2026 Alejandro Rosàs · Contenido bajo licencia <a href="https://creativecommons.org/licenses/by-nc/4.0/deed.es" rel="license noopener" style="display:inline">CC BY-NC 4.0</a>, salvo las imágenes, que conservan la licencia indicada en cada una',
               more="En esta sección", home="Inicio", explore="Explorar", alltopics="Todos los temas →", toc="En este artículo",
               disclaimer="Información divulgativa. No sustituye la valoración de un profesional sanitario. Ante una falta de aire intensa o brusca, labios morados o dolor en el pecho al respirar, llama al 112.",
               posts="Entradas recientes", allposts="Todas las entradas", locale="es_ES"),
    "en": dict(skip="Skip to content", menu="Menu", other="ES", other_full="Español", otherlang="es", tagline="Understand the lungs. Breathe better.",
               desc="A respiratory medicine encyclopedia: asthma, COPD, pneumonia, tuberculosis, pulmonary fibrosis, lung cancer, sleep apnoea, spirometry and lung tests explained in depth, treatment guides, medicines, advances and history. Sourced, written by a doctor.",
               foot="An encyclopedia of respiratory medicine and lung health for the general public. It does not provide diagnosis or individual medical advice.",
               help="A cough that will not go away, breathlessness on walking, wheezing or snoring with pauses? Talk to your <b>family doctor</b>. For severe or sudden breathlessness, blue lips, chest pain on breathing or coughing up a lot of blood, call <b>emergency services</b> at once. <a href=\"@@BASE@@faq/breathing-warning-signs/\" style=\"display:inline\">Warning signs</a>",
               sec="Sections", proj="Project", net="Sister sites", read="Read →", upd="Updated", refs="Sources",
               err="Spotted a mistake? Write to", by="Text: Alejandro Rosàs, family physician",
               author="Created by Alejandro Rosàs, a family physician with over 38 years in primary care and a specialist in Preventive Medicine and Public Health (licence 28574, Barcelona).",
               lic='© 2026 Alejandro Rosàs · Content licensed under <a href="https://creativecommons.org/licenses/by-nc/4.0/" rel="license noopener" style="display:inline">CC BY-NC 4.0</a>, except images, which keep the licence shown on each',
               more="In this section", home="Home", explore="Explore", alltopics="All topics →", toc="In this article",
               disclaimer="General information only. It does not replace advice from a health professional. For severe or sudden breathlessness, blue lips or chest pain on breathing, call emergency services.",
               posts="Latest posts", allposts="All posts", locale="en_GB"),
}
NETWORK = [("Medicapedia", "https://medicapedia.org"), ("Farmacos.ai", "https://farmacos.ai"), ("Cardiolopedia", "https://cardiolopedia.com"), ("Neurolopedia", "https://neurolopedia.com"), ("Hormonapedia", "https://hormonapedia.com"), ("Oncolopedia", "https://oncolopedia.com"),
           ("Geneticapedia", "https://geneticapedia.com"), ("Psycholopedia", "https://psycholopedia.com"), ("Enciclopedias.si", "https://enciclopedias.si")]
MONTHS = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
MONTHS_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def fdate(d, lang):
    y, m, dd = d[:4], int(d[5:7]), int(d[8:10])
    return f"{dd} de {MONTHS[m-1]} de {y}" if lang == "es" else f"{dd} {MONTHS_EN[m-1]} {y}"


esc = html.escape


def prefix(path):
    d = path.count("/")
    return "./" if d == 0 else "../" * d


AVAIL = {"es": None, "en": None}


def avail(lang):
    if AVAIL[lang] is None:
        a = set()
        for s in SECTIONS[lang]:
            d = os.path.join(SRC, lang, s[0])
            if os.path.isdir(d) and any(f.endswith(".md") for f in os.listdir(d)):
                a.add(s[0])
        if os.path.exists(os.path.join(SRC, lang, "datos.py")):
            a.update(u for u, _ in EXTRA[lang] if u != "blog")
        bd = os.path.join(SRC, lang, "blog")
        if os.path.isdir(bd) and any(f.endswith(".md") for f in os.listdir(bd)):
            a.add("blog")
        AVAIL[lang] = a
    return AVAIL[lang]


def label(lang, slug):
    for s in SECTIONS[lang]:
        if s[0] == slug:
            return s[1]
    for u, n in EXTRA[lang]:
        if u == slug:
            return n
    return slug


def nav(lang, r):
    base = r + ("en/" if lang == "en" else "")
    t = T[lang]
    tops = list(TOPNAV[lang])
    if lang == "en" and not any(u in avail("en") for u in tops):
        # La versión inglesa aún no tiene secciones: el menú lleva a las secciones en español
        es_of = {s[0]: e[0] for s, e in zip(SECTIONS["en"], SECTIONS["es"])}
        es_of.update({u: e for (u, _), (e, _) in zip(EXTRA["en"], EXTRA["es"])})
        items = "".join(f'<a class="mtop" href="{r}{es_of[u]}/" hreflang="es" title="In Spanish">{esc(label(lang, u))}</a>' for u in tops)
        cols = "".join(f'<div class="mcol"><p class="mh">{esc(h)}</p><ul>' + "".join(f'<li><a href="{r}{es_of[u]}/" hreflang="es">{esc(label(lang, u))} <small>(ES)</small></a></li>' for u in slugs) + '</ul></div>' for h, slugs in MEGA[lang])
        cols += f'<div class="mcol"><p class="mh">Project</p><ul><li><a href="{base}about/">About</a></li><li><a href="{base}editorial-approach/">Editorial approach</a></li></ul></div>'
        return (items + f'<button class="mbtn" type="button" aria-expanded="false" aria-controls="mega">{t["explore"]}</button>'
                f'<div class="mega" id="mega"><div class="mgrid">{cols}</div><p class="mall">The full encyclopedia is currently in Spanish. <a href="{r}temas/" hreflang="es">All topics (ES)</a></p></div>')
    items = "".join(f'<a class="mtop" href="{base}{u}/">{esc(label(lang, u))}</a>' for u in tops if u in avail(lang))
    cols = ""
    for h, slugs in MEGA[lang]:
        lis = "".join(f'<li><a href="{base}{u}/">{esc(label(lang, u))}</a></li>' for u in slugs if u in avail(lang))
        if lis:
            cols += f'<div class="mcol"><p class="mh">{esc(h)}</p><ul>{lis}</ul></div>'
    if not cols:
        return items
    return (items + f'<button class="mbtn" type="button" aria-expanded="false" aria-controls="mega">{t["explore"]}</button>'
            f'<div class="mega" id="mega"><div class="mgrid">{cols}</div><p class="mall"><a href="{base}{"temas" if lang == "es" else "topics"}/">{t["alltopics"]}</a></p></div>')


def page(lang, path, title, desc, body, *, ldtype="WebPage", extra_ld=None, full_title=False, alt=None, og_type="website", og_img=None):
    t = T[lang]
    r = prefix(path)
    base = r + ("en/" if lang == "en" else "")
    url = SITE + path
    if alt is None:
        rel = path[3:] if lang == "en" else path
        if lang == "es":
            alt = ("en/" + PAIR[rel]) if rel in PAIR else None
            seg = PAIR.get(rel, "").strip("/").split("/")[0]
            proj = [u for u, _ in PROJECT["en"]]
            if alt and seg and seg not in avail("en") and seg not in proj and seg != "topics":
                alt = None
        else:
            inv = {v: k for k, v in PAIR.items()}
            alt = inv.get(rel)
    es_url, en_url = (path, alt) if lang == "es" else (alt, path)
    hreflang = ""
    if es_url is not None and en_url is not None:
        hreflang = (f'<link rel="alternate" hreflang="es" href="{SITE}{es_url}"><link rel="alternate" hreflang="en" href="{SITE}{en_url}">'
                    f'<link rel="alternate" hreflang="x-default" href="{SITE}{es_url}">')
    other_href = r + (en_url if lang == "es" else es_url) if (es_url is not None and en_url is not None) else r + ("en/" if lang == "es" else "")
    has_pair = es_url is not None and en_url is not None
    lang_title = t['other_full'] if has_pair else ("English: esta página solo existe en español; el enlace lleva a la portada en inglés" if lang == "es" else "Español: this page is only in English; the link goes to the Spanish home page")
    ft = title if full_title else f"{title} · {NAME}"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": SITE + "#org", "name": NAME, "url": SITE, "logo": SITE + "assets/favicon.svg"},
        {"@type": "WebSite", "@id": SITE + "#web", "name": NAME, "url": SITE, "inLanguage": ["es", "en"], "publisher": {"@id": SITE + "#org"}},
        dict({"@type": ldtype, "@id": url + "#page", "url": url, "name": title, "description": desc, "inLanguage": lang,
              "isPartOf": {"@id": SITE + "#web"}, "dateModified": TODAY}, **(extra_ld or {}))]}
    sections_links = "".join(f'<a href="{base}{s[0]}/">{esc(s[1])}</a>' for s in SECTIONS[lang] if s[0] in avail(lang)) + "".join(f'<a href="{base}{u}/">{esc(n)}</a>' for u, n in EXTRA[lang] if u in avail(lang))
    if lang == "en" and not sections_links:
        sections_links = "".join(f'<a href="{r}{es[0]}/" hreflang="es">{esc(en[1])} <small>(ES)</small></a>' for es, en in zip(SECTIONS["es"], SECTIONS["en"])) + "".join(f'<a href="{r}{es}/" hreflang="es">{esc(n)} <small>(ES)</small></a>' for (es, _), (_, n) in zip(EXTRA["es"], EXTRA["en"]))
    proj_links = "".join(f'<a href="{base}{u}/">{esc(n)}</a>' for u, n in PROJECT[lang])
    net_links = "".join(f'<a href="{u}" rel="noopener">{n}</a>' for n, u in NETWORK)
    rss = f'<link rel="alternate" type="application/rss+xml" title="{NAME}" href="{base}blog/feed.xml">' if "blog" in avail(lang) else ""
    noindex = '<meta name="robots" content="noindex">' if path.endswith("404.html") else ""
    canon = "" if noindex else f'<link rel="canonical" href="{url}">'
    ogi = SITE + "assets/img/" + og_img + ".jpg" if og_img else SITE + "assets/og-pulmonopedia.jpg"
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(ft)}</title>
<meta name="description" content="{esc(desc)}">{noindex}
{canon}
{hreflang}
<meta property="og:title" content="{esc(ft)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="{og_type}"><meta property="og:site_name" content="{NAME}"><meta property="og:url" content="{url}"><meta property="og:locale" content="{t['locale']}"><meta name="twitter:card" content="summary_large_image"><meta property="og:image" content="{ogi}">
<meta name="theme-color" content="#1f5f8b">
{rss}
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{r}assets/fonts/source-sans-3-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/fonts.css?v={V}">
<link rel="stylesheet" href="{r}assets/site.css?v={V}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<header class="top"><div class="wrap">
  <a class="brand" href="{base}" aria-label="{NAME}"><span class="sym" aria-hidden="true"><img src="{r}assets/favicon.svg" alt="" width="26" height="26" style="display:block"></span>{NAME}</a>
  <button class="burger" type="button" aria-expanded="false" aria-controls="menu">{t['menu']}</button>
  <nav class="menu" id="menu" aria-label="{t['sec']}">{nav(lang, r)}</nav>
  <a class="lang" href="{other_href}" hreflang="{t['otherlang']}" lang="{t['otherlang']}" aria-label="{lang_title}" title="{lang_title}">{t['other']}</a>
</div></header>

<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
  <div class="cols">
    <div><a class="brand" href="{base}"><span class="sym" aria-hidden="true"><img src="{r}assets/favicon.svg" alt="" width="26" height="26" style="display:block"></span>{NAME}</a><p style="margin-top:10px">{t['foot']}</p><div class="help">{t['help'].replace('@@BASE@@', base)}</div></div>
    <div><h2 class="fh">{t['sec']}</h2>{sections_links}</div>
    <div><h2 class="fh">{t['proj']}</h2>{proj_links}</div>
    <div><h2 class="fh">{t['net']}</h2>{net_links}</div>
  </div>
  <p style="margin:22px 0 0">{t['author']} <a style="display:inline" href="{base}{PROJECT[lang][0][0]}/">{PROJECT[lang][0][1]}</a></p><p style="margin:6px 0 0">{t['tagline']}</p><p style="margin:6px 0 0">{t['lic']}</p>
</div></footer>
<script src="{r}assets/app.js?v={V}" defer></script>
</body>
</html>
"""


def write(path, content):
    fp = os.path.join(OUT, path if path.endswith(".html") or "." in os.path.basename(path) else os.path.join(path, "index.html"))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "w", encoding="utf-8") as f:
        f.write(content)


def read_md(fp):
    raw = open(fp, encoding="utf-8").read()
    meta = {}
    if raw.startswith("---"):
        head, raw = raw[3:].split("\n---", 1)
        for line in head.strip().splitlines():
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, raw.strip()


IMG = json.load(open(os.path.join(SRC, "imagenes.json"), encoding="utf-8")) if os.path.exists(os.path.join(SRC, "imagenes.json")) else {}


# Autores limpios para créditos importados de Wikimedia con cadenas técnicas: (autor, obra original de)
ART_FIX = {}
ART_EN = {}


def credit(key, lang="es", plain=False):
    c = IMG.get(key)
    if not c:
        return ""
    art = re.sub(r"\s+", " ", c.get("artist") or "").strip()
    if key in ART_FIX:
        a, orig = ART_FIX[key]
        if lang != "es":
            a, orig = ART_EN.get(a, a), (ART_EN.get(orig, orig) if orig else None)
        art = a + ((", a partir de " if lang == "es" else ", after ") + orig if orig else "")
    if len(art) > 80:
        art = art[:77].rsplit(" ", 1)[0] + "…"
    lic_t = c.get("license") or ""
    if lang == "es":
        art = art.replace("Unknown author", "Autor desconocido").replace("Unknown", "Desconocido")
        lic_t = {"Public domain": "Dominio público", "No restrictions": "Sin restricciones", "Copyrighted free use": "Uso libre con copyright"}.get(lic_t, lic_t)
    src = c.get("source", "Wikimedia Commons")
    if plain:
        return f'{"Imagen" if lang == "es" else "Image"}: {art} · {lic_t} · {src}'
    lic = f'<a href="{esc(c["license_url"])}" rel="license noopener">{esc(lic_t)}</a>' if c.get("license_url") else esc(lic_t)
    return f'<span class="credit">{"Imagen" if lang == "es" else "Image"}: {esc(art)} · {lic} · <a href="{esc(c["page"])}" rel="noopener">{esc(src)}</a></span>'


def has_img(key):
    return bool(key) and os.path.exists(os.path.join(ROOT, "assets", "img", key + ".jpg"))


def isrc(key, r="@@R@@"):
    return f"{r}assets/img/{key}.jpg"


def figure(key, alt, cap, lang, cls="fig"):
    if not has_img(key):
        return ""
    c = IMG.get(key, {})
    wh = f' width="{c["w"]}" height="{c["h"]}"' if c.get("w") else ""
    return f'<figure class="{cls}"><img src="{isrc(key)}" alt="{esc(alt)}"{wh} loading="lazy" decoding="async"><figcaption>{esc(cap)} {credit(key, lang)}</figcaption></figure>'


def figs(text, lang):
    def rep(m):
        parts = [x.strip() for x in m.group(1).split("|")]
        return "\n" + figure(parts[0], parts[1], parts[2] if len(parts) > 2 else "", lang) + "\n"
    return re.sub(r"^!fig (.+)$", rep, text, flags=re.M)


def md(text, lang):
    text = figs(text, lang)
    h = markdown.markdown(text, extensions=["tables", "attr_list", "sane_lists", "toc"], extension_configs={"toc": {"slugify": lambda s, sep: __import__("build_extra").slugify(s)}})
    ref = T[lang]["refs"]
    h = re.sub(rf'(<h2[^>]*>{ref}</h2>\s*)<ol>', r'\1<ol class="refs">', h)
    h = re.sub(r"<table>", '<div class="table-scroll"><table>', h).replace("</table>", "</table></div>")
    h = re.sub(r'<a href="(https?://[^"]+)">', r'<a href="\1" rel="noopener">', h)
    # cajas: párrafos que empiezan por «Importante:» o «Acude a urgencias»
    h = re.sub(r'<p><strong>(Señales de alarma|Acude a urgencias|Actúa inmediatamente|Importante|Warning signs|Act immediately|Important)([^<]*)</strong>', r'<p class="disclaim alarm"><strong>\1\2</strong>', h)
    h = re.sub(r'<p><strong>(En resumen|In brief)</strong></p>\s*(<ul>.*?</ul>)', r'<aside class="resumen"><p class="resh">\1</p>\2</aside>', h, count=1, flags=re.S)
    return h


def toc(h, lang):
    hs = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', h)
    if len(hs) < 3:
        return ""
    return f'<nav class="toc" aria-label="{T[lang]["toc"]}"><p class="toch">{T[lang]["toc"]}</p><ol>' + "".join(f'<li><a href="#{i}">{re.sub("<[^>]+>", "", x)}</a></li>' for i, x in hs) + "</ol></nav>"


def strip_tags(h):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).strip()


def load_section(lang, slug):
    d = os.path.join(SRC, lang, slug)
    items = []
    if not os.path.isdir(d):
        return items
    for fn in sorted(os.listdir(d)):
        if fn.endswith(".md"):
            meta, body = read_md(os.path.join(d, fn))
            meta["slug"] = fn[3:-3] if re.match(r"\d\d-", fn) else fn[:-3]
            meta["num"] = fn[:2] if re.match(r"\d\d-", fn) else fn[:-3]
            meta["body"] = body
            meta["sec"] = slug
            items.append(meta)
    return items


_GLOS = {}
_GLOS_SKIP = {"pulmón", "lung", "sangre", "blood", "célula", "cell", "neumología", "respiratory medicine", "aire", "air"}


def glos_terms(lang):
    if lang not in _GLOS:
        import runpy
        from build_extra import slugify as _sl
        fp = os.path.join(SRC, lang, "datos.py")
        terms = []
        if os.path.exists(fp):
            for term, d in runpy.run_path(fp)["GLOSARIO"]:
                if term.lower() in _GLOS_SKIP or len(term) < 3:
                    continue
                plain = html.unescape(re.sub(r"<[^>]+>", "", d)).strip()
                if len(plain) > 160:
                    plain = plain[:157].rsplit(" ", 1)[0] + "…"
                terms.append((term, _sl(term), plain))
        terms.sort(key=lambda x: -len(x[0]))
        _GLOS[lang] = terms
    return _GLOS[lang]


def glos_link(h, lang, gl_prefix, maxn=12):
    """Enlaza la primera aparición de cada término del glosario en párrafos y listas."""
    gl = gl_prefix + ("glosario/" if lang == "es" else "glossary/")
    terms = glos_terms(lang)
    if not terms:
        return h
    parts = re.split(r"(<[^>]+>)", h)
    block = {"a": 0, "h": 0, "skip": 0}
    inside = 0
    used = set()
    n = 0
    for i, part in enumerate(parts):
        if part.startswith("<"):
            m = re.match(r"</?\s*([a-zA-Z0-9]+)", part)
            tag = m.group(1).lower() if m else ""
            dlt = -1 if part.startswith("</") else 1
            if tag == "a": block["a"] += dlt
            elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"): block["h"] += dlt
            elif tag in ("table", "figcaption", "code", "pre", "aside", "blockquote", "summary", "strong"): block["skip"] += dlt
            elif tag in ("p", "li") and not part.endswith("/>"): inside += dlt
            continue
        if n >= maxn or inside <= 0 or any(v > 0 for v in block.values()) or not part.strip():
            continue
        reps = []
        for term, slug, plain in terms:
            if slug in used or n >= maxn:
                continue
            mm = re.search(r"(?<![\w-])(" + re.escape(term) + r")(?![\w-])", part, re.I)
            if not mm or "\x00" in part[mm.start():mm.end()]:
                continue
            reps.append(f'<a class="gl" href="{gl}#{slug}" title="{esc(plain)}">{mm.group(1)}</a>')
            part = part[:mm.start()] + f"\x00{len(reps)-1}\x00" + part[mm.end():]
            used.add(slug)
            n += 1
        parts[i] = re.sub(r"\x00(\d+)\x00", lambda m2: reps[int(m2.group(1))], part)
    return "".join(parts)


def related(item, allitems, lang, base):
    """Lecturas relacionadas: campo «rel» con rutas sección/slug separadas por comas."""
    out = []
    idx = {f'{i["sec"]}/{i["slug"]}': i for i in allitems}
    for k in [x.strip() for x in item.get("rel", "").split(",") if x.strip()]:
        if k in idx:
            out.append(idx[k])
    if not out:
        return ""
    return (f'<div class="box"><h4>{"Lecturas relacionadas" if lang == "es" else "Related reading"}</h4><ul>'
            + "".join(f'<li><a href="{base}{o["sec"]}/{o["slug"]}/">{esc(o["title"])}</a></li>' for o in out) + "</ul></div>")


ENL = runpy.run_path(os.path.join(SRC, "enlaces.py")) if os.path.exists(os.path.join(SRC, "enlaces.py")) else {}


def red_links(lang, sec, item):
    """Recuadros hacia Medicapedia (historia de la enfermedad) y Farmacos.ai (fichas de fármacos)."""
    if not ENL:
        return "", ""
    en = lang == "en"
    k = f'{sec[0]}/{item["slug"]}'
    if en:
        inv = {v: kk for kk, v in PAIR.items()}
        k = inv.get(k + "/", "").rstrip("/")
    box = callout = ""
    med = ENL["MEDICA"].get(k, [])
    if med:
        if en:
            lis = "".join(f'<li><a href="https://medicapedia.org/en/enf/{m}.html" target="_blank" rel="noopener">{esc(ENL["MEDICA_EN"].get(m, ENL["MEDICA_T"][m]))}</a> ↗</li>' for m in med)
            box += f'<div class="box red-med"><h4>On Medicapedia</h4><ul>{lis}</ul></div>'
            callout += (f'<section class="redbox med"><p class="red-ey">History · Medicapedia</p><h2 class="red-h">The history of this condition</h2>'
                        f'<p>How it was described, who studied it and how its treatment has changed over the centuries, on Medicapedia, our sister encyclopedia of the history of medicine.</p><ul class="red-list">{lis}</ul></section>')
        else:
            lis = "".join(f'<li><a href="https://medicapedia.org/enf/{m}.html" target="_blank" rel="noopener">{esc(ENL["MEDICA_T"][m])}</a> ↗</li>' for m in med)
            box += f'<div class="box red-med"><h4>En Medicapedia</h4><ul>{lis}</ul></div>'
            callout += (f'<section class="redbox med"><p class="red-ey">Historia · Medicapedia</p><h2 class="red-h">La historia de esta enfermedad</h2>'
                        f'<p>Cómo se describió, quién la estudió y cómo ha cambiado su tratamiento a lo largo de los siglos, en Medicapedia, nuestra enciclopedia hermana de historia de la medicina.</p><ul class="red-list">{lis}</ul></section>')
    mf = ENL.get("MEDICA_F", {}).get(k, [])
    if mf and not en:
        lis = "".join(f'<li><a href="https://medicapedia.org/f/{m}.html" target="_blank" rel="noopener">{esc(ENL["MEDICA_FT"][m])}</a> ↗</li>' for m in mf)
        box += f'<div class="box red-med"><h4>Historia de los fármacos</h4><ul>{lis}</ul></div>'
        callout += (f'<section class="redbox med"><p class="red-ey">Historia · Medicapedia</p><h2 class="red-h">La historia de estos fármacos</h2>'
                    f'<p>Cómo se descubrió cada medicamento y cómo cambió el tratamiento, en Medicapedia, nuestra enciclopedia hermana de historia de la medicina.</p><ul class="red-list">{lis}</ul></section>')
    fa = ENL["FARMA"].get(k, [])
    if fa:
        if en:
            lis = "".join(f'<li><a href="https://farmacos.ai/en/drugs/{ENL["DRUG_EN"][m]}" target="_blank" rel="noopener">{esc(ENL["DRUG_EN_T"][ENL["DRUG_EN"][m]])}</a> ↗</li>' for m in fa)
            box += f'<div class="box red-fa"><h4>Drug pages on Farmacos.ai</h4><ul>{lis}</ul></div>'
            callout += (f'<section class="redbox fa"><p class="red-ey">Medicines · Farmacos.ai</p><h2 class="red-h">Drug information pages</h2>'
                        f'<p>What each medicine is for, how to take it, side effects and interactions, based on the official product information, on Farmacos.ai.</p><ul class="red-list">{lis}</ul></section>')
        else:
            lis = "".join(f'<li><a href="https://farmacos.ai/es/farmacos/{m}" target="_blank" rel="noopener">{esc(ENL["DRUG"][m])}</a> ↗</li>' for m in fa)
            box += f'<div class="box red-fa"><h4>Fichas en Farmacos.ai</h4><ul>{lis}</ul></div>'
            callout += (f'<section class="redbox fa"><p class="red-ey">Medicamentos · Farmacos.ai</p><h2 class="red-h">Fichas de los fármacos</h2>'
                        f'<p>Para qué sirve cada medicamento, cómo se toma, efectos adversos e interacciones, con la ficha técnica oficial, en Farmacos.ai.</p><ul class="red-list">{lis}</ul></section>')
    return box, callout


ES_OF_EN = {}


def en_links(text, es_sec):
    """Fichas inglesas escritas con rutas españolas: apuntan a la ficha inglesa si existe y, si no, a la española."""
    secs = {s[0] for s in SECTIONS["es"]} | {u for u, _ in EXTRA["es"]}

    def target(es_path):
        en = PAIR.get(es_path)
        top = es_path.split("/")[0]
        if en and (en.split("/")[0] in avail("en")):
            return "../../" + en
        return "../../../" + es_path

    def rep2(m):
        a, b, h = m.group(1), m.group(2), m.group(3) or ""
        if a not in secs:
            return m.group(0)
        return "](" + target(f"{a}/{b}/" if b else f"{a}/") + h + ")"

    text = re.sub(r"\]\(\.\./\.\./([a-z0-9-]+)/(?:([a-z0-9-]+)/)?(#[^)]*)?\)", rep2, text)
    text = re.sub(r"\]\(\.\./([a-z0-9-]+)/(#[^)]*)?\)", lambda m: "](" + target(f"{es_sec}/{m.group(1)}/") + (m.group(2) or "") + ")", text)
    return text


def to_en(text):
    """Convierte rutas relativas españolas (../enfermedades/asma/) a sus equivalentes ingleses, si existen."""
    def rep(m):
        pre, a, b = m.group(1), m.group(2), m.group(3)
        if b:
            en = PAIR.get(f"{a}/{b}/")
            return pre + en if en else m.group(0)
        en = PAIR.get(f"{a}/")
        return pre + en if en else m.group(0)
    return re.sub(r"((?:\.\./)+)([a-z0-9-]+)/(?:([a-z0-9-]+)/)?", rep, text)


def en_rel(rel):
    out = []
    for k in [x.strip() for x in rel.split(",") if x.strip()]:
        en = PAIR.get(k + "/")
        if en:
            out.append(en.rstrip("/"))
    return ", ".join(out)


def article_page(lang, sec, item, siblings, search, allitems):
    t = T[lang]
    if lang == "en" and not item.get("_mapped"):
        es_sec = ES_OF_EN.get(sec[0], sec[0])
        item["body"] = en_links(item["body"], es_sec)
        item["rel"] = en_rel(item.get("rel", ""))
        item["_mapped"] = True
    lp = "en/" if lang == "en" else ""
    path = f"{lp}{sec[0]}/{item['slug']}/"
    r = prefix(path)
    base = r + lp
    body_html = glos_link(md(item["body"], lang), lang, r + lp)
    red_box, red_call = red_links(lang, sec, item)
    if red_call:
        i = body_html.rfind('<h2 id="fuentes"')
        body_html = body_html[:i] + red_call + body_html[i:] if i >= 0 else body_html + red_call
    disc = f'<p class="disclaim">{t["disclaimer"]}</p>' if item.get("health") == "si" else ""
    hero = ficha = ""
    if item.get("vida"):
        rows = ([("Vida", "vida"), ("País", "pais"), ("Campo", "campo"), ("Aportación clave", "aporte"), ("Reconocimientos", "premio")] if lang == "es" else
                [("Life", "vida"), ("Country", "pais"), ("Field", "campo"), ("Key contribution", "aporte"), ("Honours", "premio")])
        img = f'<img src="{isrc(item["img"])}" alt="{esc(item["title"])}" loading="lazy">' if has_img(item.get("img")) else ""
        cred = f'<p class="fcred">{credit(item["img"], lang)}</p>' if has_img(item.get("img")) else ""
        ficha = f'<div class="box ficha">{img}<h4>{esc(item["title"])}</h4><dl>' + "".join(f'<dt>{a}</dt><dd>{esc(item[k])}</dd>' for a, k in rows if item.get(k)) + f'</dl>{cred}</div>'
    elif item.get("img"):
        hero = figure(item["img"], item.get("img_alt", item["title"]), item.get("img_pie", ""), lang, "fig hero")
    # Barra lateral corta: primero las fichas del mismo grupo, como máximo 8, y un enlace al catálogo completo
    others = [s for s in siblings if s["slug"] != item["slug"]]
    same = [s for s in others if s.get("grupo") and s.get("grupo") == item.get("grupo")]
    pick = (same + [s for s in others if s not in same])[:8]
    sib = "".join(f'<li><a href="{base}{sec[0]}/{s["slug"]}/">{esc(s["title"])}</a></li>' for s in pick)
    if len(others) > len(pick):
        sib += f'<li class="all"><a href="{base}{sec[0]}/"><b>{"Ver las" if lang == "es" else "See all"} {len(siblings)} →</b></a></li>'
    crumbs = f'<nav class="crumbs" aria-label="breadcrumb"><a href="{base}">{t["home"]}</a> › <a href="{base}{sec[0]}/">{esc(sec[1])}</a></nav>'
    upd = item.get("updated", TODAY)
    byline = f'<p class="byline"><a href="{base}{PROJECT[lang][0][0]}/">{t["by"]}</a> · {t["upd"]}: <time datetime="{upd}">{fdate(upd, lang)}</time></p>'
    body = f"""<header class="phead wrap">{crumbs}<span class="eyebrow">{esc(sec[1])}</span><h1>{esc(item['title'])}</h1><p class="lead">{esc(item['desc'])}</p>{byline}</header>
<div class="wrap article{' has-ficha' if ficha else ''}"><article class="prose">{disc}{hero}{toc(body_html, lang)}{body_html}<p class="meta">{t['err']} <a href="mailto:{MAIL}">{MAIL}</a></p></article>
<aside class="aside">{ficha}{related(item, allitems, lang, base)}{red_box}<div class="box"><h4>{t['more']}: {esc(sec[1])}</h4><ul>{sib}</ul></div></aside></div>"""
    body = body.replace("@@R@@", r)
    ldtype = "MedicalWebPage" if item.get("health") == "si" else "Article"
    extra = {"headline": item["title"], "author": {"@type": "Person", "@id": SITE + "quien-esta-detras/#autor", "name": "Alejandro Rosàs", "url": SITE + "quien-esta-detras/",
             "jobTitle": "Médico de familia" if lang == "es" else "Family physician", "hasCredential": "Medicina Preventiva y Salud Pública"}, "datePublished": upd}
    if has_img(item.get("img")):
        extra["image"] = SITE + "assets/img/" + item["img"] + ".jpg"
    if ldtype == "MedicalWebPage" and item.get("revisado"):
        extra["lastReviewed"] = item["revisado"]  # solo si consta una revisión real en el campo «revisado»
    write(path, page(lang, path, item["title"], item["desc"], body, ldtype=ldtype, extra_ld=extra, og_type="article", alt=item.get("alt"),
                     og_img=item.get("img") if has_img(item.get("img")) else None))
    search.append({"t": item["title"], "d": item["desc"], "u": path[len(lp):], "k": sec[1], "n": strip_tags(body_html.replace("@@R@@", ""))[:600]})


def card_img(key, r, w=640, h=360):
    if not has_img(key):
        return ""
    return f'<span class="cimg"><img src="{isrc(key, r)}" alt="" width="{w}" height="{h}" loading="lazy" decoding="async"></span>'


def section_index(lang, sec, items, search):
    t = T[lang]
    lp = "en/" if lang == "en" else ""
    path = f"{lp}{sec[0]}/"
    r = prefix(path)
    groups = {}
    order = []
    for it in items:
        g = it.get("grupo", "")
        if g not in groups:
            groups[g] = []; order.append(g)
        groups[g].append(it)

    def card(i, it):
        sub = f'<span class="tag">{esc(it["vida"])}</span>' if it.get("vida") else (f'<span class="tag">{esc(it["grupo"])}</span>' if it.get("grupo") else "")
        return f'<a class="card{" person" if it.get("vida") else ""}" href="./{it["slug"]}/">{card_img(it.get("img"), r)}{sub}<h3>{esc(it["title"])}</h3><p>{esc(it["desc"])}</p><span class="more">{t["read"]}</span></a>'
    if len(order) > 1:
        chips = "".join(f'<a class="tchip" href="#{__import__("build_extra").slugify(g)}">{esc(g)} <small>{len(groups[g])}</small></a>' for g in order)
        grids = "".join(f'<h2 id="{__import__("build_extra").slugify(g)}" class="gh">{esc(g)}</h2><div class="grid">' + "".join(card(i, it) for i, it in enumerate(groups[g], 1)) + "</div>" for g in order)
        content = f'<div class="tchips" style="margin:0 0 18px">{chips}</div>{grids}'
    else:
        content = '<div class="grid">' + "".join(card(i, it) for i, it in enumerate(items, 1)) + "</div>"
    body = f"""<header class="phead wrap"><span class="eyebrow">{esc(sec[1])}</span><h1>{esc(sec[2])}</h1><p class="lead">{esc(sec[3])}</p></header>
<section class="wrap section" style="padding-top:0">{content}</section>"""
    write(path, page(lang, path, sec[2], sec[3], body, ldtype="CollectionPage", og_img=sec[4] if has_img(sec[4]) else None))
    search.append({"t": sec[2], "d": sec[3], "u": path[len(lp):], "k": sec[1], "n": " ".join(i["title"] for i in items)})


def topics_page(lang, allsec, search):
    lp = "en/" if lang == "en" else ""
    slug = "temas" if lang == "es" else "topics"
    path = f"{lp}{slug}/"
    r = prefix(path)
    title = "Todos los temas" if lang == "es" else "All topics"
    desc = ("Todas las secciones de Pulmonopedia: enfermedades, pruebas, tratamientos, guías de actuación, fármacos, novedades, valores normales, el pulmón, personajes, historia y cuidado de los pulmones." if lang == "es"
            else "Every section of Pulmonopedia.")
    word = "artículos" if lang == "es" else "articles"
    cards = "".join(f'<a class="card" href="../{s[0]}/">{card_img(s[4], r)}<span class="tag">{esc(s[1])}</span><h3>{esc(s[2])}</h3><p>{esc(s[3])}</p><span class="more">{len(allsec.get(s[0], []))} {word} →</span></a>'
                    for s in SECTIONS[lang] if allsec.get(s[0]))
    body = f"""<header class="phead wrap"><span class="eyebrow">{"Mapa del sitio" if lang == "es" else "Site map"}</span><h1>{title}</h1><p class="lead">{desc}</p></header>
<section class="wrap section" style="padding-top:0"><div class="grid">{cards}</div></section>"""
    write(path, page(lang, path, title, desc, body, ldtype="CollectionPage"))
    search.append({"t": title, "d": desc, "u": path[len(lp):], "k": title, "n": ""})


def simple_page(lang, slug, search):
    lp = "en/" if lang == "en" else ""
    meta, body = read_md(os.path.join(SRC, lang, "pages", slug + ".md"))
    path = f"{lp}{slug}/"
    h = md(body, lang).replace("@@R@@", prefix(path))
    out = f"""<header class="phead wrap"><span class="eyebrow">{esc(meta.get('eyebrow', ''))}</span><h1>{esc(meta['title'])}</h1><p class="lead">{esc(meta['desc'])}</p></header>
<div class="wrap narrow prose">{h}</div>"""
    write(path, page(lang, path, meta["title"], meta["desc"], out))
    search.append({"t": meta["title"], "d": meta["desc"], "u": path[len(lp):], "k": meta.get("eyebrow", ""), "n": strip_tags(h)[:400]})
    return meta


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUT, "assets"))
    for f in os.listdir(os.path.join(ROOT, "static")):
        shutil.copy(os.path.join(ROOT, "static", f), OUT)
    import build_extra
    bd = os.path.join(SRC, "en", "blog")
    if os.path.isdir(bd):
        for fn in os.listdir(bd):
            if fn.endswith(".md"):
                m = re.search(r"^es:\s*(\S+)", open(os.path.join(bd, fn), encoding="utf-8").read().split("\n---", 1)[0], re.M)
                if m:
                    PAIR[f"blog/{m.group(1)}/"] = f"blog/{fn[11:-3]}/"
    for (a, *_), (b, *_) in zip(SECTIONS["es"], SECTIONS["en"]):
        ES_OF_EN[b] = a
        en_items = {i["num"]: i["slug"] for i in load_section("en", b)}
        for i in load_section("es", a):
            if i["num"] in en_items:
                PAIR[f"{a}/{i['slug']}/"] = f"{b}/{en_items[i['num']]}/"
    for lang in ("es", "en"):
        search = []
        allsec = {}
        allitems = []
        for sec in SECTIONS[lang]:
            allsec[sec[0]] = load_section(lang, sec[0])
            allitems += allsec[sec[0]]
        for sec in SECTIONS[lang]:
            items = allsec[sec[0]]
            if not items:
                continue
            section_index(lang, sec, items, search)
            for it in items:
                article_page(lang, sec, it, items, search, allitems)
        if any(allsec.values()):
            topics_page(lang, allsec, search)
        if lang == "es":
            globals()["ALLSEC_ES"] = allsec
        build_extra.build(lang, globals(), allsec, search)
        if lang == "es":
            SEARCH_ES = list(search)
        if lang == "en" and not any(allsec.values()):
            search = search + SEARCH_ES  # la edición inglesa busca también en los artículos en español
        with open(os.path.join(OUT, "assets", f"search-{lang}.json"), "w", encoding="utf-8") as f:
            json.dump(search, f, ensure_ascii=False)
    urls = []
    for dp, dn, fn in os.walk(OUT):
        for f in fn:
            if f == "index.html":
                urls.append(os.path.relpath(os.path.join(dp, f), OUT).replace("\\", "/")[:-10])
    urls.sort(key=lambda u: (u.startswith("en/"), u.count("/"), u))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"<url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
    open(os.path.join(OUT, "589e117238b418ae64343cbffd9ead88.txt"), "w").write("589e117238b418ae64343cbffd9ead88")  # clave IndexNow
    print(len(urls), "páginas")
    # Exámenes tipo test (5 preguntas gratuitas + enlace a Medpedia). No quitar: si no, el examen desaparece al regenerar.
    sys.path.insert(0, os.path.join(ROOT, "tools")); import examenes_post; examenes_post.run(OUT)


if __name__ == "__main__":
    main()
