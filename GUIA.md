# Guía de redacción de Pulmonopedia

Pulmonopedia (pulmonopedia.com) es una enciclopedia divulgativa de neumología y salud respiratoria, gemela de Cardiolopedia, Neurolopedia y Hormonapedia. Autor: Alejandro Rosàs, médico de familia y especialista en Medicina Preventiva y Salud Pública. Público: pacientes, familias, estudiantes y profesionales de atención primaria; lenguaje claro pero riguroso, sin infantilizar. Castellano de España.

El catálogo completo de fichas (sección, número, slugs, títulos, grupos e imagen) está en `/home/user/pulmo/CATALOGO.txt`. Úsalo para los enlaces internos: **solo enlaza a fichas que estén en el catálogo**.

Modelos reales del formato, de la web gemela Cardiolopedia (léelos antes de empezar; el tono, la densidad de datos y la estructura son el modelo):
- Enfermedad: `/home/user/pulmo/tools/EJEMPLO-cardio-enfermedad.md` (y su versión inglesa `EJEMPLO-cardio-enfermedad-EN.md`)
- Prueba diagnóstica: `/home/user/pulmo/tools/EJEMPLO-cardio-prueba.md`
- Personaje: `/home/user/pulmo/tools/EJEMPLO-cardio-personaje.md`

## Dónde se guarda cada ficha

- Castellano: `/home/user/pulmo/src/es/<sección ES>/<nº>-<slug ES>.md`
- Inglés: `/home/user/pulmo/src/en/<sección EN>/<nº>-<slug EN>.md` (mismo número que la española: así se emparejan).

Ejemplo: `src/es/enfermedades/05-epoc.md` y `src/en/conditions/05-copd.md`.

Crea las carpetas si no existen. No toques ningún otro archivo salvo tu JSON de imágenes (ver abajo). No ejecutes el generador (`build.py`).

## Cabecera (front matter)

Exactamente así, una clave por línea, sin comillas, sin líneas en blanco dentro, y **sin dos puntos extra que rompan la línea salvo en el valor** (el valor puede contener «:»):

```
---
title: EPOC (enfermedad pulmonar obstructiva crónica)
desc: Una o dos frases (máx. ~260 caracteres) que resumen la ficha; salen en las tarjetas, en Google y en el buscador.
img: epoc
img_alt: Texto alternativo breve de la imagen
img_pie: Pie de foto de una frase, genérico (la imagen exacta se elige después).
health: si
grupo: Enfermedades obstructivas de las vías respiratorias
rel: diagnostico/espirometria, farmacos/antimuscarinicos-de-accion-larga, tratamientos/rehabilitacion-respiratoria, guias-de-actuacion/epoc-estable
---
```

- `title`: el del catálogo (puedes acortarlo ligeramente si es muy largo).
- `img`: la clave de imagen del catálogo, tal cual.
- `img_pie` y `img_alt`: genéricos y prudentes («Radiografía de tórax con un derrame pleural», «Ilustración de los alvéolos pulmonares»), porque la foto definitiva se descarga después.
- `health: si` en todas las fichas de salud (enfermedades, diagnóstico, valores normales, tratamientos, fármacos, guías de actuación, novedades, cuidar los pulmones, preguntas). En personajes y en «el pulmón» no pongas `health`.
- `grupo`: el del catálogo, en el idioma de la ficha.
- `rel`: 3 a 6 fichas relacionadas, siempre con la **ruta española** `sección-es/slug-es`, también en las fichas inglesas.
- Personajes: en vez de `img_alt`/`img_pie`/`health`, usan `vida` (p. ej. `1781–1826`), `pais`, `campo`, `aporte` (una frase corta), `premio` (o `—`) e `img`. Mira el ejemplo de personaje.

## Recuadro «En resumen» (obligatorio en enfermedades, guías y novedades; recomendable en pruebas y tratamientos)

Justo después de la cabecera, antes del primer `##`:

```
**En resumen**

- **Qué es:** …
- **Cómo se diagnostica:** …
- **Cómo se trata:** …
- **Cuándo pedir ayuda:** …
```

En inglés: `**In brief**` con `What it is`, `How it is diagnosed`, `How it is treated`, `When to get help`. En pruebas adapta los cuatro puntos (Para qué sirve · Cómo se hace · Qué significa el resultado · Riesgos). En guías: Guía de referencia · Primer paso · Cuándo escalar · Cuándo derivar o ir a urgencias. En novedades: Qué es · Qué ha demostrado · Estado de aprobación · Para quién.

## Enlaces internos

- Dentro del cuerpo, enlaza con rutas relativas a la **versión española**, también en las fichas inglesas (el generador las convierte):
  - a otra ficha de la misma sección: `[asma](../asma/)`
  - a otra sección: `[espirometría](../../diagnostico/espirometria/)`
- Pon entre 8 y 18 enlaces internos por ficha, en el texto, donde ayuden al lector. Nunca a fichas que no existan en el catálogo.
- **No** pongas enlaces a Medicapedia ni a Farmacos.ai: el generador añade esos recuadros solo.
- Enlaces externos solo a fuentes fiables (guías, OMS, SEPAR, ERS, ATS, BTS, GINA, GOLD, MedlinePlus, NICE, CDC, ECDC, AEMPS/CIMA, EMA, PubMed, DOI).

## Estructura y extensión

Usa `##` para secciones y `###` para subsecciones. Tablas en Markdown cuando ayuden (valores, tipos, comparaciones, escalones de tratamiento). Negritas para las ideas clave. La última sección es siempre `## Fuentes` (en inglés `## Sources`), una lista numerada, que debe incluir **al menos dos guías o documentos de 2022-2026** cuando existan.

Cajas destacadas: un párrafo que empiece por `**Señales de alarma**`, `**Acude a urgencias**`, `**Actúa inmediatamente**` o `**Importante**` (en inglés `**Warning signs**`, `**Act immediately**` o `**Important**`) se muestra como recuadro de aviso. Úsalo para urgencias reales (llamar al **112**).

Alex quiere el contenido **muy amplio y profundo**, sobre todo en enfermedades, en espirometría y en las demás pruebas diagnósticas. Extensión de la ficha española (la inglesa, equivalente y completa):

- **Enfermedades: 1.900-2.800 palabras.** Esquema orientativo: En resumen · Qué es · En cifras (epidemiología con año y fuente, España y mundo) · Tipos o clasificación · Causas y factores de riesgo · Síntomas · Señales de alarma / cuándo ir a urgencias · Diagnóstico (pruebas, con **valores y umbrales** en tabla y enlaces a las fichas de diagnóstico) · Tratamiento (medidas generales, fármacos por familias con principios activos, procedimientos, enlazando a la guía de actuación si existe) · Pronóstico y complicaciones · Prevención · Vivir con… · Mitos y realidades · Qué preguntar en consulta · Fuentes.
- **Espirometría y función pulmonar (diagnóstico 01-12): 1.500-2.400 palabras.** Muy didácticas: para qué sirve, indicaciones y contraindicaciones, cómo prepararse (fármacos que suspender y cuánto tiempo, según ATS/ERS 2019 y SEPAR), cómo es la prueba paso a paso, criterios de calidad y repetibilidad, cómo se interpreta (LIN, z-score, ecuaciones GLI 2012 y GLI Global 2023, interpretación ERS/ATS 2022, patrones obstructivo, restrictivo, mixto y PRISm, gravedad por z-score), tablas con ejemplos de informes reales inventados como ejemplo didáctico (marcados como «ejemplo»), errores frecuentes, límites, preguntas frecuentes.
- **Resto de pruebas diagnósticas: 1.200-1.900 palabras.** Para qué sirve, cómo se prepara, cómo es, riesgos, cómo se interpreta (valores), límites, qué preguntar.
- **Tratamientos y fármacos: 1.100-1.700 palabras.** Para fármacos: cómo actúan, principios activos (nombre genérico y ejemplos de dispositivos; dosis solo si son estándar), para quién, efectos adversos, interacciones, qué vigilar, técnica de inhalación si aplica, preguntas frecuentes.
- **Guías de actuación terapéutica: 1.400-2.200 palabras.** Son resúmenes prácticos de las guías vigentes para pacientes informados y profesionales de primaria: Guía de referencia (nombre exacto, sociedad y año; en España GEMA, GesEPOC, normativas SEPAR; internacionales GINA, GOLD, ERS/ATS, BTS, NICE, ESC/ERS, OMS) · Valoración inicial · Algoritmo o escalones de tratamiento (en tabla) · Criterios de gravedad, de ingreso y de derivación · Seguimiento · Qué ha cambiado en la última edición · Errores frecuentes · Fuentes. Deja claro que es un resumen divulgativo y que la decisión es del equipo médico.
- **Novedades y avances: 1.000-1.600 palabras.** Qué es y cómo actúa · Los ensayos clave (nombre del ensayo, año, revista, población, resultado principal con cifras) · Estado de aprobación (EMA, FDA, AEMPS) **solo con lo que sepas con seguridad**, indicando el mes y año; si no estás seguro de la situación en España, dilo y remite a CIMA · Para quién · Límites, dudas y coste · Qué falta por saber · Fuentes.
- Valores normales: 900-1.400 palabras, con tablas claras (adultos, por sexo y edad si aplica), unidades, cifras objetivo, cómo medirlo bien, qué hacer si sale alterado.
- El pulmón (anatomía y fisiología): 800-1.300 palabras, con cifras curiosas y precisas.
- Cuidar los pulmones: 900-1.300 palabras, basado en evidencia, separando lo demostrado de los mitos.
- Personajes: 700-1.100 palabras: Quién fue · Su gran aportación (contexto científico) · Otras aportaciones · Anécdotas verificadas · Su legado hoy (enlazando a las fichas clínicas) · Fuentes.
- Preguntas frecuentes: 600-1.000 palabras, empezando por la respuesta corta.

## Rigor

- Guías de referencia (cita solo las ediciones que conozcas con seguridad): GINA (informes 2024 y 2025), GEMA 5.4 (2024) y posteriores si las conoces, GOLD (informes 2024, 2025 y 2026 si lo conoces), GesEPOC 2021 y sus actualizaciones, normativas SEPAR, ATS/ERS 2019 (estandarización de la espirometría), ERS/ATS 2022 (interpretación de la función pulmonar), ERS/ATS 2017 y actualización 2021 de la DLCO, GLI 2012 y GLI Global 2023, ATS/ERS/JRS/ALAT 2022 (FPI y fibrosis pulmonar progresiva), ESC/ERS 2022 (hipertensión pulmonar), ESC 2019 (embolia pulmonar), ERS 2017 y SEPAR 2018 (bronquiectasias), ERS 2020 (tos crónica), ATS/IDSA 2019 y SEPAR (neumonía), BTS 2023 (enfermedad pleural), Documento Internacional de Consenso sobre apnea obstructiva del sueño 2022 (SES/SEPAR), OMS (guías consolidadas de tuberculosis 2022-2025), BTS/NICE/SIGN 2024 (asma), NICE NG115 (EPOC), ESMO y NCCN (cáncer de pulmón), OMS, ECDC, CDC, AEMPS/CIMA, EMA, MedlinePlus, NHLBI.
- Cifras con su fuente y año en el propio texto («según el estudio EPISCAN II, de 2021…»). No inventes cifras, estudios, DOI ni URL. Si no estás seguro del DOI, cita sin DOI (autores, título, revista, año). Es preferible una cita menos detallada que una inventada. Si tienes una herramienta de búsqueda web, úsala con moderación para comprobar datos recientes de los que dudes (aprobaciones de 2024-2026, cifras nuevas).
- Distingue claramente lo establecido, lo que está en investigación y lo que se vende sin pruebas.
- Nunca recomiendes cambiar o suspender medicación sin consultar. Emergencias: **112** en España (en inglés: «112 in Europe, or your local emergency number»).
- Lenguaje respetuoso: «personas con EPOC», no «epocosos» ni «enfermos de EPOC»; evita «sufrir» y «víctima».
- Ortografía y términos: EPOC, FEV1 (puedes escribir FEV₁ en el texto), FVC, FEV1/FVC, LIN (límite inferior de la normalidad), DLCO, FeNO, TC (no TAC), «broncodilatador», «inhalador de cartucho presurizado», «inhalador de polvo seco», «cámara espaciadora», «oxigenoterapia», «neumotórax», «tromboembolismo pulmonar (TEP)».
- Inglés: británico (oedema, haemoptysis, anaemia, ageing, paediatric), mismo contenido y profundidad que la española (no un resumen), adaptando lo que sea solo de España (menciona la cifra española y añade, si la sabes, la de Reino Unido o EE. UU.). En inglés usa «salbutamol (albuterol in the US)».

## Imágenes (tu JSON)

Para cada clave `img` de tus fichas, busca en Wikimedia Commons uno a tres archivos con **licencia libre** (dominio público, CC0, CC BY, CC BY-SA) que ilustren bien el tema: radiografías y TC didácticas, ilustraciones anatómicas (por ejemplo, las de Blausen Medical, CC BY), fotografías de inhaladores, espirómetros, broncoscopios, microscopía. Para personajes, un retrato del personaje (dominio público si es antiguo; para personas vivas, una foto con licencia CC si existe; si no hay, deja la lista vacía).

Guarda un JSON en `/home/user/pulmo/tools/img/<tu-lote>.json`:

```
{
  "epoc": {"files": ["Copd versus healthy lung.jpg", "Otro archivo.jpg"], "wiki": "Chronic obstructive pulmonary disease", "q": "COPD lungs illustration"},
  "p-laennec": {"files": ["Laennec.jpg"], "wiki": "René Laennec", "q": "René Laennec portrait"}
}
```

`files` son nombres exactos de archivo de Commons (sin «File:»), por orden de preferencia; `wiki` es el título del artículo de la Wikipedia inglesa sobre el tema; `q` una búsqueda de respaldo. Comprueba que un archivo existe con `curl -s "https://commons.wikimedia.org/w/api.php?action=query&format=json&titles=File:Nombre%20del%20archivo.jpg&prop=imageinfo"` (si la respuesta contiene `"missing"`, no existe). Espera 1 segundo entre peticiones. Si no puedes comprobarlo, pon los nombres que conozcas con seguridad; después se descargan y se verifica la licencia.

## Al terminar

Ejecuta `python3 /home/user/pulmo/tools/check.py <tus archivos .md>`: comprueba la pareja ES/EN, la cabecera, que todos los enlaces `../` apuntan a slugs del catálogo, el recuadro «En resumen» y que la ficha termina con `## Fuentes` / `## Sources`, y cuenta las palabras. Corrige lo que señale. Responde con una lista breve de los archivos creados, el número de palabras de cada ficha española y cualquier dato que no pudiste verificar.
