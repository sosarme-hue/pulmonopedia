# Genera bloques.json para el instalador de Medicapedia (_neurolopedia): recuadros «Hoy · Neurolopedia» en enf/ y f/ (es, en, ca).
import runpy, json, sys, html
from collections import defaultdict
d = runpy.run_path("src/enlaces.py")
T = {
"enfermedades/ataque-isquemico-transitorio": ("Ataque isquémico transitorio", "Transient ischaemic attack", "Atac isquèmic transitori"),
"enfermedades/ataxias": ("Ataxias", "Ataxias", "Atàxies"),
"enfermedades/atrofia-muscular-espinal": ("Atrofia muscular espinal", "Spinal muscular atrophy", "Atròfia muscular espinal"),
"enfermedades/cefalea-en-racimos": ("Cefalea en racimos", "Cluster headache", "Cefalea en raïms"),
"enfermedades/cefalea-tensional": ("Cefalea tensional", "Tension-type headache", "Cefalea tensional"),
"enfermedades/ciatica-y-radiculopatias": ("Ciática y radiculopatías", "Sciatica and radiculopathy", "Ciàtica i radiculopaties"),
"enfermedades/demencia-con-cuerpos-de-lewy": ("Demencia con cuerpos de Lewy", "Dementia with Lewy bodies", "Demència amb cossos de Lewy"),
"enfermedades/demencia-frontotemporal": ("Demencia frontotemporal", "Frontotemporal dementia", "Demència frontotemporal"),
"enfermedades/demencia-vascular": ("Demencia vascular", "Vascular dementia", "Demència vascular"),
"enfermedades/deterioro-cognitivo-leve": ("Deterioro cognitivo leve", "Mild cognitive impairment", "Deteriorament cognitiu lleu"),
"enfermedades/distonia": ("Distonía", "Dystonia", "Distonia"),
"enfermedades/distrofias-musculares": ("Distrofias musculares", "Muscular dystrophies", "Distròfies musculars"),
"enfermedades/encefalitis": ("Encefalitis", "Encephalitis", "Encefalitis"),
"enfermedades/enfermedad-de-alzheimer": ("Enfermedad de Alzheimer", "Alzheimer's disease", "Malaltia d'Alzheimer"),
"enfermedades/enfermedad-de-huntington": ("Enfermedad de Huntington", "Huntington's disease", "Malaltia de Huntington"),
"enfermedades/enfermedad-de-parkinson": ("Enfermedad de Parkinson", "Parkinson's disease", "Malaltia de Parkinson"),
"enfermedades/epilepsia": ("Epilepsia", "Epilepsy", "Epilèpsia"),
"enfermedades/esclerosis-lateral-amiotrofica": ("Esclerosis lateral amiotrófica (ELA)", "Amyotrophic lateral sclerosis (ALS)", "Esclerosi lateral amiotròfica (ELA)"),
"enfermedades/esclerosis-multiple": ("Esclerosis múltiple", "Multiple sclerosis", "Esclerosi múltiple"),
"enfermedades/hemorragia-cerebral": ("Hemorragia cerebral", "Intracerebral haemorrhage", "Hemorràgia cerebral"),
"enfermedades/hemorragia-subaracnoidea-y-aneurismas": ("Hemorragia subaracnoidea y aneurismas", "Subarachnoid haemorrhage and aneurysms", "Hemorràgia subaracnoidal i aneurismes"),
"enfermedades/hidrocefalia": ("Hidrocefalia", "Hydrocephalus", "Hidrocefàlia"),
"enfermedades/ictus": ("Ictus", "Stroke", "Ictus"),
"enfermedades/insomnio-cronico": ("Insomnio crónico", "Chronic insomnia", "Insomni crònic"),
"enfermedades/lesion-medular": ("Lesión medular", "Spinal cord injury", "Lesió medul·lar"),
"enfermedades/meningitis": ("Meningitis", "Meningitis", "Meningitis"),
"enfermedades/miastenia-gravis": ("Miastenia gravis", "Myasthenia gravis", "Miastènia gravis"),
"enfermedades/migrana": ("Migraña", "Migraine", "Migranya"),
"enfermedades/narcolepsia": ("Narcolepsia", "Narcolepsy", "Narcolèpsia"),
"enfermedades/neuralgia-del-trigemino": ("Neuralgia del trigémino", "Trigeminal neuralgia", "Neuràlgia del trigemin"),
"enfermedades/neuromielitis-optica": ("Neuromielitis óptica", "Neuromyelitis optica", "Neuromielitis òptica"),
"enfermedades/neuropatia-periferica": ("Neuropatía periférica", "Peripheral neuropathy", "Neuropatia perifèrica"),
"enfermedades/paralisis-cerebral-infantil": ("Parálisis cerebral infantil", "Cerebral palsy", "Paràlisi cerebral infantil"),
"enfermedades/paralisis-facial-periferica": ("Parálisis facial periférica", "Bell's palsy", "Paràlisi facial perifèrica"),
"enfermedades/sindrome-de-guillain-barre": ("Síndrome de Guillain-Barré", "Guillain-Barré syndrome", "Síndrome de Guillain-Barré"),
"enfermedades/sindrome-de-piernas-inquietas": ("Síndrome de piernas inquietas", "Restless legs syndrome", "Síndrome de cames inquietes"),
"enfermedades/sindrome-del-tunel-carpiano": ("Síndrome del túnel carpiano", "Carpal tunnel syndrome", "Síndrome del túnel carpià"),
"enfermedades/temblor-esencial": ("Temblor esencial", "Essential tremor", "Tremolor essencial"),
"enfermedades/traumatismo-craneoencefalico-y-conmocion": ("Traumatismo craneoencefálico y conmoción cerebral", "Traumatic brain injury and concussion", "Traumatisme cranioencefàlic i commoció cerebral"),
"enfermedades/tumores-cerebrales": ("Tumores cerebrales", "Brain tumours", "Tumors cerebrals"),
"enfermedades/vertigo": ("Vértigo posicional paroxístico benigno", "Benign paroxysmal positional vertigo", "Vertigen posicional paroxístic benigne"),
"enfermedades/sindrome-de-tourette": ("Síndrome de Tourette", "Tourette syndrome", "Síndrome de Tourette"),
"enfermedades/malformacion-de-chiari": ("Malformación de Chiari", "Chiari malformation", "Malformació de Chiari"),
"enfermedades/enfermedad-de-creutzfeldt-jakob": ("Enfermedad de Creutzfeldt-Jakob", "Creutzfeldt-Jakob disease", "Malaltia de Creutzfeldt-Jakob"),
"enfermedades/parkinsonismos-atipicos": ("Parkinsonismos atípicos", "Atypical parkinsonism", "Parkinsonismes atípics"),
"enfermedades/enfermedad-de-wilson": ("Enfermedad de Wilson", "Wilson's disease", "Malaltia de Wilson"),
"enfermedades/cefalea-por-abuso-de-medicacion": ("Cefalea por abuso de medicación", "Medication overuse headache", "Cefalea per abús de medicació"),
"enfermedades/neuritis-optica": ("Neuritis óptica", "Optic neuritis", "Neuritis òptica"),
"enfermedades/apnea-del-sueno": ("Apnea del sueño", "Sleep apnoea", "Apnea del son"),
"enfermedades/amnesia-global-transitoria": ("Amnesia global transitoria", "Transient global amnesia", "Amnèsia global transitòria"),
"enfermedades/epilepsias-de-la-infancia": ("Epilepsias de la infancia", "Childhood epilepsies", "Epilèpsies de la infància"),
"enfermedades/herpes-zoster-y-neuralgia-postherpetica": ("Herpes zóster y neuralgia postherpética", "Shingles and postherpetic neuralgia", "Herpes zòster i neuràlgia postherpètica"),
"enfermedades/neurofibromatosis-y-esclerosis-tuberosa": ("Neurofibromatosis y esclerosis tuberosa", "Neurofibromatosis and tuberous sclerosis", "Neurofibromatosi i esclerosi tuberosa"),
"enfermedades/enfermedad-de-meniere": ("Enfermedad de Ménière", "Ménière's disease", "Malaltia de Ménière"),
"enfermedades/diseccion-arterial-cervical": ("Disección arterial cervical", "Cervical artery dissection", "Dissecció arterial cervical"),
"enfermedades/mielitis-transversa": ("Mielitis transversa", "Transverse myelitis", "Mielitis transversa"),
"tratamientos/anticuerpos-anti-amiloide": ("Anticuerpos anti-amiloide", "Anti-amyloid antibodies", "Anticossos antiamiloide"),
"tratamientos/farmacos-antiepilepticos": ("Fármacos antiepilépticos", "Antiseizure medicines", "Fàrmacs antiepilèptics"),
"tratamientos/farmacos-para-la-demencia": ("Fármacos para la demencia", "Medicines for dementia", "Fàrmacs per a la demència"),
"tratamientos/levodopa-y-farmacos-del-parkinson": ("Levodopa y fármacos del párkinson", "Levodopa and Parkinson's medicines", "Levodopa i fàrmacs del Parkinson"),
"tratamientos/neurocirugia": ("Neurocirugía", "Neurosurgery", "Neurocirurgia"),
"tratamientos/prevencion-del-ictus": ("Prevención del ictus", "Stroke prevention", "Prevenció de l'ictus"),
"tratamientos/tratamiento-de-la-espasticidad": ("Tratamiento de la espasticidad", "Treating spasticity", "Tractament de l'espasticitat"),
"tratamientos/tratamiento-de-las-infecciones-del-sistema-nervioso": ("Tratamiento de las infecciones del sistema nervioso", "Treating nervous system infections", "Tractament de les infeccions del sistema nerviós"),
"tratamientos/tratamiento-del-dolor-neuropatico": ("Tratamiento del dolor neuropático", "Treating neuropathic pain", "Tractament del dolor neuropàtic"),
"tratamientos/tratamiento-del-insomnio-y-de-la-narcolepsia": ("Tratamiento del insomnio y de la narcolepsia", "Treating insomnia and narcolepsy", "Tractament de l'insomni i de la narcolèpsia"),
"tratamientos/tratamiento-del-vertigo": ("Tratamiento del vértigo", "Treating vertigo", "Tractament del vertigen"),
"tratamientos/tratamientos-de-la-esclerosis-multiple": ("Tratamientos de la esclerosis múltiple", "Multiple sclerosis treatments", "Tractaments de l'esclerosi múltiple"),
"tratamientos/tratamientos-de-la-migrana": ("Tratamientos de la migraña", "Migraine treatments", "Tractaments de la migranya"),
"tratamientos/trombolisis-y-trombectomia": ("Trombólisis y trombectomía", "Thrombolysis and thrombectomy", "Trombòlisi i trombectomia"),
}
C = "#076b83"; C2 = "#6a4c9c"
STY = ('<style>.neu{background:var(--papel);border:1px solid var(--linea);border-left:5px solid %s;border-radius:16px;padding:18px 22px;margin:26px 0;font-family:var(--ui)}'
 '.neu p.neu-ey{margin:0;font:700 .78rem var(--ui);letter-spacing:.08em;text-transform:uppercase;color:%s}'
 '.neu h2{text-transform:none;letter-spacing:normal;margin:4px 0 6px;font:700 1.3rem var(--disp);color:var(--tinta)}'
 '.neu p{margin:0 0 12px;color:var(--tenue);font-size:.98rem;line-height:1.55}'
 '.neu ul{margin:0 0 4px;padding-left:1.2em}.neu li{margin:4px 0}'
 '.neu-btn{display:inline-block;background:%s;color:#fff!important;padding:9px 16px;border-radius:999px;font:600 .95rem var(--ui);text-decoration:none!important;margin:0 6px 6px 0}'
 '.neu-btn:hover{background:%s}@media(prefers-color-scheme:dark){.neu p.neu-ey{color:#7fd3e4}}</style>') % (C, C, C, C2)
TX = {
 "es": dict(ey="Hoy · Neurolopedia", enf_h="{t}: diagnóstico y tratamiento hoy",
   enf_p="Síntomas, pruebas, tratamientos actuales y qué preguntar en la consulta, con fuentes actualizadas, en Neurolopedia, nuestra enciclopedia hermana de neurología y cerebro.",
   btn="Ver la ficha en Neurolopedia ↗", f_h="Este fármaco hoy en neurología",
   f_p="Cómo se usa hoy este medicamento en las enfermedades del sistema nervioso, en Neurolopedia, nuestra enciclopedia hermana de neurología y cerebro:"),
 "en": dict(ey="Today · Neurolopedia", enf_h="{t}: diagnosis and treatment today",
   enf_p="Symptoms, tests, current treatments and what to ask your doctor, with up-to-date sources, in Neurolopedia, our sister encyclopedia of neurology and the brain (in Spanish).",
   btn="Read it on Neurolopedia (in Spanish) ↗", f_h="This medicine in neurology today",
   f_p="How this medicine is used today for diseases of the nervous system, in Neurolopedia, our sister encyclopedia of neurology and the brain (in Spanish):"),
 "ca": dict(ey="Avui · Neurolopedia", enf_h="{t}: diagnòstic i tractament avui",
   enf_p="Símptomes, proves, tractaments actuals i què preguntar a la consulta, amb fonts actualitzades, a Neurolopedia, la nostra enciclopèdia germana de neurologia i cervell (en castellà).",
   btn="Veure la fitxa a Neurolopedia (en castellà) ↗", f_h="Aquest fàrmac avui en neurologia",
   f_p="Com s'utilitza avui aquest medicament en les malalties del sistema nerviós, a Neurolopedia, la nostra enciclopèdia germana de neurologia i cervell (en castellà):"),
}
I = {"es": 0, "en": 1, "ca": 2}; PRE = {"es": "", "en": "en/", "ca": "ca/"}
e = html.escape
def url(k): return f"https://neurolopedia.com/{k}/"
enf_rev = defaultdict(list); f_rev = defaultdict(list)
for k, v in d["MEDICA"].items():
    for m in v: enf_rev[m].append(k)
for k, v in d["MEDICA_F"].items():
    for m in v: f_rev[m].append(k)
P = {}
for lang, x in TX.items():
    for m, ks in enf_rev.items():
        t = T[ks[0]][I[lang]]
        btns = "".join(f'<a class="neu-btn" href="{url(k)}" target="_blank" rel="noopener">{e(x["btn"]) if len(ks)==1 else e(T[k][I[lang]]) + " ↗"}</a>' for k in ks)
        P[f"{PRE[lang]}enf/{m}.html"] = (f'<section class="neu" aria-label="Neurolopedia">{STY}<p class="neu-ey">{e(x["ey"])}</p>'
            f'<h2>{e(x["enf_h"].format(t=t))}</h2><p>{e(x["enf_p"])}</p>{btns}</section>')
    for m, ks in f_rev.items():
        lis = "".join(f'<li><a href="{url(k)}" target="_blank" rel="noopener">{e(T[k][I[lang]])}</a> ↗</li>' for k in ks)
        P[f"{PRE[lang]}f/{m}.html"] = (f'<section class="neu" aria-label="Neurolopedia">{STY}<p class="neu-ey">{e(x["ey"])}</p>'
            f'<h2>{e(x["f_h"])}</h2><p>{e(x["f_p"])}</p><ul>{lis}</ul></section>')
json.dump({"paginas": P}, open(sys.argv[1], "w"), ensure_ascii=False)
print(len(P), "páginas;", len(enf_rev), "enf,", len(f_rev), "fármacos")
