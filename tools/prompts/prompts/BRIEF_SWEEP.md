# Sweep brief: update stale guideline versions (Pulmonopedia)

Read tools/prompts/BRIEF_UPDATE.md (common rules). Then, in YOUR files only, find mentions of outdated versions and update them:
  grep -n "GOLD 202[0-5]\|GINA 202[0-5]\|GEMA 5\.[0-4]\|GesEPOC 20[12][0-9]" <files>

Verified current versions (already checked by other agents; do NOT spend web searches re-verifying these):
- GOLD 2026 report (published Nov 2025) is the reference. GOLD 2027 was presented in November 2026; reported changes: a LAMA is preferred as initial treatment in group A; new definitions of early, mild and young COPD; pre-COPD redefined; more on CT (mucus plugs), rehabilitation, non-drug care and cardiovascular disease. Wording to use: "GOLD 2026 (y el informe GOLD 2027, presentado en noviembre de 2026)" only where the change matters; otherwise simply "GOLD 2026". Source line: Global Initiative for Chronic Obstructive Lung Disease. Global Strategy for the Diagnosis, Management, and Prevention of COPD, 2026 report. https://goldcopd.org/
- GINA 2026 (May 2026): no SABA-only reliever for children 6-11 (step 1 uses an anti-inflammatory reliever); budesonide-formoterol as needed (MART/AIR) preferred track in adults and adolescents. https://ginasthma.org/reports/
- GEMA 5.5 (2025): adds clinical remission as treatment goal. https://www.gemasma.com/
- GesEPOC 2025: Arch Bronconeumol 2025;61:766-82.
- WHO Global TB report 2025 (figures for 2024: 10.7 M cases, 1.23 M deaths).
Rules: Historical statements stay ("GINA 2019 dejó de recomendar el SABA solo" is history — keep). Only update claims of what the CURRENT guideline says and the source list. If the content of a recommendation changed (e.g. children 6-11 SABA alone), fix the text. Keep ES and EN identical in content. Run python3 tools/check.py on every changed file. Do not run build.py. Report briefly (under 150 words).
