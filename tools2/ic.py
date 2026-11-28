import glob,re
D="https://doi.org/10.1093/eurheartj/ehag100"
def section(p,start,end,new):
    s=open(p).read(); i=s.index(start); j=s.index(end,i); s=s[:i]+new+s[j:]; open(p,'w').write(s)
ES=glob.glob('src/es/enfermedades/10-*.md')[0]; EN=glob.glob('src/en/conditions/10-*.md')[0]
section(ES,"### Según la fracción de eyección","### Según los síntomas: clasificación NYHA",f"""### Según la fracción de eyección (guía ESC 2026)

La **fracción de eyección del ventrículo izquierdo (FEVI)** es el porcentaje de sangre que el ventrículo expulsa en cada latido. Se mide con un **[ecocardiograma](../../diagnostico/ecocardiograma/)**. La [guía de la Sociedad Europea de Cardiología de 2026]({D}) simplifica la clasificación a **dos tipos**:

| Tipo (ESC 2026) | Fracción de eyección | Comentario |
|---|---|---|
| **Normal (sin insuficiencia)** | 52-72 % en hombres, 54-74 % en mujeres | Valores de referencia de la ASE/EACVI; ver [valores normales del ecocardiograma](../../valores-normales/ecocardiograma-valores-normales/) |
| **IC con FE reducida (ICFEr)** | **< 50 %** | El corazón se contrae con menos fuerza; es el grupo con más tratamientos demostrados |
| **IC con FE preservada (ICFEp)** | **≥ 50 %** | El corazón se contrae bien pero está rígido y se llena mal; más frecuente en mujeres mayores con hipertensión, obesidad, diabetes o fibrilación auricular |

**Importante** · **Cómo leer un informe antiguo.** Hasta 2026 la guía europea (2021) distinguía tres tipos: reducida (FEVI ≤ 40 %), **levemente reducida (41-49 %)** y preservada (≥ 50 %), además de la «FE mejorada» (antes ≤ 40 % y después por encima del 40 %, con una subida de más de 10 puntos). Si tu informe dice «levemente reducida», con la clasificación actual corresponde a la **reducida**. No significa que hayas empeorado: solo ha cambiado el nombre.

### Según la evolución: estadios A-D

La guía de 2026 incorpora además los **estadios**, que dan más peso a la **prevención** y a la **detección precoz**:

| Estadio | Qué significa | Ejemplo |
|---|---|---|
| **A · En riesgo** | Factores de riesgo, sin daño en el corazón ni síntomas | Hipertensión, diabetes, obesidad, enfermedad renal, fármacos cardiotóxicos |
| **B · Preinsuficiencia** | Cambios en el corazón o péptidos natriuréticos altos, sin síntomas | Un infarto previo, un ventrículo engrosado o una FEVI baja descubierta por casualidad |
| **C · Insuficiencia cardiaca** | Síntomas actuales o pasados | Falta de aire, cansancio, hinchazón |
| **D · Avanzada** | Síntomas graves pese al tratamiento óptimo | Ingresos repetidos; se valoran asistencia ventricular o trasplante |

""")
section(ES,"También se habla de **insuficiencia izquierda**","\n\n",
"También se habla de **insuficiencia izquierda** (congestión pulmonar) y **derecha** (hinchazón de piernas, hígado y abdomen), y de **crónica** frente a **descompensada**: la guía de 2026 llama **insuficiencia cardiaca descompensada** a lo que antes se llamaba aguda, porque casi siempre es el empeoramiento de una insuficiencia que ya existía. Tiene su propia ficha: [insuficiencia cardiaca descompensada y edema agudo de pulmón](../edema-agudo-de-pulmon/).")
section(ES,"### Insuficiencia cardiaca con fracción de eyección reducida: los cuatro pilares","### Dispositivos y procedimientos",f"""### Insuficiencia cardiaca con fracción de eyección reducida (< 50 %): los cuatro pilares

Para todas las personas con ICFEr, salvo contraindicación, se recomiendan **cuatro familias de fármacos**, porque **cada una reduce la mortalidad y los ingresos** por separado. Se empiezan pronto, a ser posible a la vez o en pocas semanas, y se suben de dosis de forma progresiva. En conjunto, pueden reducir la mortalidad **aproximadamente a la mitad** frente al tratamiento clásico, según el análisis de Vaduganathan y colaboradores (*Lancet*, 2020). Con la guía de 2026, las personas con FEVI de 41-49 %, antes «levemente reducida», se valoran con este mismo esquema.

| Familia | Ejemplos de principio activo | Qué aporta |
|---|---|---|
| **ARNI** (o IECA/ARA II si no se tolera) | Sacubitrilo/valsartán; enalapril, ramipril; candesartán, valsartán | Frena el sistema renina-angiotensina y potencia los péptidos natriuréticos. Ver [IECA y ARA II](../../farmacos/ieca-y-ara-ii/) |
| **Betabloqueantes** | Bisoprolol, carvedilol, metoprolol (succinato), nebivolol | Protegen del exceso de adrenalina y reducen la muerte súbita. Ver [betabloqueantes](../../farmacos/betabloqueantes/) |
| **Antagonistas del receptor de mineralocorticoides (ARM)** | Espironolactona, eplerenona | Bloquean la aldosterona; vigilar el potasio y la función renal |
| **iSGLT2 (gliflozinas)** | Dapagliflozina, empagliflozina | Beneficio con y sin diabetes. Ver [iSGLT2 y GLP-1](../../farmacos/isglt2-y-glp1/) |

Además:

- **[Diuréticos](../../farmacos/diureticos/)** de asa (furosemida, torasemida) para eliminar el exceso de líquido. Alivian los síntomas, pero **no** mejoran por sí solos el pronóstico; la dosis se ajusta según el peso y la hinchazón.
- **Ivabradina** si el pulso en reposo sigue por encima de **70 latidos por minuto** en ritmo sinusal pese al betabloqueante.
- **Hierro intravenoso** (carboximaltosa o derisomaltosa férrica) si hay ferropenia: mejora los síntomas y reduce los ingresos.
- **Vericiguat**, **hidralazina con dinitrato de isosorbida** o **[digoxina](../../farmacos/digoxina/)** en casos seleccionados; la guía de 2026 refuerza el papel de la digoxina (o la digitoxina) en la insuficiencia crónica.

Todo esto se explica a fondo en [fármacos de la insuficiencia cardiaca](../../farmacos/farmacos-de-la-insuficiencia-cardiaca/). El ensayo **STRONG-HF** (Mebazaa y colaboradores, *Lancet*, 2022) mostró que **subir rápido las dosis** tras un ingreso, con revisiones frecuentes, reduce la muerte y los reingresos a los seis meses.

### Fracción de eyección preservada (≥ 50 %)

- **iSGLT2** (dapagliflozina, empagliflozina): la guía de 2026 los recomienda en **todo el espectro de fracción de eyección**, tras los ensayos EMPEROR-Preserved y DELIVER, porque reducen los ingresos.
- **Antagonistas del receptor de mineralocorticoides**: la guía de 2026 también los recomienda sea cual sea la fracción de eyección.
- **Agonistas GLP-1 y fármacos relacionados** (semaglutida, tirzepatida) en personas con **obesidad**: recomendación nueva de la guía de 2026, tras ensayos como **STEP-HFpEF** (2023), que mostraron mejoría de los síntomas y de la capacidad de esfuerzo.
- **Diuréticos** para la congestión.
- **Tratar la causa y las enfermedades asociadas**: hipertensión, fibrilación auricular, obesidad, diabetes, amiloidosis (con tafamidis en la forma por transtiretina).

### Insuficiencia cardiaca descompensada

En el hospital, el objetivo es **eliminar la congestión** con diuréticos intravenosos. La guía de 2026 insiste en **comprobar pronto si el diurético funciona** (con la cantidad de orina o el sodio en orina) y, si no basta, combinar diuréticos que actúan en distintos puntos del riñón. Antes del alta se empiezan o se ajustan los fármacos de los cuatro pilares.

""")
s=open(ES).read()
s=s.replace("| Tratamiento | Para quién (resumen ESC 2021) |","| Tratamiento | Para quién (resumen de las guías ESC) |")
s=s.replace("| Insuficiencia mitral grave secundaria que persiste pese al tratamiento |","| Insuficiencia mitral grave secundaria que persiste pese al tratamiento; recomendación reforzada en la guía de 2026 |")
s=s.replace("| Insuficiencia cardiaca avanzada en personas seleccionadas |","| Insuficiencia cardiaca avanzada (estadio D) en personas seleccionadas; la asistencia ventricular de larga duración pasa a recomendación de clase I en 2026 |")
open(ES,'w').write(s)
