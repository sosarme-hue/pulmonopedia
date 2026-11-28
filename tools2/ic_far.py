import glob,re
D="https://doi.org/10.1093/eurheartj/ehag100"
def rep(p,a,b):
    s=open(p).read(); assert a in s,(p,a[:50]); s=s.replace(a,b,1); open(p,'w').write(s)
def add_src(p,hdr,item):
    s=open(p).read(); i=s.index(hdr); tail=s[i:]
    nums=[int(x) for x in re.findall(r"(?m)^(\d+)\. ",tail)]
    # insert after the last numbered line
    lines=s.split("\n"); last=max(k for k,l in enumerate(lines) if re.match(r"^\d+\. ",l) and k> s[:i].count("\n"))
    lines.insert(last+1,f"{max(nums)+1}. {item}"); open(p,'w').write("\n".join(lines))
HF="Køber L, Adamo M, et al. 2026 ESC Guidelines for the management of heart failure. *Eur Heart J*. 2026. [doi:10.1093/eurheartj/ehag100](https://doi.org/10.1093/eurheartj/ehag100)"
F='src/es/farmacos/10-farmacos-de-la-insuficiencia-cardiaca.md'
rep(F,"reducida (40 % o menos), levemente reducida (41-49 %) o preservada (50 % o más).",f"según la [guía europea de 2026]({D}), **reducida (por debajo del 50 %)** o **preservada (50 % o más)**. Hasta 2026 se distinguía además una fracción «levemente reducida» (41-49 %), que ahora se agrupa con la reducida; muchos informes todavía la usan.")
rep(F,"## Los cuatro pilares en la fracción de eyección reducida","## Los cuatro pilares en la fracción de eyección reducida (< 50 %)")
rep(F,"- **[Digoxina](../digoxina/)**: reduce los ingresos y controla el pulso en la fibrilación auricular.","- **[Digoxina](../digoxina/)**: reduce los ingresos y controla el pulso en la fibrilación auricular; la guía de 2026 refuerza su papel (o el de la digitoxina) en la insuficiencia crónica.")
rep(F,"- **En la fracción de eyección levemente reducida o preservada**: las gliflozinas","- **En la fracción de eyección preservada** (y en la antigua «levemente reducida»): la guía de 2026 recomienda las **gliflozinas** y los **ARM** sea cual sea la fracción de eyección, y los **agonistas GLP-1** (semaglutida, tirzepatida) en personas con obesidad. Los ensayos que lo respaldan: las gliflozinas")
add_src(F,"## Fuentes",HF)
F='src/en/medicines/10-heart-failure-medicines.md'
rep(F,"reduced (40% or less), mildly reduced (41-49%) or preserved (50% or more).",f"under the [2026 European guidelines]({D}), **reduced (below 50%)** or **preserved (50% or more)**. Until 2026 there was also a \"mildly reduced\" category (41-49%), which is now grouped with reduced; many reports still use it.")
rep(F,"## The four pillars in reduced ejection fraction","## The four pillars in reduced ejection fraction (< 50%)")
rep(F,"- **In mildly reduced or preserved ejection fraction**: SGLT2 inhibitors","- **In preserved ejection fraction** (and the former \"mildly reduced\" range): the 2026 guidelines recommend **SGLT2 inhibitors** and **MRAs** whatever the ejection fraction, and **GLP-1 agonists** (semaglutide, tirzepatide) in people with obesity. The supporting trials: SGLT2 inhibitors")
s=open(F).read(); m=re.search(r"- \*\*\[Digoxin\]\(\.\./digoxina/\)\*\*[^\n]*",s); print(m.group(0) if m else "no digoxin line")
add_src(F,"## Sources",HF)
F='src/es/valores-normales/09-ecocardiograma-valores-normales.md'
s=open(F).read(); i=s.index("La guía de la ESC de 2021 (y la definición universal"); j=s.index("\n\nUna FEVI normal",i)
s=s[:i]+f"""La [guía de la ESC de 2026]({D}) clasifica la [insuficiencia cardiaca](../../enfermedades/insuficiencia-cardiaca/) según la FEVI en dos tipos, porque el tratamiento cambia:

| Tipo (ESC 2026) | FEVI |
|---|---|
| **Con fracción de eyección reducida** (ICFEr) | **< 50 %** |
| **Con fracción de eyección preservada** (ICFEp) | **≥ 50 %**, con alteraciones estructurales o de llenado y péptidos natriuréticos elevados |

**Importante** · En informes anteriores a 2026 verás la clasificación de 2021: reducida (≤ 40 %), **ligeramente reducida (41-49 %)**, conservada (≥ 50 %) y mejorada (antes ≤ 40 %, ahora > 40 % con una subida de al menos 10 puntos). La «ligeramente reducida» se incluye ahora en la reducida."""+s[j:]
open(F,'w').write(s); add_src(F,"## Fuentes",HF)
F='src/en/normal-values/09-normal-echocardiogram-values.md'
s=open(F).read(); i=s.index("The 2021 ESC guideline (and the 2021 universal definition"); j=s.index("\n\n",s.index("| **Improved ejection fraction**",i))
s=s[:i]+f"""The [2026 ESC guidelines]({D}) classify [heart failure](../../enfermedades/insuficiencia-cardiaca/) by LVEF into two types, because treatment differs:

| Type (ESC 2026) | LVEF |
|---|---|
| **Reduced ejection fraction** (HFrEF) | **< 50%** |
| **Preserved ejection fraction** (HFpEF) | **≥ 50%**, with structural or filling abnormalities and raised natriuretic peptides |

**Important** · Reports from before 2026 use the 2021 classification: reduced (≤ 40%), **mildly reduced (41-49%)**, preserved (≥ 50%) and improved (previously ≤ 40%, now > 40% with a rise of at least 10 points). "Mildly reduced" is now included in reduced."""+s[j:]
open(F,'w').write(s); add_src(F,"## Sources",HF)
