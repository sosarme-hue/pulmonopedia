import glob
D="https://doi.org/10.1093/eurheartj/ehag100"
def section(p,start,end,new):
    s=open(p).read(); i=s.index(start); j=s.index(end,i); s=s[:i]+new+s[j:]; open(p,'w').write(s)
EN=glob.glob('src/en/conditions/10-*.md')[0]
section(EN,"### By ejection fraction","### By symptoms: NYHA classification",f"""### By ejection fraction (2026 ESC guidelines)

The **left ventricular ejection fraction (LVEF)** is the percentage of blood the ventricle pumps out with each beat. It is measured with an **[echocardiogram](../../diagnostico/ecocardiograma/)**. The [2026 European Society of Cardiology guidelines]({D}) simplify the classification into **two types**:

| Type (ESC 2026) | Ejection fraction | Comment |
|---|---|---|
| **Normal (no heart failure)** | 52-72% in men, 54-74% in women | ASE/EACVI reference values; see [normal echocardiogram values](../../valores-normales/ecocardiograma-valores-normales/) |
| **HF with reduced EF (HFrEF)** | **< 50%** | The heart contracts less strongly; the group with the most proven treatments |
| **HF with preserved EF (HFpEF)** | **≥ 50%** | The heart contracts well but is stiff and fills poorly; more common in older women with hypertension, obesity, diabetes or atrial fibrillation |

**Important** · **Reading an older report.** Until 2026 the European guidelines (2021) used three types: reduced (LVEF ≤ 40%), **mildly reduced (41-49%)** and preserved (≥ 50%), plus "improved EF" (previously ≤ 40% and later above 40%, having risen by more than 10 points). If your report says "mildly reduced", under the current classification that counts as **reduced**. It does not mean you have got worse: only the name has changed.

### By course: stages A-D

The 2026 guidelines also adopt **stages**, which put more weight on **prevention** and **early detection**:

| Stage | Meaning | Example |
|---|---|---|
| **A · At risk** | Risk factors, without heart damage or symptoms | High blood pressure, diabetes, obesity, kidney disease, cardiotoxic medicines |
| **B · Pre-heart failure** | Changes in the heart or raised natriuretic peptides, without symptoms | A previous heart attack, a thickened ventricle or a low LVEF found by chance |
| **C · Heart failure** | Current or past symptoms | Breathlessness, tiredness, swelling |
| **D · Advanced** | Severe symptoms despite optimal treatment | Repeated admissions; ventricular assist devices or transplant are considered |

""")
s=open(EN).read(); i=s.index("Doctors also speak of **left-sided**"); j=s.index("\n\n",i)
s=s[:i]+"Doctors also speak of **left-sided** failure (lung congestion) and **right-sided** failure (swelling of the legs, liver and abdomen), and of **chronic** versus **decompensated** heart failure: the 2026 guidelines call what used to be acute heart failure **decompensated heart failure**, because it is almost always a worsening of existing heart failure. It has its own page: [decompensated heart failure and acute pulmonary oedema](../edema-agudo-de-pulmon/)."+s[j:]
s=s.replace("### Heart failure with reduced ejection fraction: the four pillars\n\nThe 2021 ESC guidelines recommend **four classes of medicine** for everyone with HFrEF unless contraindicated, because **each one reduces deaths and admissions** independently. They are started early and the doses increased step by step. Together they can reduce mortality **by roughly half** compared with older treatment, according to the analysis by Vaduganathan and colleagues (*Lancet*, 2020).",
"### Heart failure with reduced ejection fraction (< 50%): the four pillars\n\n**Four classes of medicine** are recommended for everyone with HFrEF unless contraindicated, because **each one reduces deaths and admissions** independently. They are started early, ideally together or within a few weeks, and the doses increased step by step. Together they can reduce mortality **by roughly half** compared with older treatment, according to the analysis by Vaduganathan and colleagues (*Lancet*, 2020). Under the 2026 guidelines, people with an LVEF of 41-49%, previously \"mildly reduced\", are assessed with this same scheme.")
s=s.replace("| Block aldosterone; potassium must be monitored |","| Block aldosterone; potassium and kidney function must be monitored |")
s=s.replace("or **[digoxin](../../farmacos/digoxina/)** in selected cases.","or **[digoxin](../../farmacos/digoxina/)** in selected cases; the 2026 guidelines strengthen the role of digoxin (or digitoxin) in chronic heart failure.")
open(EN,'w').write(s)
section(EN,"### Mildly reduced or preserved ejection fraction","### Devices and procedures","""### Preserved ejection fraction (≥ 50%)

- **SGLT2 inhibitors** (dapagliflozin, empagliflozin): the 2026 guidelines recommend them across the **whole ejection fraction spectrum**, after the EMPEROR-Preserved and DELIVER trials, because they reduce admissions.
- **Mineralocorticoid receptor antagonists**: the 2026 guidelines also recommend them whatever the ejection fraction.
- **GLP-1 agonists and related medicines** (semaglutide, tirzepatide) in people with **obesity**: a new recommendation in the 2026 guidelines, after trials such as **STEP-HFpEF** (2023), which showed better symptoms and exercise capacity.
- **Diuretics** for congestion.
- **Treating the cause and associated conditions**: high blood pressure, atrial fibrillation, obesity, diabetes, amyloidosis (with tafamidis in the transthyretin form).

### Decompensated heart failure

In hospital, the aim is to **clear congestion** with intravenous diuretics. The 2026 guidelines stress **checking early whether the diuretic is working** (with urine output or urine sodium) and, if it is not enough, combining diuretics that act at different points in the kidney. Before discharge, the four-pillar medicines are started or adjusted.

""")
s=open(EN).read()
s=s.replace("| Treatment | For whom (ESC 2021 summary) |","| Treatment | For whom (ESC guidelines summary) |")
s=s.replace("| Severe secondary mitral regurgitation persisting despite treatment |","| Severe secondary mitral regurgitation persisting despite treatment; recommendation strengthened in the 2026 guidelines |")
s=s.replace("| Advanced heart failure in selected people |","| Advanced heart failure (stage D) in selected people; long-term ventricular assist devices become a class I recommendation in 2026 |")
open(EN,'w').write(s)
