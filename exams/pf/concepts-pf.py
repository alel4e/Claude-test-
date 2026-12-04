# Concept cards for Fix my misses, in teaching (blueprint) order. Each card's points must appear in its linked guide section.
# The Unit 4 cards (m, o, e, b, d) come from exams/peds4/concepts-peds4.py with their topic names mapped.
import os, runpy
_H = os.path.dirname(os.path.abspath(__file__))
_CMAP = runpy.run_path(os.path.join(_H, "items-pf.py"))["CMAP"]
_P4 = runpy.run_path(os.path.join(_H, "..", "peds4", "concepts-peds4.py"))["CONCEPTS"]
HR, CO, HP, HO, CD, RE, CA, RN, GI, DE, NE = ("High Risk Newborn", "Concepts", "Health Promotion & Maintenance", "Care of the Hospitalized Child",
    "Communicable Diseases", "Respiratory", "Cardiac", "Renal", "GI", "Derm", "Neuro")
HRS, COS, HPS, HOS, CDS = "High-Risk Newborn outline", "Concepts outline", "Health Promotion outline", "Hospitalized Child outline", "Communicable Diseases outline"
RES, CAS, RNS, GIS, DES, NES = "Respiratory outline", "Cardiovascular outline", "Renal outline", "GI outline", "Dermatological outline", "Neurological outline"
_C = [
 ("h1", HR, "Priorities and breathing in the high-risk newborn", HRS + "; Final Jeopardy", [
   "Priority order: respirations, circulation, thermoregulation, nutrition/fluids, infection prevention, family, developmental care.",
   "Count respirations for a full minute with the infant quiet; normal is 30-60.",
   "Apnea: stimulate first, then PPV, then a code; caffeine reduces episodes.",
   "RDS is a surfactant shortage: grunting, flaring, retractions, ground-glass x-ray; surfactant goes through the ETT.",
   "BPD: fluid limits, extra calories, diuretics and RSV prophylaxis."]),
 ("h2", HR, "Thermoregulation", HRS + "; Final Jeopardy", [
   "Normal infant temperature is 36.5-37.5 C; hypothermia is under 36 C.",
   "Cold stress causes hypoglycemia, less surfactant, more oxygen use and metabolic acidosis.",
   "Heat is lost by evaporation, radiation, convection and conduction.",
   "A neutral thermal environment minimizes energy and oxygen use and helps growth."]),
 ("h3", HR, "Feeding and NEC", HRS + "; Final Jeopardy", [
   "Suck-swallow coordination develops at 34 weeks; before that, gavage feeds.",
   "Expected weight gain is 20-30 grams a day.",
   "NEC: distension, bloody stools, residuals, temperature instability; make the infant NPO.",
   "Percent weight loss = loss divided by birth weight, times 100."]),
 ("h4", HR, "Glucose, bilirubin, infection and eyes", HRS + "; Final Jeopardy", [
   "Screen glucose in term LGA (4000 g or more), term SGA (2500 g or less), all preterm and all infants of diabetic mothers.",
   "Term glucose goals: 45 or more in the first 24 hours, 50 or more at 24-48 hours, 60 or more after 48 hours.",
   "Jaundice before 24 hours is pathological.",
   "Hand hygiene is the key to NICU infection prevention.",
   "Ventilated, oxygen-exposed preemies need eye exams for ROP."]),
 ("c1", CO, "Family-centered care and growth and development", COS + "; Final Jeopardy", [
   "Family-centered care lowers anxiety and the need for pain medication and improves coping.",
   "Growth is cephalocaudal, proximodistal and simple to complex.",
   "Rolls front to back at 4 months, back to front at 6; sits alone at 7-8 months; pincer grasp at 8-10 months.",
   "Erikson: trust (0-1), autonomy (1-3), initiative (3-6), industry (6-12), identity (12-18).",
   "Object permanence appears at 8-9 months (Piaget's sensorimotor stage)."]),
 ("c2", CO, "Pain assessment and management", COS + "; Final Jeopardy", [
   "Self-report is preferred whenever the child can give it.",
   "FLACC: 2 months to 7 years; CRIES: neonatal post-op; FACES and Oucher: 3 and up; APPT: 8-17.",
   "PCA candidates are 6 or older (some 5-year-olds) who can self-report; the child presses the button.",
   "Sucrose, topical anesthetics and holding the infant reduce procedure pain.",
   "Unrelieved pain causes shallow breathing, irritability, hyperglycemia and fluid and electrolyte loss."]),
 ("c3", CO, "Medicating children, fever and dosage math", COS + "; Final Jeopardy", [
   "Children have no standard dose: double-check the source and the math and validate with a second nurse.",
   "1 tsp = 5 mL, 1 Tbsp = 15 mL, 1 oz = 30 mL, 1 cup = 240 mL, 1 kg = 2.2 lb, 1 g of diaper = 1 mL.",
   "No aspirin under 18 unless a provider orders it.",
   "Acetaminophen every 4 hours; ibuprofen every 6-8 hours if old enough.",
   "Infants take oral medicine from a syringe or nipple."]),
 ("p1", HP, "Health visits: role, assessment and growth", HPS + "; Final Jeopardy", [
   "Health promotion aims to prevent disease and injury and to detect and treat disease early.",
   "Do intrusive or invasive parts of the exam last.",
   "Weight doubles by 6 months and triples by 1 year; a drop in percentile is a red flag.",
   "Speak to adolescents alone and keep confidentiality.",
   "No bottle at bedtime; first dentist visit by 1 year."]),
 ("p2", HP, "Immunizations and immunity", HPS + "; Final Jeopardy", [
   "Hepatitis B is the only vaccine at birth; give HBIG too if the mother is positive.",
   "Rotavirus cannot start after 15 weeks or with a history of intussusception.",
   "MMR and varicella are live, from 12 months; separate live injectables by 4 weeks if not given together.",
   "Hold live vaccines with immunodeficiency; mild illness and antibiotics are not contraindications.",
   "Passive immunity is receiving antibodies: breast milk, placenta, immune globulin."]),
 ("p3", HP, "SIDS and injury prevention", HPS + "; Final Jeopardy", [
   "SIDS prevention: back to sleep, bare crib, no bed sharing, no tobacco smoke.",
   "Unintentional injuries are the leading cause of death in adolescents.",
   "Injury teaching is matched to age: cords and choking for infants, burns and poisoning for young children."]),
 ("y1", HO, "Reactions to hospitalization", HOS + "; Final Jeopardy", [
   "Toddlers are most at risk for a stressful hospital stay.",
   "Toddlers and preschoolers fear they are being punished.",
   "Regression and bed-wetting are common responses, even after short stays."]),
 ("y2", HO, "Making the hospital stay better", HOS + "; Final Jeopardy", [
   "Family-centered care is a partnership with parents and child.",
   "Therapeutic play uses toys, art and medical equipment to help children understand care.",
   "Do procedures in the treatment room, quickly, with comfort and praise after.",
   "If a parent must leave, be honest; never leave after the child falls asleep."]),
 ("y3", HO, "Stressors and safety", HOS, [
   "Stressors: separation, loss of control and privacy, painful procedures, fear of injury.",
   "Adolescents worry most about body image.",
   "Code pink: guard the exits and stay on the unit until all clear."]),
 ("x1", CD, "Rashes and airborne diseases", CDS + "; Final Jeopardy", [
   "Varicella: airborne and contact precautions; contagious until all lesions crust.",
   "Measles: Koplik spots, photophobia, airborne precautions.",
   "Fifth disease is not contagious once the rash appears; keep the child away from pregnant women.",
   "No aspirin with varicella: Reye syndrome."]),
 ("x2", CD, "Pertussis, mumps, RSV, strep and pink eye", CDS + "; Final Jeopardy", [
   "Pertussis: droplet precautions until 5 days of antibiotics; most deaths are under 1 year.",
   "Mumps: parotid swelling, orchitis, droplet precautions.",
   "RSV is the number one reason infants are hospitalized.",
   "Strep is no longer contagious 24 hours after starting antibiotics.",
   "Conjunctivitis can lead to periorbital cellulitis."]),
 ("r1", RE, "Respiratory distress, asthma and tonsillectomy", RES + "; Final Jeopardy", [
   "Children's airways are smaller and shorter, so swelling raises resistance more.",
   "Respiratory distress: position of comfort, oxygen, head of bed up, near the nurses' station.",
   "After tonsillectomy, frequent swallowing means bleeding.",
   "Albuterol is the rescue inhaler; inhaled steroids control inflammation."]),
 ("r2", RE, "Croup and epiglottitis", RES, [
   "Croup: barking cough and stridor, worse at night; humidity is the most important treatment.",
   "Epiglottitis is the most serious croup syndrome.",
   "Never inspect the throat: it can cause laryngospasm.",
   "Give the bronchodilator before the steroid."]),
 ("r3", RE, "Bronchiolitis/RSV and cystic fibrosis", RES + "; Final Jeopardy", [
   "Bronchiolitis: contact/droplet precautions, gentle suction before feeds, oxygen under 90%.",
   "A sweat chloride over 60 means CF.",
   "CF: pancreatic enzymes with every meal and snack, high calories, extra salt, chest PT."]),
 ("k1", CA, "Increased pulmonary blood flow and heart failure", CAS + "; Final Jeopardy", [
   "PDA: machine-like murmur, bounding pulses; close it with indomethacin or ibuprofen.",
   "VSD is the most common CHD; many small ones close by 6 months.",
   "CHF: tires with feeds, sweating, poor weight gain, facial edema.",
   "Low potassium raises the risk of digoxin toxicity."]),
 ("k2", CA, "Coarctation, tetralogy, transposition and Kawasaki", CAS + "; Final Jeopardy", [
   "COA: strong arm pulses and high BP, weak leg pulses and low BP.",
   "Tet spell: knees to chest, calm, oxygen.",
   "TGA needs a prostaglandin E1 drip and surgery.",
   "Kawasaki: aspirin and IVIG; watch for coronary aneurysms; no live vaccines."]),
 ("n1", RN, "Nephrotic syndrome, AGN and GU surgery", RNS + "; Final Jeopardy", [
   "Nephrotic syndrome: massive proteinuria, foamy urine, gradual massive edema.",
   "Infection is the most common nephrotic complication.",
   "AGN follows strep by 10-14 days: tea-colored urine, hypertension, mild edema.",
   "After orchiopexy: no tub baths for 2 days, no straddle toys for 2 weeks."]),
 ("g1", GI, "Cleft lip and pyloric stenosis", GIS + "; Final Jeopardy", [
   "Cleft lip is repaired at 2-3 months; protect the suture line.",
   "Feed cleft infants upright with a special feeder and burp often.",
   "Pyloric stenosis: projectile vomiting, olive mass, metabolic alkalosis."]),
 ("g2", GI, "Celiac disease and other GI problems", GIS + "; Final Jeopardy", [
   "Celiac: steatorrhea, bloating, thin limbs, failure to thrive.",
   "Celiac needs a lifelong gluten-free diet: no wheat, barley or rye.",
   "Intussusception: currant jelly stool and a sausage-shaped mass."]),
 ("g3", GI, "Urine output and hydration", RNS + "; " + GIS, [
   "Minimum urine output is 1 mL/kg/hr for infants and children, 0.5 for adolescents.",
   "Normal output: 1.5-2 mL/kg/hr (1-5 years), 1-2 (6-12 years), 0.5-1 (over 12).",
   "Infants and small children dehydrate fast with diarrhea."]),
 ("s1", DE, "Impetigo, tinea and scabies", DES + "; Final Jeopardy", [
   "Impetigo: honey-colored crusts, highly contagious; contagious 12-24 hours after starting antibiotics.",
   "Tinea is fungal: Wood's lamp, KOH; treat and cover lesions.",
   "Scabies: permethrin for the whole family, repeated in 1 week."]),
 ("s2", DE, "Eczema, diaper rash and acne", DES + "; Final Jeopardy", [
   "Eczema: hydration and lubrication are key; medication goes on before the emollient.",
   "Candida diaper rash involves the skin folds with satellite lesions: nystatin.",
   "Isotretinoin needs iPledge, pregnancy tests and depression monitoring."]),
 ("s3", DE, "Pressure injuries", DES, [
   "Stage 1 is nonblanchable redness of intact skin.",
   "Deep tissue injury is persistent maroon or purple discoloration.",
   "Prevent pressure injuries by turning, keeping skin dry and using barrier creams."]),
 ("u1", NE, "Neuro assessment, ICP and hydrocephalus", NES + "; " + HRS, [
   "A change in level of consciousness is the earliest neuro sign.",
   "Infant ICP: bulging fontanel, wide sutures, high-pitched cry, sunsetting eyes.",
   "Measure head circumference daily before shunt surgery; lay the infant flat after.",
   "Shunt infection is the most serious complication."]),
 ("u2", NE, "Spina bifida and myelomeningocele", NES, [
   "Cover the sac with warm, sterile, saline gauze; surgery within 24-48 hours.",
   "After repair: prone or side-lying, watch for CSF leakage, measure the head daily.",
   "Folic acid deficiency is the suspected cause."]),
 ("u3", NE, "Seizures and meningitis", NES, [
   "During a seizure: turn to the side, nothing in the mouth, don't restrain, note the time.",
   "Febrile seizures don't cause brain injury or epilepsy.",
   "Epilepsy is two or more seizures.",
   "Bacterial meningitis: droplet precautions until 24 hours of antibiotics, seizure precautions."]),
 ("u4", NE, "Neonatal abstinence syndrome", NES + "; Final Jeopardy", [
   "NAS shows CNS signs (high-pitched cry, tremors, increased tone) and GI signs (vigorous suck, vomiting, diarrhea).",
   "Score withdrawal with the Finnegan scale.",
   "Swaddle and lower stimulation; clonidine or morphine only if needed."]),
 ("u5", NE, "CP, muscular dystrophy and cognitive alterations", NES + "; Final Jeopardy", [
   "CP: ROM to prevent contractures, extra calories; most children are not intellectually disabled.",
   "Muscular dystrophy: Gower's sign; high-fiber, low-fat diet to avoid obesity.",
   "Dyslexia is reading, dyscalculia is math, dyspraxia is coordination.",
   "Developmental delays in all areas are the first clue of intellectual disability."]),
]
_MAP = {"Musculoskeletal": "Musculoskeletal", "Hematologic & oncologic": "Hem/Onc", "Endocrine, metabolic & genetic": "Endocrine/Genetic/Metabolic",
        "Child abuse & neglect": "Abuse/Neglect", "Care of the dying child": "Death"}
CONCEPTS = [{"id": cid, "unit": unit, "title": title, "source": src, "points": pts, "items": _CMAP[cid]} for cid, unit, title, src, pts in _C]
CONCEPTS += [{**c, "unit": _MAP[c["unit"]], "items": _CMAP[c["id"]]} for c in _P4]
