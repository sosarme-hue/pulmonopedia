---
title: Robotic bronchoscopy and artificial intelligence in respiratory medicine
desc: Robotic bronchoscopes reach small nodules in the outer lung more precisely, and artificial intelligence helps read CT scans, X-rays and spirometry. What they have shown, what is approved and what their limits are.
img: n-robotica
img_alt: Bronchoscope during an examination of the airways
img_pie: Bronchoscopy lets doctors see inside the bronchi and take samples; robotic platforms reach the finest branches.
health: si
grupo: Technology
rel: diagnostico/broncoscopia, enfermedades/nodulo-pulmonar, diagnostico/ebus-y-biopsias-pulmonares, diagnostico/tc-de-torax, novedades/cribado-del-cancer-de-pulmon-en-europa
---
**In brief**

- **What it is:** Robotic bronchoscopy uses a thin, stable catheter, guided by a 3D map built from the patient's CT, to reach nodules in the outer lung and biopsy them. Artificial intelligence (AI) refers to programs trained on thousands of images or tests that detect, measure or classify findings.
- **What it has shown:** Robotic platforms achieve diagnostic yields of around 75-85% in peripheral nodules, with few pneumothoraces; the randomised RELIANT trial (2025) found them non-inferior to electromagnetic navigation. AI matches or outperforms specialists in specific tasks (detecting nodules, reading spirometry), but few trials have measured patient outcomes.
- **Approval status:** The Monarch (2018), Ion (2019) and Galaxy (2023) platforms are FDA-cleared and several carry the CE mark in Europe. Dozens of chest imaging AI programs have CE marking or FDA clearance. Since 2021 the WHO has recommended computer-aided reading of X-rays for tuberculosis screening.
- **Who it is for:** People with a suspicious peripheral lung nodule who need a diagnosis and, for AI, any patient whose tests are read by a team that uses it as support.

## What it is and how it works

### The problem: small, distant nodules

With [CT screening](../cribado-del-cancer-de-pulmon-en-europa/) and growing use of [chest CT](../../diagnostico/tc-de-torax/), more and more small [lung nodules](../../enfermedades/nodulo-pulmonar/) are being found, often in the **periphery** of the lung. Conventional [bronchoscopy](../../diagnostico/broncoscopia/) reaches the large airways well, but for peripheral lesions under 2 cm its **diagnostic yield** was around **30-60%**. The alternative, **CT-guided needle biopsy through the chest wall**, is more accurate (around 90%) but causes **pneumothorax in 15-25%** of cases, some of which need a drain.

### Robotic bronchoscopy

A robot holds and steers a **thin catheter (about 3.5-4.4 mm)** that the bronchoscopist controls with a handset. Before the procedure, software reconstructs the airways in 3D from the CT and **plots a route** to the nodule. The main platforms are:

| Platform | Guidance technology | FDA clearance |
|---|---|---|
| **Monarch** (Auris Health, Johnson & Johnson) | Electromagnetic + vision and robot kinematics | 2018 |
| **Ion** (Intuitive Surgical) | **Shape-sensing optical fibre** tracking the catheter in real time | 2019 |
| **Galaxy** (Noah Medical) | Electromagnetic + integrated tomosynthesis | 2023 |

Their advantages over traditional guided bronchoscopy are **stability** (the catheter does not move as the needle passes), the ability to **turn tight corners** and to reach finer airways. They are increasingly combined with **cone-beam CT** or augmented fluoroscopy in the procedure room, which confirm that the needle is **inside the lesion** before sampling. During the same anaesthetic, **EBUS** can be performed to stage the mediastinal lymph nodes (see [EBUS and lung biopsies](../../diagnostico/ebus-y-biopsias-pulmonares/)).

### Artificial intelligence

AI in respiratory medicine relies mainly on **deep learning**: neural networks trained on thousands of labelled images. Its main applications:

- **[Chest X-ray](../../diagnostico/radiografia-de-torax/)**: detecting nodules, pneumothorax, effusions or signs of [tuberculosis](../../enfermedades/tuberculosis/), and prioritising urgent films.
- **CT**: detecting nodules and **measuring their volume**, estimating the probability of malignancy, quantifying **emphysema** or fibrosis in [interstitial lung disease](../../enfermedades/enfermedades-pulmonares-intersticiales/).
- **Lung function tests**: checking the quality of [spirometry](../../diagnostico/espirometria/) and suggesting an interpretation.
- **Sleep**: automatically scoring [polysomnography](../../diagnostico/polisomnografia-y-poligrafia/).

## The key studies

### Guided and robotic bronchoscopy

- **NAVIGATE** (Folch and colleagues, *J Thorac Oncol*, 2019): a prospective study of more than 1,000 patients using **electromagnetic navigation** (no robot). Twelve-month diagnostic yield **73%** and pneumothorax around 4%. It is the benchmark against which robots are compared.
- **BENEFIT** (Chen and colleagues, *Chest*, 2021): the first prospective multicentre study of Monarch. It localised the lesion in 96% of cases and reached a diagnosis in about three in four, with few complications.
- **Ion series**: several prospective studies and large registries (including one from the Mayo Clinic with more than 2,000 lesions) report yields of **75-85%** and pneumothorax in about **1-3%**.
- **RELIANT** (*Am J Respir Crit Care Med*, 2025): the first **randomised trial** comparing robotic bronchoscopy with electromagnetic navigation, in 411 patients. Yield **77.8% vs 75.5%**: the robot was **non-inferior**, but not superior.

**Important**: studies define "diagnostic yield" differently (some count a non-specific "non-malignant" result as a success). In **2024**, the ATS and ACCP proposed **standardised definitions**, which give somewhat lower and more comparable figures.

### Artificial intelligence

- **Ardila and colleagues** (*Nature Medicine*, 2019, Google): a model analysing the whole low-dose CT estimated cancer risk with accuracy (AUC 0.94) similar to or better than six radiologists.
- **Sybil** (Mikhael and colleagues, *J Clin Oncol*, 2023, MIT and Massachusetts General Hospital): predicts 1-6 year lung cancer risk from **a single low-dose CT**, without marking nodules. It has been externally validated in cohorts from the USA, Taiwan and elsewhere, but at the time of writing it is a **research tool** without commercial authorisation.
- **Topalovic and colleagues** (*Eur Respir J*, 2019): an AI program interpreted full lung function tests in line with ATS/ERS rules in 100% of cases and got the diagnosis right in **82%**, versus **45%** for 120 respiratory physicians.
- **Tuberculosis**: since **2021** the **WHO** has recommended computer-aided detection on chest X-rays as an alternative to human reading for tuberculosis screening in people over 15, especially where radiologists are scarce.

## Approval status

- **Robotic bronchoscopy**: cleared by the **FDA** (Monarch 2018, Ion 2019, Galaxy 2023); Monarch and Ion carry the **CE mark** and are used in Europe. In **Spain**, robotic platforms are available in a still small number of public and private hospitals, mainly referral centres; in the UK, a growing number of NHS centres have adopted them. It is not a medicine, so it does not appear in CIMA; availability depends on each hospital.
- **Chest imaging AI**: the FDA has cleared dozens of programs to detect nodules, pneumothorax or effusions, and some to estimate the **malignancy risk** of a nodule on CT (for example, one in 2021 and a different one in early 2026). In Europe they are marketed as **CE-marked medical devices** under Regulation (EU) 2017/745.
- The **EU Artificial Intelligence Act** (Regulation (EU) 2024/1689) classes AI used as a medical device as **high-risk** and adds obligations on transparency, human oversight and data management that apply in stages up to 2027.

## Who it is for

- **Robotic bronchoscopy**: people with a **peripheral** nodule suspected to be cancer, especially if it is small, if needle biopsy through the chest wall is risky (because of severe [COPD](../../enfermedades/epoc/) or emphysema) or if staging in the same session is helpful. The choice between robot, navigation, needle biopsy or straight-to-surgery is made by the **tumour board**.
- **AI**: it is not "ordered" like a test. If your hospital uses it, it acts as a **second reader** or filter: there must always be a professional who reviews and signs the report.

## Limits, doubts and cost

- **Cost**: a robot costs hundreds of thousands of euros or pounds, plus single-use equipment for each procedure, and requires specific training.
- **CT-to-body divergence**: under anaesthesia, part of the lung collapses (atelectasis) and the nodule may "move" relative to the map; that is why real-time imaging is added.
- **It has yet to be shown** that the robot improves important outcomes (earlier diagnosis, fewer unnecessary operations, longer survival) compared with other techniques.
- **AI**: programs may perform worse in hospitals, scanners or populations different from those they were trained on (**bias** and poor generalisation). There is also **automation bias**: trusting the machine too much. Few programs have trials showing benefit for patients.
- **Privacy**: training and using AI requires clinical data that must be protected under the General Data Protection Regulation.

**Warning signs**: after any bronchoscopy with biopsy, go to the emergency department or call **112 in Europe, or your local emergency number**, if you have **sudden chest pain with breathlessness** (possible [pneumothorax](../../enfermedades/neumotorax/)) or **cough up a lot of blood** ([haemoptysis](../../enfermedades/hemoptisis/)).

## What we still need to know

- Whether robotic bronchoscopy will allow **diagnosis and treatment in one session**: **microwave or radiofrequency ablation** of small tumours through the airway is being studied but is still experimental (see [therapeutic bronchoscopy](../../tratamientos/broncoscopia-terapeutica/)).
- Whether AI can **reduce false positives** in screening and **select** better who should be screened.
- How to build AI into **spirometry interpretation** with the new reference equations (see [the new way to read spirometry](../espirometria-moderna-gli-y-ecuaciones-sin-raza/)).
- Large language models (such as chatbots) are being studied to draft reports or answer patients' questions, but they **do not replace** medical advice and can be wrong.

## Sources

1. Folch EE, et al. Electromagnetic navigation bronchoscopy for peripheral pulmonary lesions: one-year results of the prospective, multicenter NAVIGATE study. *J Thorac Oncol*. 2019;14:445-58.
2. Chen AC, et al. Robotic bronchoscopy for peripheral pulmonary lesions: a multicenter pilot and feasibility study (BENEFIT). *Chest*. 2021;159:845-52.
3. Robotic versus electromagnetic bronchoscopy for peripheral pulmonary lesions: a randomized trial (RELIANT). *Am J Respir Crit Care Med*. 2025.
4. Ardila D, et al. End-to-end lung cancer screening with three-dimensional deep learning on low-dose chest computed tomography. *Nat Med*. 2019;25:954-61.
5. Mikhael PG, et al. Sybil: a validated deep learning model to predict future lung cancer risk from a single low-dose chest computed tomography. *J Clin Oncol*. 2023;41:2191-200.
6. Topalovic M, et al. Artificial intelligence outperforms pulmonologists in the interpretation of pulmonary function tests. *Eur Respir J*. 2019;53:1801660.
7. World Health Organization. WHO consolidated guidelines on tuberculosis. Module 2: screening. Systematic screening for tuberculosis disease. 2021.
8. Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence. *OJEU*. 2024.

**Recent guidelines and documents (2022-2026)**

9. American Thoracic Society and American College of Chest Physicians. Research statement on standardised definitions of diagnostic yield in lung lesion biopsy. 2024.
10. EU Artificial Intelligence Act (2024) and World Health Organization. Ethics and governance of artificial intelligence for health: guidance on large multi-modal models. 2024.

*Sources reviewed and updated in November 2026.*
