# Concept cards for Fix my misses, in outline order. Each card's points must appear in its linked guide section.
import os, runpy
_CMAP = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "items-ah4.py"))["CMAP"]
HE, CI, HY, HT, PO, PR, HV, AI, AL = ("Hepatitis", "Cirrhosis & liver failure", "Hypothyroidism", "Hyperthyroidism",
                                      "Hypoparathyroidism", "Hyperparathyroidism", "HIV", "AIDS", "Allergies & anaphylaxis")
_C = [
 ("h1", HE, "Hepatitis: spread, signs and labs", "Hepatitis & Cirrhosis slides", [
   "Hepatitis A and E: fecal-oral. Hepatitis B and C: blood and body fluids.",
   "Signs: RUQ pain, jaundice, clay stools, dark amber urine, itching, flu-like symptoms.",
   "IgM anti-HAV confirms hepatitis A; HBV DNA with high ALT and AST means chronic hepatitis B.",
   "Labs: AST, ALT, bilirubin and ammonia up; albumin down; PT and PTT prolonged; platelets down.",
   "Confusion or non-traumatic bruising is not expected: the liver is failing."]),
 ("h2", HE, "Hepatitis: treatment and teaching", "Hepatitis & Cirrhosis slides", [
   "Nothing liver-toxic: no alcohol, no acetaminophen.",
   "Metoclopramide is the safest antiemetic; avoid prochlorperazine and promethazine.",
   "Diet: low fat, fruits, vegetables, whole grains, small frequent meals, fluids.",
   "Oral antivirals daily for a year; interferon weekly for 6-12 months.",
   "Transplant rejection (days 4-10): fever, RUQ pain, tachycardia, jaundice."]),
 ("c1", CI, "Cirrhosis: what happens and how it looks", "Jeopardy review; Hepatitis & Cirrhosis slides", [
   "Scarring blocks blood flow through the liver and causes portal hypertension.",
   "Portal hypertension: ascites, edema, varices, hemorrhoids, abdominal veins, high ammonia, low vitamin K.",
   "Risk factors: hepatitis C, alcohol, biliary disease, fatty liver (NAFLD, NASH).",
   "Signs: jaundice, large girth, petechiae, spider angiomas, liver palms, asterixis."]),
 ("c2", CI, "Ascites, paracentesis and liver biopsy", "Jeopardy review", [
   "Sodium under 2 g a day; spironolactone and furosemide.",
   "Before paracentesis: baseline VS, girth, bowel sounds, IV access, have the client void.",
   "After paracentesis: VS every 15 minutes for 1-2 hours; girth should decrease; hematuria means bladder puncture.",
   "After liver biopsy: bedrest, lie on the right side or sandbag the site; watch for tachycardia and hypotension."]),
 ("c3", CI, "Esophageal varices and bleeding risk", "Jeopardy review; slide practice question", [
   "Vitamin K deficiency causes prolonged clotting; monitor PT, INR, PTT and platelets.",
   "Beta blockers lower portal pressure; hold them if the client actively hemorrhages.",
   "Banding, sclerotherapy, or a Sengstaken-Blakemore tube for bleeding varices.",
   "Bleeding precautions: soft toothbrush, electric razor, no rectal temps, smallest needle."]),
 ("c4", CI, "Hepatic encephalopathy, hepatorenal syndrome and SBP", "Hepatitis & Cirrhosis slides; Jeopardy review", [
   "Moderate protein (1.2-1.5 g/kg/day) with small frequent meals.",
   "Lactulose goal: 2-3 stools a day, falling ammonia, better mentation. Neomycin also lowers ammonia.",
   "Hepatorenal syndrome: rising BUN and creatinine with hyponatremia.",
   "Spontaneous bacterial peritonitis: fever, abdominal pain, confusion; antibiotics."]),
 ("y1", HY, "Hypothyroidism: causes, signs and labs", "Thyroid & Parathyroid slides; Jeopardy review", [
   "Most common in women 30-60; Hashimoto's is the most common cause.",
   "Signs: fatigue, bradycardia, weight gain despite poor appetite, cold intolerance, constipation, heavy menses.",
   "Primary hypothyroidism: low T3 and T4 with a high TSH.",
   "Goiter: thyroid enlargement from excess TSH; auscultate an enlarged thyroid for bruits."]),
 ("y2", HY, "Levothyroxine and hypothyroid care", "Jeopardy review; Thyroid & Parathyroid slides", [
   "Levothyroxine in the morning, empty stomach, full glass of water, same time daily, for life.",
   "Report chest pain or shortness of breath; caution with cardiac history.",
   "Tell all providers: sedatives and narcotics accumulate and doses may need lowering.",
   "Warm gently; rapid warming can cause hypotension."]),
 ("y3", HY, "Myxedema coma", "Thyroid & Parathyroid slides; Jeopardy review", [
   "Triggered by infection, stroke, trauma or medications.",
   "First sign: deteriorating mental status.",
   "Hypothermia, hypoventilation, hypoglycemia, hyponatremia, profound bradycardia and hypotension."]),
 ("t1", HT, "Hyperthyroidism: causes, signs and labs", "Thyroid & Parathyroid slides; Jeopardy review", [
   "Graves' disease is the most common cause.",
   "Signs: tachycardia, weight loss with increased appetite, heat intolerance, diarrhea, nervousness, insomnia, exophthalmos.",
   "Primary hyperthyroidism: high T3 and T4 with a low TSH; secondary has a high TSH."]),
 ("t2", HT, "Antithyroid medications and hyperthyroid care", "Jeopardy review; Thyroid & Parathyroid slides", [
   "Methimazole (first choice) and PTU block hormone synthesis; take at the same time daily.",
   "No PTU in the 2nd or 3rd trimester; watch for hypothyroidism.",
   "Beta blockers such as metoprolol lower heart rate.",
   "Exophthalmos: eye drops, tape lids at night, head up, no smoking, sunglasses outdoors only."]),
 ("t3", HT, "Thyroid storm", "Jeopardy review; slide practice question", [
   "Poorly managed hyperthyroidism: tachycardia, hypertension, fever, tremors, tachypnea, confusion.",
   "Priority 1: airway and breathing. Priority 2: fluid resuscitation.",
   "Cooling blanket, acetaminophen, quiet room, seizure precautions."]),
 ("t4", HT, "Thyroidectomy", "Jeopardy review", [
   "Before surgery: antithyroid drugs, iodine to reduce blood flow, beta blockers.",
   "After surgery: watch for hypocalcemia; calcium gluconate.",
   "Semi-Fowler's with the head midline; O2 and a trach kit at the bedside.",
   "Check behind the neck for bleeding; check speech for laryngeal nerve damage; stridor is an emergency."]),
 ("p1", PO, "Hypoparathyroidism", "Thyroid & Parathyroid slides; slide practice question", [
   "Too little PTH means low calcium and high phosphorus.",
   "CATS: convulsions, arrhythmias, tetany, spasms and stridor; Chvostek and Trousseau signs.",
   "Airway is the priority (laryngospasm).",
   "IV calcium slowly over 10-15 minutes; oral calcium, vitamin D, phosphate binders.",
   "Eat calcium-rich, low-phosphorus foods; avoid cola, deli meat, fast food."]),
 ("q1", PR, "Hyperparathyroidism", "Thyroid & Parathyroid slides; Jeopardy review", [
   "Too much PTH means high calcium and low phosphorus; often an adenoma in women over 50.",
   "Kidney stones, bone pain and fractures, constipation, lethargy, shortened QT.",
   "Fluids to 3 L a day, IV saline, furosemide, low-calcium diet, strain urine, lift sheets.",
   "Calcitonin lowers calcium in emergencies; PTH raises calcium, calcitonin lowers it."]),
 ("v1", HV, "HIV: transmission, replication and stages", "HIV slides; Jeopardy review", [
   "Spread by blood, semen, vaginal fluid and breast milk; not by saliva, tears, sweat, urine or feces.",
   "Normal CD4 500-1,500. Stage 1: 500 or more. Stage 2: 200-499. Stage 3 (AIDS): under 200.",
   "Acute infection: flu-like, very high viral load, can transmit before the test turns positive.",
   "No vaccine; normal life span with treatment."]),
 ("v2", HV, "HIV testing, PrEP and exposure", "HIV slides; Jeopardy review", [
   "Opt-out screening for everyone 15-65; yearly if high risk.",
   "Rapid test results in 5-30 minutes; confirm a positive in the lab.",
   "Window period: test may be negative early; repeat testing.",
   "PrEP: Truvada (tenofovir and emtricitabine) daily.",
   "Needlestick: report, document, ask permission to test, wash; never squeeze."]),
 ("v3", HV, "Antiretroviral therapy and teaching", "HIV slides; Jeopardy review", [
   "At least 3 medications from 2 classes, taken on time.",
   "Goal: undetectable viral load and rising CD4 within about 6 weeks.",
   "Treatment failure is most often missed doses; monitor kidney and liver function.",
   "Condoms every time, bleach for blood spills, avoid raw meat and eggs, someone else changes the litter box."]),
 ("x1", AI, "AIDS and opportunistic infections", "HIV slides; Jeopardy review", [
   "AIDS: CD4 under 200 or any AIDS-defining illness.",
   "AIDS-defining: PCP, candidiasis beyond the mouth, TB, wasting, Kaposi's sarcoma, CMV retinitis, cryptococcal meningitis.",
   "Report: new cough, dyspnea on exertion, night sweats, severe headache, vision blurring, diarrhea, new lesions, mental status change.",
   "Low CD4 may blunt fever."]),
 ("x2", AI, "OI prophylaxis and home care in AIDS", "HIV slides; Jeopardy review", [
   "Sulfamethoxazole-trimethoprim when CD4 is 200 or less; stop when over 200 for 3 months.",
   "Bactrim allergy can appear 7-14 days later as a rash.",
   "Small, frequent, nutrient-dense meals; hand washing is the most important precaution.",
   "Routine immunizations and pneumococcal vaccine every 5 years."]),
 ("a1", AL, "Immune assessment", "Assessment of Immune Function slides; Jeopardy review", [
   "Eosinophils rise with allergies; neutrophils with acute infection; monocytes with chronic infection.",
   "Hold glucocorticoids, antihistamines, H2 blockers and NSAIDs 5 days before skin testing.",
   "A wheal within 15 minutes is a positive skin test."]),
 ("a2", AL, "Type I hypersensitivity and allergic rhinitis", "Hypersensitivity slides; Jeopardy review", [
   "Type I (immediate) is allergies; hay fever is most common; anaphylaxis is most severe.",
   "Less drowsy antihistamines: fexofenadine, loratadine, cetirizine; diphenhydramine causes drowsiness.",
   "Montelukast blocks leukotrienes; cromolyn stabilizes mast cells.",
   "Avoid pollen: stay in on high-count days, windows closed in the morning; watch 30 minutes after allergy shots."]),
 ("a3", AL, "Anaphylaxis", "Hypersensitivity slides; Jeopardy review; slide practice question", [
   "Early: dyspnea, hives, anxiety, angioedema, hoarseness, stridor. Late: airway closure and circulatory collapse.",
   "Hypotension with tachycardia.",
   "First action: stop the offending drug; for an IV, new tubing and normal saline.",
   "Epinephrine IM every 5-15 minutes, then IV; then oxygen, IV diphenhydramine, IV methylprednisolone, albuterol.",
   "Teach the EpiPen; glucagon if on a beta blocker."]),
 ("a4", AL, "Hypersensitivity types II-V and latex", "Hypersensitivity slides", [
   "Type II: transfusion reaction. Type III: lupus, RA. Type IV: delayed, poison ivy, TB test, latex. Type V: Graves'.",
   "Type IV appears 24-72 hours after exposure.",
   "Latex can be mixed type I and IV, so it can cause anaphylaxis; avoid latex."]),
]
CONCEPTS = [{"id": cid, "unit": unit, "title": title, "source": src, "points": pts, "items": _CMAP[cid]} for cid, unit, title, src, pts in _C]
