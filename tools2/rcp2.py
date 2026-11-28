import sys; sys.argv=['x']
exec(open('/home/user/cardio/tools2/rcp.py').read().split("E25ES=")[0])
E25ES="European Resuscitation Council. European Resuscitation Council Guidelines 2025: executive summary. *Resuscitation*. 2025;215(Suppl 1):110770. [PubMed](https://pubmed.ncbi.nlm.nih.gov/41117573/)"
B25="European Resuscitation Council Guidelines 2025: Adult Basic Life Support. *Resuscitation*. 2025;215(Suppl 1):110771."
EN09='src/en/conditions/09-sudden-cardiac-arrest.md'
rep(EN09,"**Important**: if someone collapses, **does not respond and is not breathing normally**:","**Act immediately: call 112, start CPR and ask for an AED.** If someone collapses and **does not respond**:")
rep(EN09,"put the phone on speaker: the call handler will guide you.","put the phone on speaker: the call handler will help you check for normal breathing and guide you.")
rep(EN09,"2. **Start chest compressions**:","2. If they are not breathing normally or are only gasping, **start chest compressions**:")
ES13='src/es/cuidar-el-corazon/13-aprender-rcp.md'; EN13='src/en/heart-health/13-learning-cpr.md'
rep(ES13,"3. Si no responde, **abre la vía aérea** (inclina la cabeza hacia atrás y eleva el mentón) y **mira si respira con normalidad** durante no más de 10 segundos.\n4. Si no respira con normalidad, **llama al 112** y pon el teléfono en **altavoz**. El operador te guiará.",
"3. Si no responde, **llama al 112** y pon el teléfono en **altavoz**. Según las guías del ERC de 2025, no hace falta comprobar antes la respiración: el operador te ayudará a hacerlo y te guiará.\n4. **Abre la vía aérea** (inclina la cabeza hacia atrás y eleva el mentón) y **mira si respira con normalidad** durante no más de 10 segundos. Si no respira o solo boquea, es una parada.")
rep(EN13,"3. If there is no response, **open the airway** (tilt the head back and lift the chin) and **look for normal breathing** for no more than 10 seconds.\n4. If they are not breathing normally, **call 112 in Europe, or your local emergency number** (999 also works in the UK) and put the phone on **speaker**. The call handler will guide you.",
"3. If there is no response, **call 112 in Europe, or your local emergency number** (999 also works in the UK) and put the phone on **speaker**. Under the 2025 ERC guidelines you do not need to check breathing first: the call handler will help you do it and guide you.\n4. **Open the airway** (tilt the head back and lift the chin) and **look for normal breathing** for no more than 10 seconds. If they are not breathing or are only gasping, it is cardiac arrest.")
rep(ES13,"**Acude a urgencias**: ante cualquier persona que se desploma, no responde y no respira con normalidad, **llama al 112 y empieza las compresiones**.","**Actúa inmediatamente: llama al 112, inicia la RCP y pide un DEA.** Ante cualquier persona que se desploma y no responde, **llama al 112** y, si no respira con normalidad, **empieza las compresiones**.")
rep(EN13,"**Warning signs**: whenever someone collapses, does not respond and is not breathing normally, **call for an ambulance and start chest compressions**.","**Act immediately: call 112, start CPR and ask for an AED.** Whenever someone collapses and does not respond, **call for an ambulance** and, if they are not breathing normally, **start chest compressions**.")
s=open(EN13).read(); s=s.replace("It cannot harm someone who does not need a shock.","Always follow its voice prompts."); open(EN13,'w').write(s)
s=open(ES13).read(); import re
print(re.search(r"Está pensado para que \*\*lo use cualquiera\*\*[^\n]*",s).group(0)[:400])
add_src_top(ES13,"## Fuentes",[B25]); add_src_top(EN13,"## Sources",[B25])
for p,h in (('src/es/enfermedades/09-muerte-subita-y-parada-cardiaca.md',"## Fuentes"),(EN09,"## Sources")):
    if "110770" not in open(p).read(): add_src_top(p,h,[E25ES])
