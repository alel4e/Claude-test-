# Concept cards for Fix my misses, in teaching order. Each card's points must appear in its linked
# study-guide section (guide-links-mn3.py); the builder refuses to build otherwise.
import os, runpy
_CMAP = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "items-mn3.py"))["CMAP"]
A, I, H = "Antepartum care", "Intrapartum care", "High-risk OB"

_C = [
 ("a1", A, "Prenatal visits and education", "Antepartum notes; study guide", [
   "Visits: monthly until 28 weeks, every 2 weeks until 36 weeks, then weekly until delivery.",
   "Every visit: BP, weight, FHR, urine glucose and protein, fundal height, Leopold's maneuvers.",
   "Treat a multiple pregnancy as high risk.",
   "First-visit teaching: postpartum care, the visit schedule, when to call the doctor, manifestations of pregnancy.",
   "Frequent visits allow early identification and management of risk factors."]),
 ("a2", A, "Prenatal labs and the screening timeline", "Antepartum notes", [
   "Quad screen (MsAFP, hCG, UE, inhibin-A) at 15-20 weeks identifies risks, not a diagnosis.",
   "Low-risk 1-hour GTT at 24-28 weeks; over 140 mg/dL is referred for the 100 g GTT.",
   "Indirect Coombs' antibody screen at 28 weeks for Rh-negative mothers.",
   "GBS vaginal/rectal culture at 35-37 weeks.",
   "Baseline labs: CBC, H&H, type/Rh, rubella titer, HIV, cervical smears."]),
 ("a3", A, "Tests of fetal well-being", "Antepartum notes", [
   "Reactive NST (reassuring): accelerations of 15 beats/min lasting 15 seconds with fetal movement.",
   "BPP after 28 weeks: breathing movements, body movement, tone, FHR activity (NST), amniotic fluid index.",
   "Kick counts from 27-28 weeks, 1 hour after a meal, on her side; fewer than 10 in 3 hours, call.",
   "Lung maturity: surfactant rises at 34 weeks, L/S ratio at about 35 weeks, PG at 36 weeks is definitive.",
   "Less movement in a previously active fetus may mean a placental problem."]),
 ("a4", A, "Genetic testing and counseling", "Antepartum notes; study guide", [
   "Screening is not diagnostic: it assesses for risk; follow-up diagnostic testing is needed.",
   "The nurse supports the client and does not interpret results.",
   "Risk factors: age 35+, balanced translocation, genetic disorder history, infertility or repeated loss, unknown family history.",
   "CVS: earliest (12-13 6/7 weeks), results within days, no AFP, greater loss risk than amniocentesis.",
   "Preconceptual testing is best."]),
 ("a5", A, "Diabetes in pregnancy", "Antepartum notes; High Risk OB quiz", [
   "Pregnancy is a diabetogenic state; insulin needs fluctuate, so glucose is monitored frequently.",
   "Newborn risks: macrosomia, early delivery, operative delivery, hypoglycemia after delivery.",
   "Teach the signs of preterm labor.",
   "Gestational diabetics are at risk for diabetes later in life."]),
 ("a6", A, "Teen and advanced-maternal-age pregnancy", "Antepartum notes; lecture summary", [
   "Teen risks: denial and late prenatal care, anemia, preeclampsia, CPD and cesarean, LBW or SGA baby.",
   "AMA (35+) risks: infertility, preeclampsia, bleeding, cesarean, trisomies, multiple gestation.",
   "Tobacco smoke exposure: LBW, SGA, SIDS."]),
 ("a7", A, "Substances, medications and HIV", "Antepartum notes; lecture summary", [
   "Assess substance use nonjudgmentally: OTC, then prescribed, then recreational.",
   "The fetus is in greatest danger at the beginning of pregnancy; low-molecular-weight drugs cross and do the most damage.",
   "Recent cocaine: diaphoresis, high BP and temperature, dilated pupils, sudden painful contractions, fetal tachycardia.",
   "Drug-exposed newborn: swaddle, low stimulation, methadone or phenobarbital as ordered.",
   "FAS: craniofacial anomalies, growth restriction, brain, spinal and cardiac defects."]),
 ("a8", A, "Danger signs and trimester teaching", "Antepartum notes; study guide; lecture summary", [
   "Third-trimester danger signs: vision change, headache, hand and facial edema, fever, bleeding, contractions, PROM, decreased fetal movement.",
   "Braxton-Hicks increasing in frequency and intensity early in the third trimester may be preterm labor and is urgent.",
   "Supine hypotension: turn the client onto her left side.",
   "Discomforts are expected (urinary frequency, pedal edema, backache); danger signs are reported.",
   "Assess abdominal pain with OLDCARTS."]),
 ("i1", I, "Onset of labor and true versus false labor", "Intrapartum notes", [
   "The key to true labor is cervical change.",
   "False labor is non-progressive; true labor contractions get longer, harder, closer.",
   "Premonitory signs: Braxton-Hicks, lightening, nesting, mucus plug, bloody show, SROM.",
   "Oxytocin, estrogen and prostaglandins stimulate; progesterone and adrenalin quiet the uterus."]),
 ("i2", I, "Stages and phases of labor", "Intrapartum notes", [
   "Stage 1: latent 0-3 cm, active 4-7 cm, transition 8-10 cm.",
   "Stage 2: full dilation to birth. Stage 3: birth to placenta. Stage 4: first 1-2 hours (up to 4).",
   "Transition: “I can't”; give presence, eye contact, a focus, and breathe with her.",
   "Gastric emptying is prolonged and a full bladder impedes labor."]),
 ("i3", I, "Admission, birth plans and advocacy", "L&D worksheet; study guide; Intrapartum notes", [
   "Support a stable client's birth plan and ask about other requests.",
   "Teach that walking and position changes help labor progress.",
   "Question an amniotomy for a stable client with good progress, and advocate.",
   "A fast-moving multipara is the priority: hand off the stable patient, admit, IV and labs.",
   "OP or ROP position: severe back pain."]),
 ("i4", I, "First-stage nursing care", "Intrapartum notes; Intrapartum practice test", [
   "Priority: risk for ineffective tissue perfusion; discourage supine, use left lateral or a hip wedge.",
   "After ROM: temperature every 1-2 hours, SVEs only as necessary.",
   "Fluid deficit: pulse rises, BP falls. Fluid overload: listen to lung sounds.",
   "Void every 1-2 hours.",
   "Adaptive pain responses: rubbing, hot or cold, relaxation."]),
 ("i5", I, "Danger signs in labor and intrauterine resuscitation", "Intrapartum notes", [
   "Danger signs: pulse over 100, LOC change, dinner-plate bleeding in under an hour, contractions over 70 seconds, sense of doom, FHR over 160 or under 110.",
   "Intrauterine resuscitation in order: left lateral, increase IV fluids, O₂ by mask at 10 L/min, turn off Pitocin, call the provider."]),
 ("i6", I, "Second through fourth stage and postpartum", "Intrapartum notes; study guide; L&D worksheet", [
   "Full dilation: urge to push, bulging, bloody show, caput visible, burning.",
   "Second stage: decreased cardiac output related to expulsive efforts.",
   "Placental separation: rising globular uterus, gush of blood, cord lengthens.",
   "Fourth stage: hemorrhage is the major risk; assess every 15 minutes for at least 1 hour.",
   "Blood loss of 1,000 mL or more is concerning; a boggy uterus with clots means fundal massage first."]),
 ("i7", I, "Immediate newborn care and Apgar", "Intrapartum notes; L&D worksheet", [
   "First 15-30 seconds: dry, stimulate, check respirations, suction and O₂ only if needed.",
   "Suction the mouth first, then the nose.",
   "Apgar at 1 and 5 minutes, again at 10 if either is under 7.",
   "Apgar ranges: 0-3 poor, 4-6 fair, 7-10 good.",
   "Right side promotes closure of the foramen ovale."]),
 ("i8", I, "Labor pain relief and epidural care", "Intrapartum notes", [
   "Epidural side effects: hypotension, urinary retention, decreased urge to push, platelets may drop.",
   "Epidural care: left uterine displacement, IV bolus, EFM and oximeter on, BP every 2 minutes.",
   "Ephedrine is the vasopressor for epidural hypotension.",
   "Narcan reverses narcotic effects on the newborn."]),
 ("i9", I, "Induction and cervical ripening", "Intrapartum notes", [
   "Induction needs a medical indication (for example post-term past 41.6 weeks, preeclampsia, PROM, GDM).",
   "After amniotomy: clean pad, FHT, color and amount of fluid.",
   "Bishop score rates cervical readiness.",
   "Cervidil releases 0.3 mg/hr over 12 hours; Cytotec is 25 mcg every 4 hours.",
   "VBAC clients are not candidates for prostaglandin ripening."]),
 ("i10", I, "Oxytocin and other oxytocics", "Intrapartum notes; study guide", [
   "Pitocin: IV pump, 30 units in 500 mL, secondary line at the Y-site, LR primary.",
   "Start at 2 milliunits/min, increase 1-2 every 30 minutes, maximum 20 milliunits/min.",
   "Too-frequent contractions: stop the infusion; the half-life is short.",
   "Side effects: edema and frequent, painful contractions.",
   "Methergine is an ergot for postpartum bleeding only, not if BP is high; postpartum Pitocin is 10-20 units."]),
 ("i11", I, "Assisted delivery, lacerations and cesarean birth", "Intrapartum notes; lecture summary", [
   "Never use forceps or vacuum if the fetus is not engaged or CPD is suspected.",
   "Vacuum newborn complications: scalp bruise, cephalhematoma.",
   "Lacerations: 1st skin and mucosa, 2nd fascia and muscle, 3rd anal sphincter, 4th rectal mucosa.",
   "Teach TCDB and the incentive spirometer before the cesarean.",
   "Cesarean indications: dystocia, CPD, previous cesarean, breech, fetal distress, HSV."]),
 ("h1", H, "Ectopic pregnancy", "lecture summary; study guide", [
   "Signs: missed period, pelvic pain, adnexal mass with no uterine enlargement.",
   "Dizziness on standing with severe pain suggests blood loss: stabilize, IV access, prepare for surgery.",
   "Ruptured ectopic: immediate surgery.",
   "Risk factors: PID, tubal surgery, IUD, endometriosis or adhesions; prevention is treating STIs."]),
 ("h2", H, "Spontaneous abortion and mifepristone", "High Risk OB quiz; study guide", [
   "Spontaneous abortion: vaginal spotting or bleeding, backache, pelvic cramping.",
   "Mifepristone blocks progesterone to start a medical abortion."]),
 ("h3", H, "Hyperemesis gravidarum", "lecture summary; High Risk OB quiz", [
   "Diagnosed with weight loss of 5% or more; risks are dehydration, electrolyte imbalance and ketonuria.",
   "May last throughout pregnancy.",
   "Treatment: IV fluids, electrolytes, TPN if needed, Zofran pump, antepartum admission."]),
 ("h4", H, "Rupture of membranes and cord prolapse", "lecture summary; High Risk OB quiz", [
   "PROM: before labor at any age. PPROM: before labor and before 37 weeks.",
   "With ROM, assess color, smell, amount, and watch for cord prolapse.",
   "Cord prolapse: gloved hand lifts the presenting part off the cord and stays until the emergency cesarean.",
   "Occult prolapse is not visible or palpable; frank is visibly protruding."]),
 ("h5", H, "Preterm labor and cervical insufficiency", "lecture summary", [
   "Preterm labor: ROM or cervical change before 37 weeks with indicators.",
   "Cervical insufficiency: dilation with no other indicators; causes include prior deliveries, preterm birth, infections, cone biopsy.",
   "Cerclage must be removed before labor or induction."]),
 ("h6", H, "Third-trimester bleeding: previa, accreta, abruption", "High Risk OB Part 2 notes; study guide; High Risk OB quiz", [
   "Placenta previa: no vaginal exams; any type means a cesarean.",
   "Previa care: bedrest, IV, pad count, continuous EFM, CBC, type and cross, H&H.",
   "Abruption: may have no visible bleeding; rigid, board-like abdomen; left lateral, O₂, prepare for cesarean.",
   "Accreta: villi grow into the myometrium; cesarean, possible hysterectomy.",
   "Pad weight: 1 g = 1 mL."]),
 ("h7", H, "Uterine rupture", "High Risk OB Part 2 notes; lecture summary", [
   "Risk rises with hyperstimulation (Pitocin) and prior uterine surgery; a classical incision has a much greater chance of rupture.",
   "Avoid Pitocin in VBAC; rupture needs immediate surgery."]),
 ("h8", H, "DIC, shock and amniotic fluid embolism", "High Risk OB Part 2 notes; lecture summary", [
   "DIC causes: missed abortion or IUFD, severe preeclampsia, abruption or hemorrhage, sepsis, AFE.",
   "DIC labs: platelets and fibrinogen fall, PT and PTT rise.",
   "DIC care: 16-18 gauge IVs, O₂ at 8 L/min, blood products; it stops when the uterus is evacuated.",
   "Shock: pulse up, BP and urine output down, fetal bradycardia, cold extremities.",
   "AFE: sense of impending doom, sudden hypoxia; about 80% mortality, no reliable treatment."]),
 ("h9", H, "Preeclampsia", "High Risk OB Part 2 notes; study guide; High Risk OB quiz", [
   "Mild: BP 140/90 or higher twice 4 hours apart with 1-2+ protein. Severe: 160/110 or higher twice 6 hours apart with 3-4+ protein.",
   "Worsening: rising urine protein, headache, vision change, epigastric pain, 3-4+ DTRs, clonus, oliguria.",
   "Care: dark quiet room, visitors restricted, seizure precautions, left lateral, high-protein moderate-sodium diet.",
   "Medications: antihypertensive, magnesium sulfate, Pitocin for delivery; steroids for fetal lungs.",
   "Delivery typically resolves preeclampsia; stroke is the leading cause of death."]),
 ("h10", H, "Magnesium sulfate", "High Risk OB Part 2 notes; study guide; High Risk OB quiz", [
   "Monitor B-D-U-R: blood pressure, DTRs, urine output, respiratory rate.",
   "Toxicity: respirations under 12, absent reflexes, urine under 30 mL/hr, level over 8 mg/dL (therapeutic 4-8).",
   "Calcium gluconate stays at the bedside.",
   "Flushing and warmth are expected; lung sounds check for pulmonary edema.",
   "Clonus means worsening preeclampsia, not magnesium toxicity."]),
 ("h11", H, "HELLP syndrome", "High Risk OB Part 2 notes; study guide; lecture summary", [
   "HELLP: hemolysis, elevated liver enzymes, low platelets.",
   "Do not transfer to a lower-acuity unit: vitals every 15 minutes, urine output hourly, prepare for delivery.",
   "Liver microemboli can rupture the liver capsule."]),
 ("h12", H, "Multiple pregnancy", "High Risk OB Part 2 notes; High Risk OB quiz", [
   "Vaginal delivery only if both twins are vertex.",
   "Risks: preterm labor, preeclampsia, GDM, anemia, growth restriction, PPH.",
   "Monozygotic twins have more problems and higher mortality; twin-to-twin transfusion."]),
]

CONCEPTS = [{"id": cid, "unit": unit, "title": title, "source": src, "points": pts, "items": _CMAP[cid]}
            for cid, unit, title, src, pts in _C]
