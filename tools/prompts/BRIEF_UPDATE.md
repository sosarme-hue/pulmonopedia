# Common brief: Pulmonopedia (pulmonopedia.com) — content update, Nov 2026

Project: /home/user/pulmo. Static site generator (build.py + build_extra.py) for a respiratory-medicine encyclopedia in Spanish (src/es) and English (src/en).
Today is 28 Nov 2026. Author: Alejandro Rosàs, family doctor. Audience: patients and the general public; plain language, accurate, no alarmism.

- Catalogue: CATALOGO.txt (ES section | EN section | nº | ES slug | EN slug | titles | groups | img). Each ES file src/es/<sec>/NN-<slug>.md has an EN twin src/en/<sec_en>/NN-<slug_en>.md.
- Format reference: read GUIA.md and two existing files before editing.
- Validator: `python3 tools/check.py <files>` must report 0 errors for every file you touch (last section must be "## Fuentes"/"## Sources"; internal links like ../../enfermedades/asma/ must exist; no Medicapedia/Farmacos.ai links in the body).
- Do NOT run build.py (another process builds; concurrent builds clash). Do NOT touch files outside your assignment. Do not touch git, dist/, assets/.
- Never invent a reference, DOI, figure, approval or date. Verify with WebSearch/WebFetch. If you cannot verify, leave it out or word it cautiously. Prefer primary sources: the guideline itself (GOLD, GINA, GEMA, SEPAR, ERS/ATS, BTS, NICE, ACCP/CHEST, ESC/ERS, AASM, WHO, ECDC, EMA/AEMPS, CDC), with year, and URL or DOI.
- Alex's requirement (verbatim): «SOBRETODO FUENTES ACTUALES TAMBIEN, DE 2024 A 2026 Y GUIAS MEDICAS ACTUALIZADAS 100%». So: every clinical file must cite the CURRENT version of each guideline it relies on (as of Nov 2026), and include sources from 2024-2026. If the latest guideline genuinely is older (e.g. ERS/ATS interpretation standard 2022), keep it, say it is the current version, and add a 2024-2026 update/review/statement that supports the text. If the content contradicts the current guideline, fix the text (ES and EN identically).
- Keep ES and EN in sync: every change in one language goes into the other.
- Final report (short, under 250 words): files changed, which guideline versions you updated (old → new), any claim you removed or could not verify.
