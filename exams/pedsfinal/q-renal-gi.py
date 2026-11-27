RN, GI = "Renal", "GI"
R = "Renal Disorders outline"
G = "GI Disorders outline"
J = "Final Part 2 Jeopardy"

# ---------------- RENAL ----------------
Q(RN, "Nephrotic syndrome", "A 4-year-old has gradual swelling over several weeks, foamy urine and massive proteinuria. Which condition does the nurse suspect?",
  ["*Nephrotic syndrome || Gradual edema, foamy/frothy urine and massive proteinuria are nephrotic syndrome (also the Jeopardy final).",
   "Acute glomerulonephritis || AGN has painless hematuria, tea-colored urine and only mild proteinuria.",
   "Cryptorchidism || A structural reproductive defect.",
   "Enuresis || A voiding control problem."],
  "Nephrotic: gradual massive edema, foamy urine, massive proteinuria, hypercoagulable; steroids, diuretics, IV albumin.", R + "; " + J)

Q(RN, "Nephrotic syndrome", "What is the most common complication of nephrotic syndrome?",
  ["*Infection || Infection is the most common complication, followed by thromboembolism.",
   "Thromboembolism || Second most common.",
   "Hypertensive crisis || Not listed as most common.",
   "Hematuria || Not a complication; only small amounts of hematuria occur."],
  "Nephrotic complications: infection (#1), thromboembolism, peritonitis, AKI, malnutrition → prevent infection, avoid crowds.", R)

Q(RN, "Nephrotic syndrome", "Which home teaching is correct for a child with nephrotic syndrome? Select all that apply.",
  ["*Check the urine for protein every day. || Listed: monitor urine protein daily.",
   "*Weigh the child daily. || Listed.",
   "*Avoid crowds and people who are sick. || Listed.",
   "*Follow the fluid and salt restriction. || Listed.",
   "Stop the corticosteroid as soon as swelling goes down. || Steroids are taken as ordered; monitor side effects.",
   "Encourage extra salt to keep fluid in the blood vessels. || Salt is restricted."],
  "Nephrotic home care: daily urine protein, daily weight, salt/fluid restriction, avoid crowds; goal no edema, no proteinuria.", R)

Q(RN, "Acute glomerulonephritis", "A 7-year-old had strep throat 2 weeks ago and now has tea-colored urine, periorbital edema and high blood pressure. Which condition is most likely?",
  ["*Acute (post-streptococcal) glomerulonephritis || AGN follows group A strep, signs 10-14 days later: painless hematuria (tea colored in 50%), HTN, mild periorbital edema.",
   "Nephrotic syndrome || Nephrotic has massive proteinuria and gradual massive edema without a recent strep link.",
   "Urinary tract infection || Not the presentation described.",
   "Kawasaki disease || A cardiac/vasculitis disease."],
  "AGN: 10-14 days after strep; painless hematuria/tea urine, HTN, mild edema, mild proteinuria; Na restriction, diuretics.", R)

M(RN, "Nephrotic syndrome", "For each finding, indicate whether it fits nephrotic syndrome or acute glomerulonephritis.",
  ["Nephrotic syndrome", "Acute glomerulonephritis"],
  [("Massive proteinuria with foamy urine", 0, "Nephrotic: massive proteinuria."),
   ("Tea-colored urine with red blood cell casts", 1, "AGN: hematuria and RBC casts."),
   ("Onset 10-14 days after a strep infection", 1, "AGN is post-infectious."),
   ("Gradual massive edema with weight gain over weeks", 0, "Nephrotic edema is gradual and massive.")],
  "Nephrotic = protein (massive), edema massive. AGN = blood (hematuria), HTN, post-strep.", R)

Q(RN, "Acute glomerulonephritis", "Which lab finding is expected in acute glomerulonephritis?",
  ["*Hyperkalemia with elevated urea and creatinine || Listed AGN labs: anemia, elevated urea and creatinine, hyperkalemia.",
   "Massive proteinuria || AGN has mild to moderate proteinuria.",
   "Hypokalemia with metabolic alkalosis || That is pyloric stenosis.",
   "Sweat chloride over 60 || That is CF."],
  "AGN labs: hematuria, RBC casts, mild proteinuria, high BUN/creatinine, hyperkalemia, elevated ASO/throat culture.", R)

# ---------------- GI ----------------
Q(GI, "Normal urine output", "A 3-year-old weighing 14 kg is hospitalized. What is the minimum acceptable urine output per hour?",
  ["*14 mL/hr || Minimum for children 1-12 years is 1 mL/kg/hr: 14 kg x 1 = 14 mL/hr.",
   "7 mL/hr || 0.5 mL/kg/hr is the adolescent minimum.",
   "28 mL/hr || That is 2 mL/kg/hr, the upper end of normal.",
   "42 mL/hr || That is 3 mL/kg/hr."],
  "Minimum UO: infants and children 1 mL/kg/hr; adolescents 0.5 mL/kg/hr.", R)

M(GI, "Normal urine output", "Select the normal urine output range for each age.",
  ["0.5-1 mL/kg/hr", "1-2 mL/kg/hr", "1.5-2 mL/kg/hr"],
  [("A 3-year-old", 2, "Infants and younger children (1-5 years): 1.5-2 mL/kg/hr."),
   ("A 9-year-old", 1, "Older children (6-12): 1-2 mL/kg/hr."),
   ("A 15-year-old", 0, "Adolescents (>12): 0.5-1 mL/kg/hr.")],
  "Normal UO: 1-5 yr 1.5-2; 6-12 yr 1-2; >12 yr 0.5-1 mL/kg/hr (hospitalized infants 1-3).", R)

F(GI, "Normal urine output", "A 10-kg infant had 85 mL of urine output over the last 8 hours. What is the hourly urine output in mL/kg/hr? Round to two decimals.",
  1.06, 0.01, "mL/kg/hr",
  "85 mL / 8 hr = 10.6 mL/hr; 10.6 / 10 kg = 1.06 mL/kg/hr. That meets the 1 mL/kg/hr minimum.",
  "mL/kg/hr = total mL / hours / kg.", R)

Q(GI, "Cleft lip repair", "When is cleft lip usually repaired in the United States?",
  ["*At 2-3 months of age || Lip repair = 2-3 months (US); palate repaired later, before 18 months.",
   "At birth || Not in the outline.",
   "At 12-18 months || That is the palate repair window.",
   "At 5 years || Too late; early surgery helps sucking and speech muscles."],
  "Cleft lip: repair 2-3 months; palate before 18 months; complications: feeding, speech, otitis media, hearing.", G + "; " + J,
  flag="The GI outline says cleft lip forms in the 4th-7th week of pregnancy; the Jeopardy review says 4th-6th week. Follow the lecture outline.")

Q(GI, "Cleft lip repair", "Which feeding techniques should the nurse teach for an infant with cleft lip and palate before surgery? Select all that apply.",
  ["*Use a special feeder and allow extra time. || Listed.",
   "*Burp the infant frequently. || Listed.",
   "*Hold the infant upright for 30 minutes after feeding. || Listed.",
   "*Encourage breast milk feeding. || Listed.",
   "Lay the infant flat to feed so milk flows slowly. || Upright position.",
   "Keep feedings short so the infant doesn't tire. || Allow extra time."],
  "Cleft feeding: special feeder, breast milk, extra time, burp often, upright 30 min.", G)

Q(GI, "Cleft lip repair", "After cleft lip repair, what is the nurse's priority?",
  ["*Protect the suture line. || Post-op: maintain suture line (Logan bow), pain, nutrition, home teaching.",
   "Place the infant prone to sleep. || Prone would put pressure on the lip repair.",
   "Offer a pacifier for comfort. || Sucking stresses the suture line.",
   "Start solid foods. || Not indicated."],
  "Post cleft lip repair: protect the suture line (Logan bow), pain control, nutrition.", G)

Q(GI, "Pyloric stenosis", "A 4-week-old has projectile vomiting after feeds and an olive-shaped mass in the right upper quadrant. Which acid-base imbalance does the nurse expect?",
  ["*Metabolic alkalosis with hypokalemia and hypochloremia || Pyloric stenosis complications: hypokalemia, hypochloremia, metabolic ALKALOSIS.",
   "Metabolic acidosis || Losing stomach acid causes alkalosis.",
   "Respiratory acidosis || Not the expected imbalance.",
   "Hyperkalemia || Potassium is lost."],
  "Pyloric stenosis: projectile vomiting, olive mass RUQ, visible peristalsis → metabolic alkalosis, low K and Cl; pyloromyotomy.", G)

Q(GI, "Pyloric stenosis", "Which post-operative care is correct after pyloromyotomy? Select all that apply.",
  ["*Start small, frequent feedings. || Listed.",
   "*Do not rock or play with the infant for 30 minutes after feeds. || Listed.",
   "*Do not lift the infant's legs to change the diaper. || Listed.",
   "*Monitor temperature, respirations and the incision. || Listed infection prevention.",
   "Give large feedings to make up for lost weight. || Small frequent feeds.",
   "Bounce the infant after feeds to help burping. || Avoid rocking or play after feeds."],
  "Post-pyloromyotomy: small frequent feeds, no rocking/play 30 min, don't lift legs for diapers, incision care.", G)

Q(GI, "Celiac disease", "A toddler has a bloated abdomen, thin arms and legs, greasy foul-smelling stools and irritability. Which condition is most likely?",
  ["*Celiac disease || Jeopardy: bloated abdomen, thin limbs, steatorrhea, irritability; risk of FTT.",
   "Pyloric stenosis || Presents with projectile vomiting in young infants.",
   "Intussusception || Presents with currant jelly stools and sudden pain.",
   "Hirschsprung's disease || Presents with no meconium and ribbon-like stools."],
  "Celiac: gluten intolerance; steatorrhea (greasy, foul, frothy), bloating, wasting, FTT; diagnosed by duodenal biopsy.", G + "; " + J)

Q(GI, "Celiac disease", "Which foods must a child with celiac disease avoid? Select all that apply.",
  ["*Wheat bread || Wheat contains gluten.",
   "*Barley soup || Barley contains gluten.",
   "*Rye crackers || Rye contains gluten.",
   "*Couscous || Listed gluten grain.",
   "Plain rice || Not on the gluten list.",
   "Fresh fruit || Not on the gluten list."],
  "Gluten: wheat, barley, rye, bran, couscous, farina, orzo, semolina; also hidden in sauces, broths, meds, Play-Doh, lip balm.", G)

Q(GI, "Celiac disease", "A parent of a child with celiac disease asks what else may contain gluten. Which response is accurate?",
  ["*\"Gluten can be in medications, vitamins, lip balm and even Play-Doh, so check labels.\" || All are on the outline's list of products containing gluten.",
   "\"Only bread and pasta contain gluten.\" || Gluten is hidden in many products.",
   "\"Gluten is safe in small amounts.\" || A lifelong gluten-free diet is the treatment.",
   "\"Your child will outgrow celiac disease.\" || It is lifelong."],
  "Celiac teaching: lifelong gluten-free diet; read labels on meds, supplements, sauces, Play-Doh, lip products.", G)

Q(GI, "Celiac disease", "What is the risk if a child with celiac disease does not follow a gluten-free diet?",
  ["*Growth retardation and GI cancers later in life || Listed complications.",
   "Cystic fibrosis || A genetic disease, not a complication.",
   "Pyloric stenosis || Not related.",
   "Hypertension only || Not the listed complication."],
  "Untreated celiac: growth retardation and GI cancers later.", G)

Q(GI, "Celiac disease", "A child has sudden severe abdominal pain, bilious vomiting and a currant jelly stool with a sausage-shaped mass. What does the nurse suspect?",
  ["*Intussusception || Intussusception: abrupt pain, bilious vomiting, currant jelly stool, sausage-like mass; air enema.",
   "Celiac disease || Gradual steatorrhea, not acute.",
   "Pyloric stenosis || Projectile nonbilious vomiting with olive mass.",
   "Acute diarrhea || Not currant jelly stool with a mass."],
  "Intussusception: telescoping bowel; currant jelly stool, sausage mass → air enema; risk necrosis/perforation.", G)

Q(GI, "Celiac disease", "A newborn has not passed meconium in 36 hours and has abdominal distention. Which condition should the nurse suspect?",
  ["*Hirschsprung's disease || No meconium in 24 hours with distention suggests Hirschsprung's (also consider CF meconium ileus).",
   "Celiac disease || Appears after gluten is introduced.",
   "Pyloric stenosis || Appears weeks after birth with vomiting.",
   "Cleft palate || A structural mouth defect."],
  "Hirschsprung's: no meconium in 24 h, distention, ribbon-like stools; aganglionic colon segment; surgery.", G)

Q(GI, "Normal urine output", "Which statement about a toddler with acute diarrhea is most important to teach parents?",
  ["*Young children can dehydrate rapidly, so replace fluids with electrolytes after each stool or vomit. || Rapid dehydration in infants and small children can lead to hypovolemic shock and death.",
   "Hold all fluids until diarrhea stops. || Fluids are replaced.",
   "Diarrhea always needs antibiotics. || Treatment depends on cause.",
   "Plain water is the best replacement. || Rehydrate with adequate electrolytes."],
  "Acute diarrhea: replace losses with electrolyte fluids each episode; watch wet diapers; infants dehydrate fast.", G)

Q(GI, "Normal urine output", "A 5-year-old's BMI is at the 96th percentile for age and sex. How should the nurse classify this?",
  ["*Obesity || BMI >= 95th percentile = obesity.",
   "Overweight || Overweight is the 85th-94th percentile.",
   "Healthy weight || Not at the 96th percentile.",
   "Failure to thrive || FTT is weight under the 5th percentile."],
  "BMI 85-94th = overweight; >=95th = obesity. FTT = weight <5th percentile or crossing 2 major percentiles.", G)

P(RN, ["Nephrotic: gradual massive edema, foamy urine, massive proteinuria, hypercoagulable. Infection #1 complication, then clots.",
       "Nephrotic Tx: steroids, diuretics, antihypertensives, IV albumin; daily weights and urine protein; salt restriction; avoid crowds.",
       "AGN: 10-14 days after strep; painless hematuria (tea urine), HTN, mild periorbital edema, hyperkalemia; Na restriction.",
       "Post-orchiopexy (Jeopardy): monitor voiding, no tub baths 48 h, no straddle toys 14 days."])
P(GI, ["Normal UO: 1-5 yr 1.5-2; 6-12 yr 1-2; >12 yr 0.5-1 mL/kg/hr. Minimum: 1 mL/kg/hr (0.5 adolescents).",
       "Cleft lip repair 2-3 months (palate before 18 mo). Feed upright, special feeder, burp often. Protect suture line.",
       "Outline vs Jeopardy: cleft lip forms weeks 4-7 (outline) vs 4-6 (Jeopardy).",
       "Pyloric stenosis: projectile vomiting, olive mass, metabolic ALKALOSIS, low K/Cl; post-op small feeds, no rocking.",
       "Celiac: steatorrhea, bloating, thin limbs, FTT; lifelong gluten-free (wheat, barley, rye; hidden in meds, Play-Doh).",
       "Intussusception: currant jelly stool + sausage mass. Hirschsprung's: no meconium in 24 h.",
       "BMI 85-94th overweight, >=95th obese. FTT <5th percentile or crossing 2 major lines."])
