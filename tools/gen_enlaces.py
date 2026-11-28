import json, sys, pprint, re
S = sys.argv[1]
enf = json.load(open(f"{S}/enf.json")); f = json.load(open(f"{S}/f.json")); import unicodedata
def slug(x): return re.sub(r"[^a-z0-9]+","-",unicodedata.normalize("NFKD",x).encode("ascii","ignore").decode().lower()).strip("-")
FAN = {}
for line in open("/mnt/project-files/farmacos/principios-activos-lista.csv", encoding="utf-8"):
    n, _, t = line.strip().partition(";")
    if t.strip().lower() in ("sí", "si"): FAN[slug(n)] = n[:1].upper() + n[1:]
import subprocess, os
CACHE = f"{S}/fa_check.json"; chk = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
def fa_ok(x):
    if x not in chk:
        out = subprocess.run(["curl", "-s", "-w", "\n%{http_code}", f"https://farmacos.ai/es/farmacos/{x}"], capture_output=True, text=True).stdout
        code = out.rsplit("\n", 1)[-1]; m = re.search(r"<title>([^<:]+)", out)
        chk[x] = m.group(1).strip() if code == "200" and m else None
        json.dump(chk, open(CACHE, "w"), ensure_ascii=False)
    return chk[x]
class _FA:
    def __contains__(self, x): return bool(fa_ok(x))
fa = _FA()
E = {
 "ictus": ["accidente-cerebrovascular", "infarto-cerebral"],
 "ataque-isquemico-transitorio": ["accidente-isquemico-transitorio"],
 "hemorragia-cerebral": ["hemorragia-cerebral", "hemorragia-intracraneal"],
 "hemorragia-subaracnoidea-y-aneurismas": ["hemorragia-subaracnoidea", "aneurisma-cerebral"],
 "migrana": ["migrana"], "cefalea-tensional": ["cefalea-tensional"], "cefalea-en-racimos": ["cefalea-en-racimos"],
 "neuralgia-del-trigemino": ["neuralgia-del-trigemino"],
 "epilepsia": ["epilepsia", "convulsion-epileptica"],
 "vertigo": ["vertigo-posicional-paroxistico-benigno"],
 "deterioro-cognitivo-leve": ["deterioro-cognitivo-leve"],
 "enfermedad-de-alzheimer": ["enfermedad-de-alzheimer", "demencia"],
 "demencia-vascular": ["demencia-vascular"], "demencia-con-cuerpos-de-lewy": ["demencia-con-cuerpos-de-lewy"],
 "demencia-frontotemporal": ["demencia-frontotemporal"],
 "enfermedad-de-parkinson": ["enfermedad-de-parkinson", "parkinsonismo"],
 "temblor-esencial": ["temblor-esencial"], "distonia": ["distonia"],
 "enfermedad-de-huntington": ["enfermedad-de-huntington"], "ataxias": ["ataxia-de-friedreich"],
 "sindrome-de-piernas-inquietas": ["sindrome-de-las-piernas-inquietas"],
 "esclerosis-multiple": ["esclerosis-multiple"], "neuromielitis-optica": ["neuromielitis-optica"],
 "esclerosis-lateral-amiotrofica": ["esclerosis-lateral-amiotrofica"], "miastenia-gravis": ["miastenia-grave"],
 "sindrome-de-guillain-barre": ["sindrome-de-guillain-barre"],
 "neuropatia-periferica": ["neuropatia-periferica", "polineuropatia"],
 "sindrome-del-tunel-carpiano": ["sindrome-del-tunel-carpiano"], "paralisis-facial-periferica": ["paralisis-facial-periferica"],
 "ciatica-y-radiculopatias": ["ciatica", "radiculopatia", "hernia-discal"],
 "distrofias-musculares": ["distrofia-muscular", "distrofia-muscular-de-duchenne"],
 "atrofia-muscular-espinal": ["atrofia-muscular-espinal"],
 "meningitis": ["meningitis", "meningitis-viral"],
 "encefalitis": ["encefalitis", "encefalitis-autoinmune", "encefalitis-herpetica"],
 "traumatismo-craneoencefalico-y-conmocion": ["traumatismo-craneoencefalico", "contusion-cerebral", "hematoma-subdural"],
 "lesion-medular": ["lesion-de-la-medula-espinal"],
 "tumores-cerebrales": ["tumor-cerebral", "glioblastoma", "meningioma", "neurinoma-del-acustico"],
 "hidrocefalia": ["hidrocefalia", "hidrocefalia-normotensiva"],
 "sindrome-de-tourette": ["sindrome-de-tourette"],
 "malformacion-de-chiari": ["malformacion-de-chiari", "siringomielia"],
 "enfermedad-de-creutzfeldt-jakob": ["enfermedad-de-creutzfeldt-jakob", "variante-de-la-enfermedad-de-creutzfeldt-jakob"],
 "parkinsonismos-atipicos": ["atrofia-multisistemica", "paralisis-supranuclear-progresiva"],
 "enfermedad-de-wilson": ["enfermedad-de-wilson"],
 "cefalea-por-abuso-de-medicacion": ["cefalea-por-abuso-de-medicacion"],
 "neuritis-optica": ["neuritis-optica"],
 "apnea-del-sueno": ["apnea-del-sueno", "apnea-obstructiva-del-sueno"],
 "amnesia-global-transitoria": ["amnesia-global-transitoria"],
 "epilepsias-de-la-infancia": ["convulsion-febril", "crisis-de-ausencia", "sindrome-de-west", "sindrome-de-dravet", "sindrome-de-lennox-gastaut"],
 "herpes-zoster-y-neuralgia-postherpetica": ["herpes-zoster", "herpes-zoster-oftalmico"],
 "neurofibromatosis-y-esclerosis-tuberosa": ["neurofibromatosis", "neurofibromatosis-tipo-i", "neurofibromatosis-type-ii", "esclerosis-tuberosa", "schwannomatosis"],
 "enfermedad-de-meniere": ["enfermedad-de-meniere"],
 "diseccion-arterial-cervical": ["diseccion-carotida", "diseccion-vertebral", "displasia-fibromuscular"],
 "mielitis-transversa": ["mielitis-transversa"],
 "paralisis-cerebral-infantil": ["paralisis-cerebral"], "narcolepsia": ["narcolepsia"], "insomnio-cronico": ["insomnio"],
}
T = {  # tratamiento: (medicapedia f/, farmacos.ai)
 "trombolisis-y-trombectomia": (["heparina"], []),
 "codigo-ictus": ([], []),
 "farmacos-antiepilepticos": ("levetiracetam acido-valproico carbamazepina oxcarbazepina lamotrigina fenitoina topiramato zonisamida perampanel clobazam clonazepam diazepam midazolam lorazepam fenobarbital gabapentina pregabalina etosuximida".split(),
   "levetiracetam carbamazepina oxcarbazepina eslicarbazepina lamotrigina lacosamida topiramato zonisamida brivaracetam perampanel cenobamato acido-valproico etosuximida clobazam clonazepam diazepam midazolam lorazepam fenitoina fenobarbital vigabatrina estiripentol fenfluramina cannabidiol".split()),
 "levodopa-y-farmacos-del-parkinson": ("levodopa-carbidopa pramipexol ropinirol rasagilina entacapona amantadina apomorfina biperideno".split(),
   "levodopa-carbidopa pramipexol ropinirol rotigotina rasagilina safinamida selegilina entacapona opicapona amantadina apomorfina biperideno trihexifenidilo quetiapina clozapina pimavanserina midodrina".split()),
 "tratamientos-de-la-migrana": ("sumatriptan zolmitriptan rizatriptan naratriptan ergotamina dihidroergotamina propranolol amitriptilina topiramato ibuprofeno naproxeno paracetamol".split(),
   "sumatriptan rizatriptan zolmitriptan eletriptan almotriptan naratriptan frovatriptan rimegepant atogepant lasmiditan erenumab galcanezumab fremanezumab eptinezumab propranolol metoprolol candesartan amitriptilina flunarizina topiramato ibuprofeno naproxeno dexketoprofeno paracetamol metamizol metoclopramida domperidona".split()),
 "tratamientos-de-la-esclerosis-multiple": ("interferon acetato-de-glatiramer teriflunomida fingolimod metilprednisolona".split(),
   "interferon-beta acetato-de-glatiramero teriflunomida dimetilfumarato fingolimod siponimod ozanimod ponesimod cladribina natalizumab ocrelizumab ofatumumab alemtuzumab fampridina metilprednisolona baclofeno tizanidina".split()),
 "anticuerpos-anti-amiloide": ([], []),  # no mezclar con donepezilo/memantina (otra familia)
 "farmacos-para-la-demencia": ("donepezilo rivastigmina memantina".split(), "donepezilo rivastigmina galantamina memantina".split()),
 "neurocirugia": ("temozolomida dexametasona manitol".split(), "dexametasona bevacizumab".split()),
 "prevencion-del-ictus": ("acido-acetilsalicilico clopidogrel apixaban rivaroxaban edoxaban acenocumarol atorvastatina nimodipina".split(),
   "clopidogrel apixaban rivaroxaban edoxaban dabigatran warfarina acenocumarol atorvastatina rosuvastatina ezetimiba acido-acetilsalicilico".split()),
 "tratamiento-de-la-espasticidad": ("baclofeno tizanidina".split(), "baclofeno tizanidina dantroleno gabapentina".split()),
 "toxina-botulinica": ([], ["toxina-botulinica"]),
 "estimulacion-cerebral-profunda": ([], ["levodopa-carbidopa"]),
 "tratamiento-del-dolor-neuropatico": ("gabapentina pregabalina amitriptilina capsaicina lidocaina carbamazepina tramadol morfina".split(),
   "gabapentina pregabalina duloxetina amitriptilina capsaicina lidocaina carbamazepina oxcarbazepina tramadol".split()),
 "tratamiento-del-insomnio-y-de-la-narcolepsia": ("melatonina zolpidem modafinilo".split(), "melatonina zolpidem zopiclona lorazepam lormetazepam trazodona mirtazapina modafinilo".split()),
 "tratamiento-del-vertigo": ("betahistina sulpirida".split(), "betahistina sulpirida dimenhidrinato".split()),
 "tratamiento-de-las-infecciones-del-sistema-nervioso": ("ceftriaxona vancomicina ampicilina aciclovir dexametasona".split(), "ceftriaxona cefotaxima vancomicina ampicilina meropenem aciclovir valaciclovir dexametasona rifampicina ciprofloxacino".split()),
 "terapias-genicas-y-de-arn": ([], ["riluzol", "nusinersen"]),
}
def name(s): return s.replace("-", " ").capitalize().replace("Acido acetilsalicilico","Ácido acetilsalicílico").replace("Acido valproico","Ácido valproico")
MEDICA, MEDICA_T, MEDICA_F, MEDICA_FT, FARMA, DRUG = {}, {}, {}, {}, {}, {}
miss = []
for k, v in E.items():
    ok = [s for s in v if s in enf]; miss += [("enf", s) for s in v if s not in enf]
    if ok: MEDICA["enfermedades/" + k] = ok
    for s in ok: MEDICA_T[s] = enf[s]
for k, (mf, fl) in T.items():
    a = [s for s in mf if s in f]; miss += [("f", s) for s in mf if s not in f]
    b = [s for s in fl if s in fa]; miss += [("fa", s) for s in fl if s not in fa]
    if a: MEDICA_F["tratamientos/" + k] = a
    for s in a: MEDICA_FT[s] = f[s]
    if b: FARMA["tratamientos/" + k] = b
    for s in b: DRUG[s] = FAN.get(s) or chk[s]
H1C = f"{S}/h1.json"; h1 = json.load(open(H1C)) if os.path.exists(H1C) else {}
def h1t(path, t):
    if len(t) <= 28: return t
    if path not in h1:
        out = subprocess.run(["curl", "-s", f"https://medicapedia.org/{path}.html"], capture_output=True, text=True).stdout
        m = re.search(r"<h1[^>]*>([^<]+)</h1>", out); h1[path] = m.group(1).strip() if m else t
        json.dump(h1, open(H1C, "w"), ensure_ascii=False)
    return h1[path]
for s_ in MEDICA_T: MEDICA_T[s_] = h1t("enf/" + s_, MEDICA_T[s_])
for s_ in MEDICA_FT: MEDICA_FT[s_] = h1t("f/" + s_, MEDICA_FT[s_])
print("missing:", miss, file=sys.stderr)
with open("src/enlaces.py", "w") as o:
    o.write("# Generado por tools/gen_enlaces.py. Medicapedia: ida y vuelta. Farmacos.ai: solo de aquí hacia allí.\n")
    for n, d in [("MEDICA", MEDICA), ("MEDICA_T", MEDICA_T), ("MEDICA_F", MEDICA_F), ("MEDICA_FT", MEDICA_FT), ("FARMA", FARMA), ("DRUG", DRUG)]:
        o.write(f"{n} = " + pprint.pformat(d, width=160) + "\n")
json.dump({"MEDICA": MEDICA, "MEDICA_F": MEDICA_F}, open(f"{S}/neuro_links.json", "w"), ensure_ascii=False, indent=1)
