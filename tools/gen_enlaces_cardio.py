"""Genera src/enlaces.py: recuadros hacia Medicapedia (enf/ y f/) y Farmacos.ai. Uso: python3 tools/gen_enlaces_cardio.py /home/user/cardio/links"""
import json, os, re, subprocess, sys, pprint
S = sys.argv[1]
enf = set(open(f"{S}/enf.txt").read().split()); fset = set(open(f"{S}/f.txt").read().split())
E = {
 "hipertension-arterial": ["hipertension-arterial", "hipertension-esencial", "hipertension-de-bata-blanca", "crisis-hipertensiva"],
 "colesterol-alto-y-dislipemias": ["dislipidemia", "hipercolesterolemia"],
 "hipercolesterolemia-familiar": ["hipercolesterolemia-familiar"],
 "aterosclerosis": ["aterosclerosis"], "sindrome-metabolico": ["sindrome-metabolico"],
 "angina-de-pecho": ["cardiopatia-isquemica", "unstable-angina"],
 "infarto-de-miocardio": ["infarto-agudo-de-miocardio", "choque-cardiogenico"],
 "minoca-y-espasmo-coronario": ["angina-de-prinzmetal"],
 "muerte-subita-y-parada-cardiaca": ["muerte-subita-cardiaca", "fibrilacion-ventricular"],
 "insuficiencia-cardiaca": ["insuficiencia-cardiaca-aguda-descompensada"],
 "edema-agudo-de-pulmon": ["edema-pulmonar", "insuficiencia-cardiaca-aguda-descompensada"],
 "fibrilacion-auricular": ["fibrilacion-auricular"],
 "taquicardias-supraventriculares-y-wolff-parkinson-white": ["sindrome-de-wolff-parkinson-white", "taquicardia-de-reentrada-del-nodulo-av", "taquicardia-por-reentrada-auriculoventricular"],
 "extrasistoles-y-palpitaciones": ["extrasistole-ventricular"],
 "taquicardia-y-fibrilacion-ventricular": ["taquicardia-ventricular", "fibrilacion-ventricular", "taquicardia-ventricular-polimorfica-catecolaminergica"],
 "bradicardias-y-bloqueos": ["bloqueo-auriculoventricular", "bloqueo-de-rama"],
 "canalopatias-qt-largo-y-brugada": ["sindrome-del-qt-largo", "sindrome-de-brugada", "sindrome-de-qt-corto"],
 "taquicardia-postural-ortostatica-e-hipotension": ["sindrome-de-taquicardia-ortostatica-postural", "hipotension-ortostatica"],
 "estenosis-aortica": ["estenosis-aortica"],
 "insuficiencia-mitral-y-prolapso": ["insuficiencia-mitral", "prolapso-mitral"],
 "otras-valvulopatias": ["estenosis-mitral", "insuficiencia-aortica", "insuficiencia-tricuspidea", "valvula-aortica-bicuspide"],
 "endocarditis-infecciosa": ["endocarditis-infecciosa"], "fiebre-reumatica": ["fiebre-reumatica"],
 "miocardiopatia-hipertrofica": ["miocardiopatia-hipertrofica"], "miocardiopatia-dilatada": ["miocardiopatia-dilatada", "miocardiopatia-alcoholica"],
 "miocardiopatia-arritmogenica-y-otras": ["displasia-arritmogenica", "miocardiopatia-espongiforme", "miocardiopatia-restrictiva"],
 "amiloidosis-cardiaca": ["amiloidosis"], "sindrome-de-takotsubo": ["miocardiopatia-de-takotsubo"], "miocarditis": ["miocarditis"],
 "pericarditis-y-taponamiento": ["pericarditis-aguda", "pericarditis-constrictiva", "derrame-pericardico", "taponamiento-cardiaco"],
 "aneurisma-de-aorta": ["aneurisma-de-aorta-abdominal", "aneurisma-de-la-aorta-toracica"], "diseccion-aortica": ["diseccion-aortica"],
 "estenosis-carotidea": ["estenosis-de-la-carotida"], "trombosis-venosa-profunda": ["trombosis-venosa"],
 "hipertension-pulmonar": ["hipertension-pulmonar"], "varices-e-insuficiencia-venosa": ["insuficiencia-venosa-cronica"],
 "cardiopatias-congenitas-en-ninos": ["cardiopatia-congenita", "comunicacion-interventricular", "tetralogia-de-fallot", "transposicion-de-los-grandes-vasos"],
 "cardiopatias-congenitas-en-el-adulto": ["comunicacion-interauricular", "coartacion-aortica", "ductus-arterioso-persistente", "sindrome-de-marfan"],
 "corazon-y-embarazo": ["preeclampsia", "miocardiopatia-periparto", "hipertension-gestacional"],
 "enfermedad-de-chagas": ["enfermedad-de-chagas"],
}
# fármacos: sección/slug -> lista de principios activos (Medicapedia f/ y Farmacos.ai)
F = {
 "farmacos/ieca-y-ara-ii": "enalapril ramipril lisinopril captopril perindopril losartan valsartan candesartan olmesartan irbesartan telmisartan",
 "farmacos/antagonistas-del-calcio": "amlodipino amlodipina nifedipino nifedipina lercanidipino diltiazem verapamilo",
 "farmacos/diureticos": "hidroclorotiazida clortalidona indapamida furosemida torasemida espironolactona eplerenona",
 "farmacos/betabloqueantes": "bisoprolol metoprolol carvedilol nebivolol atenolol propranolol",
 "farmacos/estatinas": "atorvastatina rosuvastatina simvastatina pravastatina pitavastatina fluvastatina",
 "farmacos/ezetimiba-ipcsk9-y-otros-hipolipemiantes": "ezetimiba evolocumab alirocumab inclisiran acido-bempedoico fenofibrato",
 "farmacos/aspirina-y-antiagregantes": "acido-acetilsalicilico clopidogrel prasugrel ticagrelor",
 "farmacos/anticoagulantes-orales-directos": "apixaban rivaroxaban edoxaban dabigatran",
 "farmacos/acenocumarol-warfarina-e-inr": "acenocumarol warfarina",
 "farmacos/farmacos-de-la-insuficiencia-cardiaca": "sacubitrilo-valsartan bisoprolol carvedilol espironolactona eplerenona dapagliflozina empagliflozina furosemida ivabradina",
 "farmacos/isglt2-y-glp1": "dapagliflozina empagliflozina semaglutida liraglutida tirzepatida",
 "farmacos/antiarritmicos": "amiodarona flecainida propafenona dronedarona sotalol",
 "farmacos/digoxina": "digoxina", "farmacos/nitratos-y-nitroglicerina": "nitroglicerina mononitrato-de-isosorbida dinitrato-de-isosorbida",
 "enfermedades/hipertension-arterial": "amlodipino enalapril losartan hidroclorotiazida",
 "enfermedades/colesterol-alto-y-dislipemias": "atorvastatina rosuvastatina ezetimiba",
 "enfermedades/fibrilacion-auricular": "apixaban rivaroxaban edoxaban dabigatran acenocumarol bisoprolol flecainida amiodarona",
 "enfermedades/insuficiencia-cardiaca": "sacubitrilo-valsartan dapagliflozina empagliflozina espironolactona bisoprolol furosemida",
 "enfermedades/infarto-de-miocardio": "acido-acetilsalicilico ticagrelor clopidogrel atorvastatina bisoprolol",
 "enfermedades/angina-de-pecho": "nitroglicerina acido-acetilsalicilico atorvastatina bisoprolol amlodipino",
 "enfermedades/trombosis-venosa-profunda": "apixaban rivaroxaban enoxaparina", "enfermedades/embolia-pulmonar": "apixaban rivaroxaban enoxaparina",
 "enfermedades/hipertension-pulmonar": "bosentan sildenafilo", "enfermedades/amiloidosis-cardiaca": "tafamidis",
 "enfermedades/miocardiopatia-hipertrofica": "mavacamten bisoprolol",
}
CK = f"{S}/fa_check.json"; chk = json.load(open(CK)) if os.path.exists(CK) else {}
def fa_ok(x):
    if x not in chk:
        out = subprocess.run(["curl", "-s", "-m", "20", "-w", "\n%{http_code}", f"https://farmacos.ai/es/farmacos/{x}"], capture_output=True, text=True).stdout
        code = out.rsplit("\n", 1)[-1]; m = re.search(r"<title>([^<:|·]+)", out)
        chk[x] = m.group(1).strip() if code == "200" and m else None
        json.dump(chk, open(CK, "w"), ensure_ascii=False)
    return chk[x]
HC = f"{S}/h1.json"; h1 = json.load(open(HC)) if os.path.exists(HC) else {}
def title(path):
    if path not in h1:
        out = subprocess.run(["curl", "-s", "-m", "20", f"https://medicapedia.org/{path}.html"], capture_output=True, text=True).stdout
        m = re.search(r"<h1[^>]*>(.*?)</h1>", out, re.S); h1[path] = re.sub(r"<[^>]+>|\s+", " ", m.group(1)).strip() if m else None
        json.dump(h1, open(HC, "w"), ensure_ascii=False)
    return h1[path]
MEDICA, MEDICA_T, MEDICA_F, MEDICA_FT, FARMA, DRUG = {}, {}, {}, {}, {}, {}
for k, v in E.items():
    ok = [s for s in v if s in enf and title("enf/" + s)]
    if ok: MEDICA["enfermedades/" + k] = ok
    for s in ok: MEDICA_T[s] = title("enf/" + s)
for k, v in F.items():
    v = v.split()
    a = [s for s in v if s in fset and title("f/" + s)]
    if a and k.startswith("farmacos/"): MEDICA_F[k] = a
    for s in a: MEDICA_FT[s] = title("f/" + s)
    b = [s for s in v if fa_ok(s)]
    if b: FARMA[k] = b
    for s in b: DRUG[s] = s.replace("-", " ").capitalize().replace("Acido acetilsalicilico", "Ácido acetilsalicílico").replace("Acido bempedoico", "Ácido bempedoico").replace("Sacubitrilo valsartan", "Sacubitrilo/valsartán")
out = os.path.join(os.path.dirname(__file__), "..", "src", "enlaces.py")
with open(out, "w") as o:
    o.write("# Generado por tools/gen_enlaces_cardio.py. Medicapedia: historia de enfermedades y fármacos. Farmacos.ai: fichas de medicamentos.\n")
    for n, d in [("MEDICA", MEDICA), ("MEDICA_T", MEDICA_T), ("MEDICA_F", MEDICA_F), ("MEDICA_FT", MEDICA_FT), ("FARMA", FARMA), ("DRUG", DRUG)]:
        o.write(f"{n} = " + pprint.pformat(d, width=160) + "\n")
print(len(MEDICA), "enf;", len(MEDICA_F), "f;", len(FARMA), "farma;", len(DRUG), "drugs; fa no:", [k for k, v in chk.items() if not v])
