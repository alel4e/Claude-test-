HR, NE = "High Risk Newborn", "Neuro"
S = "High-Risk Newborn outline"
J = "Final Part 2 Jeopardy"

# ---------------- HIGH RISK NEWBORN ----------------
Q(HR, "Priorities for care", "A nurse receives report on a 30-week preterm infant in the NICU. Which assessment is the nurse's first priority?",
  ["*Respiratory rate, effort and oxygen saturation || Respirations are first on the outline's list of priority assessment needs: Respirations, Circulation, Thermoregulation, Nutrition/Fluids, Infection prevention, Family, Developmental care.",
   "Axillary temperature and isolette setting || Thermoregulation is third on the priority list, after respirations and circulation.",
   "Tolerance of the last gavage feeding || Nutrition and fluids come after airway, circulation and temperature.",
   "Parents' bonding and stress level || Family support matters, but physiologic needs come first."],
  "HRNB priorities in order: Respirations, Circulation, Thermoregulation, Nutrition/Fluids, Infection prevention, Family support, Developmental care.", S)

Q(HR, "Priorities for care", "A nurse is planning care for a 32-week infant. Which interventions conserve the infant's energy and support growth? Select all that apply.",
  ["*Cluster care so the infant has longer undisturbed rest periods between assessments. || Cluster care conserves energy, a core HRNB principle.",
   "*Reduce noise and light levels around the isolette and handle the infant gently. || Reducing noise and light and gentle handling are listed developmental care strategies.",
   "*Offer a pacifier for non-nutritive sucking and objects to grasp for self-consoling. || The outline lists pacifier, non-nutritive sucking and objects to grasp.",
   "Schedule each assessment, lab draw and diaper change at a separate time so stimulation is spread out. || This is the opposite of cluster care; spreading care out interrupts rest more often.",
   "*Encourage kangaroo (skin-to-skin) care with the parents when the infant is stable. || Kangaroo care supports thermoregulation, bonding and development.",
   "Keep the infant supine and unswaddled so the nurse can observe the chest at all times. || Supportive care includes prone positioning (while monitored) and swaddling."],
  "Developmental care: cluster care, low noise and light, gentle handling, non-nutritive sucking, swaddling, kangaroo care.", S)

Q(HR, "Respiratory conditions", "A nurse counts a newborn's respirations. Which technique gives an accurate rate?",
  ["*Count for one full minute while the infant is quiet or asleep. || The outline states: check respiratory rate for 1 full minute with infant quiet or asleep, because periodic breathing is normal.",
   "Count for 15 seconds and multiply by 4 while the infant is crying. || Periodic breathing makes short counts inaccurate, and crying raises the rate.",
   "Count for 30 seconds immediately after a feeding. || Feeding changes the rate; a full minute at rest is required.",
   "Read the rate from the pulse oximeter display only. || A direct full-minute count is required."],
  "Newborn RR: 30-60, count a full minute with the infant quiet or asleep.", S)

Q(HR, "Respiratory conditions", "A preterm infant stops breathing for 22 seconds and becomes bradycardic. What is the nurse's first action?",
  ["*Provide tactile stimulation. || The outline's sequence to interrupt an episode is observation, tactile stimulation, then PPV if bradycardic with desaturations and not recovering, then a code.",
   "Begin positive pressure ventilation immediately. || PPV is used only if the infant does not recover with stimulation.",
   "Call a code. || A code follows failed stimulation and PPV.",
   "Give a dose of caffeine. || Caffeine reduces the incidence of apnea; it does not interrupt an episode."],
  "Apnea (>20 sec or with cyanosis/bradycardia): stimulate first, then PPV, then code.", S)

Q(HR, "Respiratory conditions", "Which findings in a 28-week infant suggest respiratory distress syndrome (RDS)? Select all that apply.",
  ["*Nasal flaring, grunting and retractions within the first hours of life. || These are listed clinical manifestations of RDS.",
   "*A chest x-ray with a ground-glass (reticulogranular) appearance. || This is the classic RDS x-ray finding.",
   "*Blood gases showing both respiratory and metabolic acidosis. || RDS leads to hypoxia, respiratory acidosis and metabolic acidosis.",
   "A chest x-ray showing hyperinflation with blood gases showing respiratory alkalosis. || Hyperinflation with respiratory alkalosis describes TTN, not RDS.",
   "*A respiratory rate above 60 with cyanosis. || Tachypnea and cyanosis are listed RDS signs.",
   "Symptoms that resolve on their own within 24-72 hours. || Time-limited resolution describes TTN."],
  "RDS = no surfactant: grunting, flaring, retractions, ground-glass x-ray, respiratory + metabolic acidosis.", S)

Q(HR, "Respiratory conditions", "A nurse prepares to give poractant alfa (Curosurf) to a preterm infant with RDS. Which statement about this drug is correct?",
  ["*It is given intratracheally through the endotracheal tube. || Curosurf is for intratracheal use only, given through the ETT.",
   "It is given IV to mature the infant's lungs. || It is not IV; antenatal steroids (Decadron) are given to the mother for lung maturity.",
   "It increases surface tension so the alveoli stay open. || It DECREASES surface tension so alveoli do not collapse.",
   "It is given orally before each feeding. || It is intratracheal only."],
  "Surfactant (Curosurf): via ETT only, lowers surface tension so alveoli don't collapse.", S)

Q(HR, "Respiratory conditions", "Which substances can inhibit surfactant? Select all that apply.",
  ["*Insulin || Listed as a surfactant inhibitor, which is why infants of diabetic mothers are at risk.",
   "*Meconium || Listed as a surfactant inhibitor.",
   "*Blood || Listed as a surfactant inhibitor.",
   "*Albumin || Listed as a surfactant inhibitor.",
   "Caffeine || Caffeine treats apnea of prematurity; it does not inhibit surfactant.",
   "Oxygen || Oxygen is not on the list of surfactant inhibitors."],
  "Surfactant inhibitors: insulin, meconium, blood, albumin. Surfactant appears at 24-28 weeks.", S)

Q(HR, "Respiratory conditions", "A nurse is caring for a former 26-week infant with bronchopulmonary dysplasia (BPD). Which nursing diagnosis is most appropriate?",
  ["*Impaired gas exchange || The Jeopardy review names impaired gas exchange for stiffened lungs, risk of pulmonary edema, birth weight under 1000 g and Beyfortus.",
   "Risk for injury related to seizures || Seizures are not the main BPD problem.",
   "Imbalanced nutrition: more than body requirements || BPD infants need EXTRA calories and have failure to thrive.",
   "Excess activity tolerance || This is not a nursing diagnosis that fits BPD."],
  "BPD: stiff lungs, fluid restriction, extra calories, Synagis/Beyfortus; impaired gas exchange.", S + "; " + J)

Q(HR, "Respiratory conditions", "Which interventions belong in the nursing plan for an infant with BPD? Select all that apply.",
  ["*Monitor intake and output and avoid excess fluid to prevent pulmonary edema. || Nutrition section: prevent excess fluid, prevent pulmonary edema, I&O.",
   "*Provide extra calories or alternate feeding methods to support growth. || BPD infants need extra calories or alternate feeding modalities.",
   "*Give bronchodilators, corticosteroids, diuretics and potassium chloride as ordered. || These are the listed BPD medications.",
   "Encourage liberal oral fluids to thin secretions. || Fluids are restricted to prevent pulmonary edema.",
   "*Cluster care and keep cardiopulmonary and saturation monitoring in place. || Both are listed nursing management.",
   "Delay palivizumab (Synagis) until the infant is 2 years old. || Synagis is given as RSV prophylaxis; the pneumococcal vaccine is the one listed at age 2."],
  "BPD care: limit fluids, extra calories, bronchodilators/steroids/diuretics/KCl, RSV prophylaxis.", S)

Q(HR, "Thermoregulation", "A preterm infant's axillary temperature is 35.8 C (96.4 F). Which complication should the nurse anticipate?",
  ["*Hypoglycemia || Cold stress increases O2 demand, decreases surfactant and leads to hypoglycemia and metabolic acidosis.",
   "Respiratory alkalosis || Cold stress causes metabolic ACIDOSIS.",
   "Increased surfactant production || Cold stress DECREASES surfactant production.",
   "Pulmonary vasodilation || Cold stress causes pulmonary VASOCONSTRICTION."],
  "Hypothermia <36 C: pulmonary vasoconstriction, less surfactant, more O2 demand, hypoglycemia, metabolic acidosis.", S)

M(HR, "Thermoregulation", "For each nursing action, identify the mechanism of heat loss it prevents.",
  ["Evaporation", "Radiation", "Convection", "Conduction"],
  [("Dry the infant and keep the skin dry", 0, "Wet skin loses heat by evaporation."),
   ("Place the isolette away from windows and outside walls", 1, "Heat radiates to cooler nearby surfaces."),
   ("Keep the infant away from drafts and air vents", 2, "Moving air removes heat by convection."),
   ("Warm the scale and avoid cold surfaces", 3, "Direct contact with a cold surface is conduction.")],
  "Heat loss: Evaporation (wet), Radiation (cold walls/windows), Convection (drafts), Conduction (cold surfaces).", S)

Q(HR, "Thermoregulation", "Why does a premature infant lose heat faster than a term infant? Select all that apply.",
  ["*A greater body surface area compared with body weight. || Listed cause of increased heat loss.",
   "*Thinner skin and reduced subcutaneous fat. || Both are listed causes.",
   "*An extended posture instead of a flexed posture. || Extended posture exposes more surface area.",
   "*Decreased ability to vasoconstrict. || Listed cause.",
   "A higher amount of brown fat than term infants. || Preterm infants have reduced fat stores, which increases heat loss.",
   "Mature shivering that wastes energy. || Shivering is not listed; the causes are anatomical and vascular."],
  "Preemies lose heat: large surface area, thin skin, little fat, extended posture, poor vasoconstriction.", S)

Q(HR, "Thermoregulation", "A parent asks why the nurse keeps the preterm infant in a neutral thermal environment. What is the best response?",
  ["*It keeps the baby's energy use and oxygen consumption as low as possible so the baby can grow. || NTE minimizes energy expenditure and O2 consumption and facilitates growth.",
   "It keeps the baby slightly warm to prevent infection. || NTE is about energy and oxygen use, not infection.",
   "It is set the same for every baby on the unit. || NTE is based on chronological age and weight.",
   "It helps the baby learn to shiver. || This is not the purpose."],
  "NTE: minimizes energy and O2 use, promotes growth; set by chronological age and weight.", S)

Q(HR, "Feeding considerations", "A nurse is deciding whether a preterm infant can begin oral feeds. At what gestational age does suck-swallow coordination usually develop?",
  ["*34 weeks || The outline states suck-swallow synchrony occurs at 34 weeks.",
   "28 weeks || 28 weeks is extreme prematurity; feeding is by gavage or parenteral.",
   "30 weeks || Too early; coordination comes at 34 weeks.",
   "37 weeks || Coordination occurs before term, at 34 weeks."],
  "Suck-swallow synchrony at 34 weeks; before that, gavage (NG/OG) or parenteral.", S)

Q(HR, "Feeding considerations", "A preterm infant on gavage feeds has increasing abdominal girth, blood in the stool, temperature instability and residuals. What is the nurse's priority action?",
  ["*Hold the feeding and notify the provider of suspected necrotizing enterocolitis. || These are NEC signs; treatment includes NPO, NG decompression, IVFs/TPN and antibiotics, and NEC can deteriorate rapidly.",
   "Increase the feeding volume to treat poor growth. || Enteral feedings are a NEC risk factor; feeds are stopped.",
   "Change to a higher-calorie formula. || The infant must be made NPO.",
   "Recheck the girth at the next scheduled assessment. || NEC can deteriorate rapidly; act now."],
  "NEC: distension, bloody stools, residuals, temp instability -> NPO, NG decompression, antibiotics.", S)

Q(HR, "Feeding considerations", "The nurse is reviewing the daily weights of a growing preterm infant. Which weight gain is expected?",
  ["*20-30 grams per day || The outline lists daily weights should increase an average of 20-30 grams/day.",
   "5-10 grams per day || Too little.",
   "50-60 grams per day || More than the expected average.",
   "100 grams per day || Far above the expected average."],
  "Preterm daily weight gain: 20-30 g/day.", S)

Q(HR, "Feeding considerations", "Which feeding concerns are expected in a premature infant? Select all that apply.",
  ["*An immature esophageal sphincter that leads to spitting up and GERD. || Listed GI concern.",
   "*Risk of aspiration from poor suck, swallow and gag reflexes. || Listed GI concern.",
   "*A small stomach capacity with higher calorie and protein needs. || Both are listed.",
   "Lower calcium and phosphorus needs than term infants. || Preterm infants have calcium and phosphorus DEFICIENCY.",
   "*Feeding burns calories, so feeds must be paced and efficient. || The outline notes feeding burns calories."],
  "Preemie feeding: GERD, aspiration risk, small stomach, high calorie/protein needs, Ca/P deficiency.", S)

Q(HR, "Hypoglycemia", "Which newborns require a hypoglycemia screen under the Riverside protocol? Select all that apply.",
  ["*A 39-week infant weighing 4,100 grams. || Term LGA with birth weight 4000 g or more is screened.",
   "*A 38-week infant weighing 2,400 grams. || Term SGA with birth weight 2500 g or less is screened.",
   "*A 36-week infant weighing 3,000 grams. || All preterm (<37 weeks) infants are screened regardless of weight.",
   "*A 40-week infant of a mother with gestational diabetes weighing 3,400 grams. || All infants of diabetic mothers are screened regardless of weight.",
   "A 39-week infant weighing 3,300 grams with no symptoms and no risk factors. || This infant meets no screening criterion."],
  "Screen glucose: term >=4000 g, term <=2500 g, all preterm, all IDMs, anyone symptomatic.", S)

Q(HR, "Hypoglycemia", "A term newborn is 30 hours old. Which blood glucose value is the lowest acceptable level?",
  ["*50 mg/dL || Between 24 and 48 hours of life the normal range is 50 mg/dL or more.",
   "40 mg/dL || Under 40 is the general hypoglycemia cutoff in the outline; the protocol goal at this age is 50 or more.",
   "45 mg/dL || 45 or more is the goal for the first 24 hours.",
   "60 mg/dL || 60 or more is the goal after 48 hours."],
  "Term glucose goals: >=45 first 24 h, >=50 at 24-48 h, >=60 after 48 h.", S)

Q(HR, "Hyperbilirubinemia", "A term infant has jaundice at 12 hours of age. How should the nurse interpret this finding?",
  ["*It is pathological, because physiological jaundice appears after 24 hours of life. || Physiological jaundice occurs after 24 hours; earlier jaundice points to another disorder.",
   "It is physiological and will peak on day 3. || Physiological jaundice does not appear before 24 hours.",
   "It is expected in all breastfed infants. || Jaundice before 24 hours is not expected.",
   "It requires no follow-up until day 5. || Early jaundice needs evaluation now."],
  "Jaundice before 24 h = pathological. Physiological peaks day 3 (term) or day 5-6 (preterm).", S)

Q(HR, "Hyperbilirubinemia", "Which complications can result from very elevated bilirubin levels? Select all that apply.",
  ["*Kernicterus and bilirubin encephalopathy || Listed complications.",
   "*Hearing loss || Listed complication.",
   "*Cerebral palsy and learning disabilities || Listed complications.",
   "*Abnormal eye movements || Listed complication.",
   "Retinopathy of prematurity || ROP is caused by long-term oxygen and ventilation, not bilirubin."],
  "High bilirubin -> kernicterus, encephalopathy, CP, learning disabilities, hearing loss, abnormal eye movements.", S)

Q(HR, "Infection prevention", "Which actions reduce infection risk in the NICU? Select all that apply.",
  ["*Hand washing before and after every infant contact. || The outline stresses handwashing is so important.",
   "*Strict asepsis with IV lines and the endotracheal tube. || Listed prevention measure.",
   "*Scheduled changes of oxygen tubing, NG tubes, suction devices, isolettes and warmers. || Listed; humid isolettes are a breeding ground for organisms.",
   "Allowing unlimited visitors so the infant gets more contact. || Visitation is limited to 2 band holders.",
   "*Giving prophylactic antibiotics until culture results return, as ordered. || Listed prevention measure."],
  "NICU infection prevention: hand hygiene, asepsis, scheduled equipment changes, 2 band holders, prophylactic antibiotics.", S)

Q(HR, "Neuro/sensory", "A former 25-week infant needed long-term oxygen and ventilation. Which screening does the nurse expect before discharge?",
  ["*Eye exams for retinopathy of prematurity || ROP is linked to long-term oxygen and ventilation; at-risk infants get eye exams.",
   "Sweat chloride test || This screens for cystic fibrosis, not oxygen exposure.",
   "Hip ultrasound || This screens for hip dysplasia.",
   "Hearing screen only || Hearing is screened, but oxygen exposure specifically requires eye exams."],
  "ROP: long-term O2/ventilation -> weak retinal vessels; eye exams; can cause detachment and blindness.", S)

Q(HR, "NICU medications", "Match the drug to its NICU use. Which pairing is correct?",
  ["*Caffeine - apnea of prematurity || Caffeine (a methylxanthine) reduces apnea episodes.",
   "Ampicillin - neonatal abstinence || Ampicillin and gentamicin are antibiotics; clonidine and morphine treat NAS.",
   "Dopamine - sedation || Dopamine and dobutamine are inotropes; morphine, fentanyl and Versed sedate.",
   "Albumin - antibiotic || Albumin, NS and PRBCs are volume expanders."],
  "NICU meds: ampicillin/gentamicin, caffeine/surfactant, morphine/fentanyl/Versed, dopamine/dobutamine, clonidine/morphine for NAS.", S)

F(HR, "Dosage & I&O math", "A 39 1/7-week infant born on 4/14 weighed 6 lb 8.5 oz. On 4/15 the infant weighed 5 lb 10.3 oz. What percentage of birth weight was lost? Round to one decimal place.",
  13.6, 0.15, "%",
  "Convert to ounces: 6 lb 8.5 oz = 104.5 oz; 5 lb 10.3 oz = 90.3 oz. Loss = 14.2 oz. 14.2 / 104.5 x 100 = 13.6%.",
  "Percent weight loss = (birth weight - current weight) / birth weight x 100; convert lb to oz first (1 lb = 16 oz).",
  J, flag="The Jeopardy key says 13.85%, but the weights as written work out to 13.6% (14.2 oz lost from 104.5 oz). The drill accepts 13.6. Ask Mrs. Martin which numbers she meant.")

# ---------------- NEURO ----------------
Q(NE, "Hydrocephalus & ICP", "A 4-month-old with hydrocephalus is assessed. Which findings indicate increased intracranial pressure? Select all that apply.",
  ["*Bulging fontanelles and wide suture lines with an increasing head circumference. || Listed infant-specific ICP signs.",
   "*A high-pitched, cat-like cry with irritability. || Listed infant ICP signs (also on the Jeopardy review).",
   "*Sunsetting eyes that are cast downward. || Listed ICP sign.",
   "*Dilated scalp veins. || Listed ICP sign.",
   "A sunken anterior fontanelle with a weak cry. || A sunken fontanelle suggests dehydration, not ICP.",
   "Brisk, equal pupils that react quickly to light. || In ICP pupils are not as reactive or equal."],
  "Infant ICP: bulging fontanelle, wide sutures, rising HC, high-pitched cry, sunsetting eyes, dilated scalp veins.", S + "; " + J)

Q(NE, "Hydrocephalus & ICP", "A child with a ventriculoperitoneal (VP) shunt is admitted. Which complication is the most serious?",
  ["*Shunt infection || The outline lists shunt malfunction or failure and infection, with infection most serious.",
   "Mild incisional discomfort || Expected and treatable.",
   "Need for future shunt revision as the child grows || A known issue, but not the most serious complication listed.",
   "Increased appetite || Not a listed complication."],
  "VP shunt complications: malfunction/failure and infection (most serious).", S)

Q(NE, "Hydrocephalus & ICP", "Which measurement is most important for monitoring hydrocephalus in an infant whose fontanels are still open?",
  ["*Head circumference || The outline stresses measurement of HC is very important in infants.",
   "Chest circumference || Not used to track hydrocephalus.",
   "Length || Not the key measure for hydrocephalus.",
   "Abdominal girth || This tracks NEC or ascites, not CSF buildup."],
  "Hydrocephalus in infants: track head circumference; head US while fontanels open, CT/MRI in older children.", S)

Q(NE, "Hydrocephalus & ICP", "Hydrocephalus is most commonly associated with which condition?",
  ["*Myelomeningocele || The outline: hydrocephalus is very commonly associated with myelomeningocele.",
   "Clubfoot || Not linked to hydrocephalus.",
   "Celiac disease || Not linked.",
   "Impetigo || Not linked."],
  "Hydrocephalus: CSF production/absorption imbalance, often with myelomeningocele; treated with a VP shunt.", S)

Q(NE, "Neonatal abstinence syndrome", "A newborn whose mother used opioids is assessed with the Finnegan scale. Which findings are consistent with NAS? Select all that apply.",
  ["*A high-pitched cry with tremors and rigid muscle tone. || Jeopardy lists high-pitched cry, tremors and rigid tone.",
   "*Mottled skin with hyperthermia. || Listed NAS signs.",
   "*A vigorous, frantic suck with facial scratches. || Listed NAS signs.",
   "Lethargy with a weak suck and low tone. || These describe IVH or hypoglycemia, not withdrawal.",
   "Sleeping quietly for 4 hours between feeds. || Withdrawing infants are irritable, not settled."],
  "NAS (Finnegan): high-pitched cry, tremors, rigid tone, mottling, hyperthermia, vigorous suck, scratches.", J + "; " + S)

Q(NE, "Neonatal abstinence syndrome", "A nurse is caring for an infant with NAS. Which intervention is first-line supportive care?",
  ["*Swaddle the infant and keep the environment low in stimulation. || Treatment is supportive with swaddling; medication only if needed.",
   "Place the infant in a bright, active area to monitor closely. || Stimulation worsens withdrawal.",
   "Start morphine on every infant whose mother used drugs. || Morphine or clonidine are given only if required, then tapered.",
   "Stop all feeding until withdrawal ends. || Feeding continues; GI signs are managed."],
  "NAS care: swaddle, low stimulation; clonidine or morphine only if needed, then taper; long-term follow-up.", S)

Q(NE, "Intraventricular hemorrhage", "Which infant is at greatest risk for intraventricular hemorrhage?",
  ["*A 30-week infant weighing 1,200 grams || IVH risk is highest at <34 weeks and <1500 grams.",
   "A 38-week infant weighing 3,000 grams || Term, normal weight.",
   "A 36-week infant weighing 2,600 grams || Above both cutoffs.",
   "A 41-week infant weighing 4,200 grams || Post-dates LGA risk is hypoglycemia, not IVH."],
  "IVH: highest risk <34 weeks and <1500 g; diagnosed by head ultrasound; may cause hydrocephalus.", S)

Q(NE, "Learning & intellectual disabilities", "Which neonatal conditions are listed as causes of later learning disabilities? Select all that apply.",
  ["*Intraventricular hemorrhage || IVH complications include learning disabilities.",
   "*Severe hyperbilirubinemia (kernicterus) || Bilirubin complications include learning disabilities.",
   "*Untreated PKU || The endocrine slides say untreated PKU causes intellectual disability.",
   "*Untreated galactosemia || Late signs of galactosemia include intellectual disability.",
   "Diaper dermatitis || A skin condition with no neurologic effect."],
  "Learning/intellectual disability can follow IVH, kernicterus, untreated PKU or galactosemia: why screening and follow-up matter.",
  S + "; Endocrine, Genetic & Metabolic slides",
  flag="Your materials cover learning disabilities only as complications; the Neuro lecture itself (also meningitis and myelomeningocele care) was not uploaded.")

Q(NE, "Meningitis", "A 15-year-old with mumps develops a stiff neck, photophobia and headache. What should the nurse suspect?",
  ["*Viral meningitis || The Communicable Diseases outline lists viral meningitis (<10%) with stiff neck, photophobia and headache as a mumps complication.",
   "Orchitis || Orchitis is a mumps complication but causes testicular pain, not neck stiffness.",
   "Migraine || These signs with mumps point to meningitis.",
   "Dehydration || Does not cause neck stiffness and photophobia."],
  "Meningitis signs: stiff neck, photophobia, headache. Pneumococcal and meningococcal vaccines protect against it.",
  "Communicable Diseases outline; Health Promotion outline",
  flag="Meningitis is on the blueprint but your materials only mention it in passing; the Neuro lecture was not uploaded.")

P(HR, ["Priority order: Respirations → Circulation → Thermoregulation → Nutrition/Fluids → Infection prevention → Family → Developmental care.",
       "RR 30-60 (count 1 full minute, quiet/asleep); HR 120-180, sleeping 100-120.",
       "Apnea = >20 sec or any pause with cyanosis/bradycardia: observe → tactile stimulation → PPV → code. Caffeine reduces episodes.",
       "Surfactant made at 24-28 weeks; inhibited by insulin, meconium, blood, albumin. Curosurf via ETT only.",
       "RDS: ground-glass x-ray, respiratory + metabolic acidosis. TTN (not tested): hyperinflation, respiratory alkalosis.",
       "BPD: <28 wk, <1000 g, ventilator/O2. Limit fluids, extra calories, diuretics, Synagis/Beyfortus.",
       "Normal temp 36.5-37.5 C. Cold stress → hypoglycemia, less surfactant, metabolic acidosis.",
       "Suck-swallow at 34 weeks. Daily weight gain 20-30 g. NEC: distension, bloody stool, residuals → NPO.",
       "Glucose: >=45 (0-24 h), >=50 (24-48 h), >=60 (>48 h). Screen term >=4000 g, term <=2500 g, all preterm, all IDM.",
       "Jaundice before 24 h = pathological. Physiological peaks day 3 (term), day 5-6 (preterm).",
       "Jeopardy math: weight loss % = loss / birth weight × 100 (key says 13.85%; numbers give 13.6%)."])
P(NE, ["Infant ICP: bulging fontanelle, wide sutures, rising HC, high-pitched cat cry, sunsetting eyes, dilated scalp veins.",
       "Hydrocephalus often with myelomeningocele; VP shunt; infection is the most serious complication.",
       "NAS (Finnegan): high-pitched cry, tremors, rigid tone, mottling, hyperthermia, vigorous suck, scratches. Swaddle; clonidine/morphine if needed.",
       "IVH: <34 weeks and <1500 g; head ultrasound; leads to hydrocephalus and learning disabilities.",
       "Not in your uploads: the Neuro lecture (meningitis, myelomeningocele care, learning disabilities). Add it in Add Materials if you have it."])
