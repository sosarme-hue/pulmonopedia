import re, glob, os, sys
ROOT = "/home/user/cardio/site/src"
C = {
"HTA24": "McEvoy JW, et al. 2024 ESC Guidelines for the management of elevated blood pressure and hypertension. *Eur Heart J*. 2024;45:3912-4018. [doi:10.1093/eurheartj/ehae178](https://doi.org/10.1093/eurheartj/ehae178)",
"CCS24": "Vrints C, et al. 2024 ESC Guidelines for the management of chronic coronary syndromes. *Eur Heart J*. 2024;45:3415-537. [doi:10.1093/eurheartj/ehae177](https://doi.org/10.1093/eurheartj/ehae177)",
"AF24": "Van Gelder IC, et al. 2024 ESC Guidelines for the management of atrial fibrillation, developed in collaboration with EACTS. *Eur Heart J*. 2024;45:3314-414. [doi:10.1093/eurheartj/ehae176](https://doi.org/10.1093/eurheartj/ehae176)",
"PAAD24": "Mazzolai L, et al. 2024 ESC Guidelines for the management of peripheral arterial and aortic diseases. *Eur Heart J*. 2024;45:3538-700. [doi:10.1093/eurheartj/ehae179](https://doi.org/10.1093/eurheartj/ehae179)",
"PAD24US": "Gornik HL, et al. 2024 ACC/AHA/AACVPR/APMA/ABC/SCAI/SVM/SVN/SVS/SIR/VESS Guideline for the management of lower extremity peripheral artery disease. *Circulation*. 2024;149:e1313-410.",
"HCM24": "Ommen SR, et al. 2024 AHA/ACC/AMSSM/HRS/PACES/SCMR Guideline for the management of hypertrophic cardiomyopathy. *Circulation*. 2024;149:e1156-268.",
"VHD25": "ESC/EACTS Scientific Document Group. 2025 ESC/EACTS Guidelines for the management of valvular heart disease. *Eur Heart J*. 2025. [doi:10.1093/eurheartj/ehaf194](https://doi.org/10.1093/eurheartj/ehaf194)",
"MYO25": "ESC Scientific Document Group. 2025 ESC Guidelines for the management of myocarditis and pericarditis. *Eur Heart J*. 2025. [Guías ESC](https://www.escardio.org/guidelines/clinical-practice-guidelines/)",
"PREG25": "ESC Scientific Document Group. 2025 ESC Guidelines for the management of cardiovascular disease and pregnancy. *Eur Heart J*. 2025. [Guías ESC](https://www.escardio.org/guidelines/clinical-practice-guidelines/)",
"LIP25": "ESC/EAS Scientific Document Group. 2025 Focused Update of the 2019 ESC/EAS Guidelines for the management of dyslipidaemias. *Eur Heart J*. 2025. [Guías ESC](https://www.escardio.org/guidelines/clinical-practice-guidelines/)",
"HF26": "Køber L, Adamo M, et al. 2026 ESC Guidelines for the management of heart failure. *Eur Heart J*. 2026. [doi:10.1093/eurheartj/ehag100](https://doi.org/10.1093/eurheartj/ehag100)",
"CKD26": "ESC/ERA Scientific Document Group. 2026 ESC Guidelines for the management of cardiovascular disease and chronic kidney disease, in collaboration with the European Renal Association. *Eur Heart J*. 2026. [doi:10.1093/eurheartj/ehag098](https://doi.org/10.1093/eurheartj/ehag098)",
"REHAB26": "ESC Scientific Document Group. 2026 ESC Guidelines on cardiac rehabilitation. *Eur Heart J*. 2026;47:5631-729. [doi:10.1093/eurheartj/ehag099](https://doi.org/10.1093/eurheartj/ehag099)",
"UDMI26": "ESC/ACC/AHA/WHF. Fifth Universal Definition of Myocardial Infarction (2026). [Documento en la web de la ESC](https://www.escardio.org/guidelines/clinical-practice-guidelines/all-esc-practice-guidelines/fifth-universal-definition-myocardial-infarction/)",
"ACS25": "Rao SV, et al. 2025 ACC/AHA/ACEP/NAEMSP/SCAI Guideline for the management of patients with acute coronary syndromes. *Circulation*. 2025;151:e771-862.",
"HBP25": "Jones DW, et al. 2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the prevention, detection, evaluation and management of high blood pressure in adults. *J Am Coll Cardiol*. 2025. [Resumen del ACC](https://www.acc.org/guidelines/guidelines/2025/08/14/10/42/high-blood-pressure-in-adults-2025)",
"ERC25": "European Resuscitation Council Guidelines 2025: Executive Summary. *Resuscitation*. 2025;215(Suppl 1):110770. [PubMed](https://pubmed.ncbi.nlm.nih.gov/41117573/)",
"AHA25": "Del Rios M, et al. Part 1: Executive summary. 2025 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovascular Care. *Circulation*. 2025;152(16 Suppl 2):S284-312. [doi:10.1161/CIR.0000000000001372](https://doi.org/10.1161/CIR.0000000000001372)",
"STATS26": "American Heart Association. 2026 Heart Disease and Stroke Statistics: a report of US and global data. *Circulation*. 2026;153(9):e275-906. [doi:10.1161/CIR.0000000000001412](https://doi.org/10.1161/CIR.0000000000001412)",
}
M = {1:"HTA24 HBP25 CKD26 STATS26",2:"LIP25 STATS26",3:"LIP25",4:"LIP25 CCS24 PAAD24 STATS26",5:"HTA24 LIP25 CKD26",
6:"CCS24 REHAB26",7:"UDMI26 ACS25 REHAB26 STATS26",8:"UDMI26 ACS25 CCS24",9:"ERC25 AHA25 STATS26",10:"HF26 CKD26 REHAB26",11:"HF26",
12:"AF24",13:"AF24",16:"ERC25 AHA25",21:"VHD25",22:"VHD25",23:"VHD25",24:"VHD25",25:"VHD25",26:"HCM24 HF26",27:"HF26",29:"HF26",
30:"UDMI26",31:"MYO25",32:"MYO25",33:"PAAD24",34:"PAAD24",35:"PAAD24 PAD24US",36:"PAAD24",43:"PREG25 HTA24",44:"HF26"}
HDR = {"es": "**Guías y documentos recientes (2024-2026)**", "en": "**Recent guidelines and documents (2024-2026)**"}
NOTE = {"es": "*Fuentes revisadas y actualizadas en noviembre de 2026.*", "en": "*Sources reviewed and updated in November 2026.*"}
for lang, sec in (("es","enfermedades"),("en","conditions")):
    for f in sorted(glob.glob(f"{ROOT}/{lang}/{sec}/*.md")):
        n = int(os.path.basename(f)[:2]); s = open(f).read()
        if HDR[lang] in s: continue
        keys = M.get(n, "").split()
        items = [C[k] if lang=="es" else C[k].replace("[Guías ESC]","[ESC Guidelines]").replace("[Documento en la web de la ESC]","[ESC document]").replace("[Resumen del ACC]","[ACC summary]") for k in keys]
        # skip items already cited (same year+title fragment)
        items = [it for it in items if re.sub(r"\*.*","",it)[:60] not in s]
        nums = [int(x) for x in re.findall(r"(?m)^(\d+)\. ", s.split("## Fuentes" if lang=="es" else "## Sources")[-1])]
        k = max(nums) if nums else 0
        add = ""
        if items:
            add = "\n\n" + HDR[lang] + "\n\n" + "\n".join(f"{k+i+1}. {it}" for i, it in enumerate(items))
        s = s.rstrip() + add + "\n\n" + NOTE[lang] + "\n"
        open(f, "w").write(s)
        print(lang, n, len(items))
