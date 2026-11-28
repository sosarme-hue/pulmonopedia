import re
def rep(p,a,b):
    s=open(p).read(); assert a in s,(p,a[:50]); s=s.replace(a,b,1); open(p,'w').write(s)
def add_src_top(p, hdr, items):
    s=open(p).read(); i=s.index(hdr); body=s[i:]
    # renumber the first numbered list after the header
    m=re.search(r"\n\n((?:\d+\. .*\n?)+)", body)
    lines=[re.sub(r"^\d+\. ","",l) for l in m.group(1).strip("\n").split("\n")]
    lines=items+[l for l in lines]
    new="\n\n"+"\n".join(f"{k+1}. {l}" for k,l in enumerate(lines))+"\n"
    body=body[:m.start()]+new+body[m.end():]
    # later numbered blocks (recent guidelines) need renumbering too
    s=s[:i]+body
    nums=0
    out=[]
    started=False
    for line in s[i:].split("\n"):
        mm=re.match(r"^(\d+)\. (.*)",line)
        if mm: nums+=1; out.append(f"{nums}. {mm.group(2)}")
        else: out.append(line)
    s=s[:i]+"\n".join(out); open(p,'w').write(s)
E25ES="European Resuscitation Council. European Resuscitation Council Guidelines 2025: executive summary. *Resuscitation*. 2025;215(Suppl 1):110770. [PubMed](https://pubmed.ncbi.nlm.nih.gov/41117573/)"
B25="European Resuscitation Council Guidelines 2025: Adult Basic Life Support. *Resuscitation*. 2025;215(Suppl 1):110771."
ES02='src/es/tratamientos/02-reanimacion-cardiopulmonar-y-desfibrilador.md'
EN02='src/en/treatments/02-cpr-and-defibrillators.md'
rep(ES02,"Las guías del **Consejo Europeo de Resucitación (ERC) de 2021** lo resumen","Las guías del **Consejo Europeo de Resucitación (ERC) de 2025**, vigentes desde octubre de 2025, lo resumen")
rep(ES02,"**Acude a urgencias**: si alguien se desploma, no responde y no respira con normalidad, **llama al 112** (pon el altavoz del móvil), **empieza las compresiones** y pide que alguien traiga un **DEA**. El operador te guiará y puede decirte dónde está el desfibrilador más cercano.",
"**Actúa inmediatamente: llama al 112, inicia la RCP y pide un DEA.** Si alguien se desploma y no responde, llama al 112 sin esperar y pon el altavoz del móvil: según las guías del ERC de 2025, no hace falta confirmar antes que no respira, porque el operador te ayudará a reconocer la parada, te guiará en las compresiones y puede decirte dónde está el desfibrilador más cercano. Si no respira con normalidad (unas boqueadas o jadeos no son una respiración normal), empieza las compresiones y pide que alguien traiga un **DEA**.")
rep(ES02,"2. **Si no responde**, abre la vía aérea (inclina la cabeza hacia atrás y levanta el mentón) y mira si respira con normalidad durante no más de 10 segundos.\n3. **Llama al 112** o pide a alguien que lo haga, y que busque un DEA.",
"2. **Si no responde, llama al 112** (o pide a alguien que lo haga) y pon el altavoz; que alguien busque un DEA.\n3. **Abre la vía aérea** (inclina la cabeza hacia atrás y levanta el mentón) y mira si respira con normalidad durante no más de 10 segundos, con la ayuda del operador. Si no respira o solo boquea, es una parada.")
rep(ES02,"| Parámetro | Recomendación ERC 2021 |","| Parámetro | Recomendación ERC 2025 |")
rep(ES02,"El DEA **no da una descarga si no es necesaria**: es imposible hacer daño con él a alguien que no está en parada.","El DEA **analiza el ritmo y solo indica una descarga cuando corresponde**. Sigue siempre sus instrucciones de voz y no toques a la persona mientras analiza o descarga.")
s=open(ES02).read().replace("(ERC 2021)","(ERC)"); open(ES02,'w').write(s)
add_src_top(ES02,"## Fuentes",[E25ES,B25])
rep(EN02,"The **2021 European Resuscitation Council (ERC) guidelines** sum this up","The **2025 European Resuscitation Council (ERC) guidelines**, in force since October 2025, sum this up")
rep(EN02,"**Warning signs**: if someone collapses, does not respond and is not breathing normally, **call 112 in Europe, or your local emergency number** (put your phone on speaker), **start compressions** and ask someone to fetch an **AED**. The call handler will guide you and may tell you where the nearest defibrillator is.",
"**Act immediately: call 112, start CPR and ask for an AED.** If someone collapses and does not respond, call 112 in Europe, or your local emergency number, straight away and put your phone on speaker: under the 2025 ERC guidelines you do not need to confirm first that they are not breathing, because the call handler will help you recognise cardiac arrest, guide your compressions and may tell you where the nearest defibrillator is. If they are not breathing normally (occasional gasps are not normal breathing), start compressions and ask someone to fetch an **AED**.")
rep(EN02,"2. **If they do not respond**, open the airway (tilt the head back and lift the chin) and look for normal breathing for no more than 10 seconds.\n3. **Call the emergency number** or ask someone else to, and to look for an AED.",
"2. **If they do not respond, call the emergency number** (or ask someone else to) and put it on speaker; ask someone to look for an AED.\n3. **Open the airway** (tilt the head back and lift the chin) and look for normal breathing for no more than 10 seconds, with the call handler's help. If they are not breathing or are only gasping, it is cardiac arrest.")
rep(EN02,"| Parameter | ERC 2021 recommendation |","| Parameter | ERC 2025 recommendation |")
rep(EN02,"An AED **will not deliver a shock unless it is needed**: you cannot harm someone who is not in cardiac arrest with it.","An AED **analyses the rhythm and only advises a shock when one is indicated**. Always follow its voice prompts and do not touch the person while it analyses or shocks.")
s=open(EN02).read().replace("(ERC 2021)","(ERC)"); open(EN02,'w').write(s)
add_src_top(EN02,"## Sources",[E25ES,B25])
# muerte súbita
ES09='src/es/enfermedades/09-muerte-subita-y-parada-cardiaca.md'; EN09='src/en/conditions/09-sudden-cardiac-arrest.md'
rep(ES09,"El DEA analiza el ritmo por sí solo y **solo da la descarga si es necesaria**. No puede dañar a una persona que no la necesite.","El DEA analiza el ritmo por sí solo y **solo indica una descarga cuando corresponde**. Hay que seguir sus instrucciones de voz.")
rep(ES09,"**Acude a urgencias**, o mejor dicho, actúa tú: si una persona se desploma, **no responde y no respira con normalidad**:","**Actúa inmediatamente: llama al 112, inicia la RCP y pide un DEA.** Si una persona se desploma y **no responde**:")
rep(ES09,"1. **Llama al 112** (o pide a alguien que llame) y pon el teléfono en altavoz: el operador te guiará.","1. **Llama al 112** (o pide a alguien que llame) y pon el teléfono en altavoz: el operador te ayudará a comprobar si respira con normalidad y te guiará.")
rep(ES09,"2. **Empieza las compresiones torácicas**:","2. Si no respira con normalidad o solo boquea, **empieza las compresiones torácicas**:")
rep(EN09,"An AED analyses the rhythm by itself and **only delivers a shock if one is needed**. It cannot harm someone who does not need it.","An AED analyses the rhythm by itself and **only advises a shock when one is indicated**. Follow its voice prompts.")
s=open(EN09).read(); i=s.index("**Important**: if someone collapses, **does not respond and is not breathing normally**:"); print(s[i:i+700])
