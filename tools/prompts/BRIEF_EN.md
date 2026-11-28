# Brief: English edition of Pulmonopedia's extra pages

Project /home/user/pulmo. Spanish data lives in src/es/; you create English versions in src/en/. Translate into natural, plain British-leaning international English for patients (use "COPD", "sleep apnoea" is fine but be consistent with existing EN files: check src/en/conditions/asthma.md style first, e.g. `ls src/en/conditions | head`).
- Keep HTML tags and Markdown structure exactly. Keep internal link PATHS UNCHANGED (Spanish paths like ../../enfermedades/asma/ or {E}asma/) — a script will convert them to English paths afterwards. Translate only link text.
- Translate titles of Spanish-language references only where they are descriptions; keep bibliographic titles as published. Where a Spanish-only patient resource has an English equivalent you know well, you may keep the Spanish one; don't invent URLs.
- Python files must stay valid: `python3 -c "import runpy; runpy.run_path('FILE')"` must work. Keep variable names identical.
- Do NOT run build.py, touch git, dist/, or files outside your assignment.
- Final report: under 120 words.
