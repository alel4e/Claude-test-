# New questions for the final: Neurological Disorders outline, Final Part 1 Jeopardy, and the
# Final Part 2 Jeopardy clues the Unit 4 bank did not ask yet. Engine author format (engine/author.py).
NO = "Neurological Disorders outline"
J1, J2 = "Final Part 1 Jeopardy", "Final Part 2 Jeopardy"

# ================= NEURO =================
# ---- u1 Neuro assessment, ICP, hydrocephalus and VP shunt ----
Q("u1", "mc",
  "A nurse is assessing a 9-month-old for a neurologic problem. Which finding is usually the FIRST sign that level of consciousness is changing?",
  ["*Slight disorientation that progresses to restlessness and fussiness",
   ("Stupor that does not respond to stimulation", "Stupor and coma come last, after drowsiness.", "expects LOC changes to start with coma"),
   ("Fixed, dilated pupils", "Pupil changes are a later neuro finding, not the first LOC change.", None),
   ("Hard to keep awake", "Drowsiness follows the early restless, fussy stage.", None)],
  "Altered level of consciousness means neurologic dysfunction. The change may be subtle at first: slight disorientation or confusion progressing to restlessness and fussiness, then drowsiness and difficulty staying awake, then stupor and coma. That is why LOC is the first item on the neurologic assessment, and the Glasgow Coma Scale uses different criteria for infants and older children. (Neurological Disorders outline)",
  kw="FIRST")

Q("u1", "sata",
  "A nurse is completing a neurologic assessment on a 10-month-old. Which assessments should the nurse include? Select all that apply.",
  ["*Measure the head circumference and palpate the fontanels and sutures",
   "*Check pupil size and reaction",
   "*Assess reflexes, muscle tone and coordination",
   "*Check for neck stiffness",
   ("Ask the infant to rate headache pain from 0 to 10", "Numeric scales are for school-age children and older; infants cannot self-report.", None),
   ("Wait to assess cognitive function until the child is school-age", "Cognitive function is assessed at every age: normal for age and able to follow directions.", None)],
  "The pediatric neurologic assessment covers level of consciousness, fontanels and sutures with a head circumference, cognitive function normal for age, pupils (size, PERRLA), posture and movement (reflexes, tone, coordination), neck stiffness and vital signs. The infant brain is not well protected from trauma and myelination is incomplete at birth, so infants are at more risk for brain injury. (Neurological Disorders outline)")

Q("u1", "mc",
  "A 2-day-old has a VP shunt placed for hydrocephalus. How should the nurse position the infant right after surgery?",
  ["*Flat",
   ("Head of bed elevated 45 degrees", "Positioning is flat initially after a VP shunt.", "raises the head after a shunt"),
   ("Prone with the head down", "Prone is the position after myelomeningocele repair, not a shunt.", "confuses shunt care with myelomeningocele care"),
   ("Trendelenburg", "Not the listed position.", None)],
  "After a VP shunt the infant is positioned flat initially, with aseptic technique and monitoring for infection, shunt malfunction and increased ICP. Before surgery the nurse supports the head and neck, measures head circumference daily if 2 years or younger, protects the skin and watches feeding because these infants vomit easily. Infection is the most serious shunt complication. (Neurological Disorders outline)")

Q("u1", "mc",
  "A 14-month-old with hydrocephalus is waiting for shunt surgery. Which nursing action is part of preoperative care?",
  ["*Measure the head circumference every day",
   ("Measure the head circumference only on admission", "Head circumference is measured daily if the child is 2 or younger.", None),
   ("Keep the head immobile and do not reposition", "Position carefully and frequently to support the head and neck and protect the skin.", None),
   ("Give large feedings to build weight before surgery", "These children are prone to vomiting; feedings are watched closely.", None)],
  "Pre-op hydrocephalus care: position carefully and often to support the head and neck, measure head circumference daily if 2 years or younger, prevent skin breakdown, watch feedings because the child is prone to vomiting, and monitor for signs of increased ICP. Head circumference shows CSF building up while the fontanels are open. (Neurological Disorders outline)")

Q("u1", "tf",
  "A nurse is caring for an infant with a VP shunt. Shunt infection is the most serious complication.",
  (True, "Infection is listed as the most serious shunt complication.", None),
  "Hydrocephalus complications are shunt malfunction or failure and infection, which is the most serious. After surgery the nurse uses aseptic technique and monitors for infection, malfunction and increased ICP. (Neurological Disorders outline)")

# ---- u2 Spina bifida / myelomeningocele ----
Q("u2", "mc",
  "A newborn is born with a myelomeningocele. Which action should the nurse take before surgery?",
  ["*Cover the sac with warm, sterile, saline-moistened gauze",
   ("Cover the sac with a dry, sterile dressing", "The sac is kept moist with warm sterile saline gauze.", "lets the sac dry out"),
   ("Place the infant supine to keep the sac clean", "Lying on the sac puts pressure on it; prone or side-lying is used.", "lays the infant on the sac"),
   ("Wait 1 week for surgery so the infant can gain weight", "Surgery is done within 24-48 hours.", None)],
  "A myelomeningocele sac is protected with warm, sterile, saline gauze, and the nurse monitors for infection, positions carefully, assesses neuro status, bowel and bladder function and limb deformities. Surgery is done within 24-48 hours. After surgery the infant is prone or side-lying, and the nurse watches for bleeding or CSF leakage and measures the head daily because hydrocephalus is a common complication. (Neurological Disorders outline)", kw="before surgery")

Q("u2", "sata",
  "A nurse is caring for an infant after myelomeningocele repair. Which actions are appropriate? Select all that apply.",
  ["*Position the infant prone or side-lying",
   "*Observe the site for bleeding or CSF leakage",
   "*Measure the head circumference daily",
   "*Monitor circulation to the legs and bowel and bladder function",
   ("Place the infant supine so the incision is easy to see", "Prone or side-lying keeps pressure off the repair.", "lays the infant on the repair"),
   ("Stop neuro checks once the incision is closed", "Assess for changes in neuro status after surgery.", None)],
  "Post-op care: prone or side-lying, watch for bleeding or CSF leakage, measure head circumference daily (hydrocephalus is a complication), assess neuro status, bowel and bladder function and circulation to the legs. Teaching covers intermittent catheterization, a bowel program, ROM and signs of infection and increased ICP. (Neurological Disorders outline)")

Q("u2", "mc",
  "A mother of a newborn with spina bifida asks what may have caused it. Which response is accurate?",
  ["*“The cause is unknown, but it's thought to be related to a lack of folic acid during pregnancy.”",
   ("“It is caused by an infection after birth.”", "Neural tube defects form during the fetal period, around the 28th day after fertilization.", None),
   ("“It happens because the baby was born early.”", "Prematurity is not the cause.", None),
   ("“It is always inherited from the father.”", "The cause is unknown; folic acid deficiency is the suspected link.", None)],
  "The neural tube normally closes around the 28th day after fertilization. Spina bifida, where the spinal column does not close completely, has an unknown cause but is thought to be related to folic acid deficiency in pregnant women. Types are spina bifida occulta, meningocele and myelomeningocele. (Neurological Disorders outline)")

Q("u2", "sata",
  "A nurse is planning long-term care for a school-age child with myelomeningocele. Which needs should the plan address? Select all that apply.",
  ["*Intermittent catheterization, done by the parent first and later by the child",
   "*A bowel training program",
   "*Safety because of sensory loss and limited mobility",
   "*An IEP and individual health plan at school",
   ("Bed rest to protect the spine", "Care promotes mobility and independence with braces, walkers or a wheelchair.", None),
   ("Avoiding range-of-motion exercises", "ROM is part of continuing care.", None)],
  "Continuing care promotes independence: catheterization (parent first, then the child), bowel training, mobility with braces, wheelchair, walkers or splints, ROM, safety for sensory loss, nutrition, an IEP and IHP at school, and support. Complications include neurogenic bladder and bowel, hydrocephalus, meningitis, Chiari II malformation and sleep apnea. (Neurological Disorders outline)")

# ---- u3 Seizures and meningitis ----
Q("u3", "mc",
  "A 4-year-old begins having a generalized tonic-clonic seizure in the playroom. What should the nurse do FIRST?",
  ["*Turn the child onto the side",
   ("Place a tongue blade between the teeth", "Place nothing in the mouth.", "puts something in the mouth"),
   ("Hold the arms and legs still", "Do not restrain during a seizure.", "restrains the child"),
   ("Leave to get the seizure medication", "Stay, protect the child and note the time and movements.", None)],
  "During a seizure the nurse places the child on the side to keep the airway clear, puts nothing in the mouth, does not restrain, notes the time and movements, and protects the child from injury. A seizure lasting longer than 5 minutes may need respiratory support and IV medications. (Neurological Disorders outline)", kw="FIRST")

Q("u3", "mc",
  "A parent of a 2-year-old who had a febrile seizure asks whether this means the child has epilepsy. Which response by the nurse is best?",
  ["*“Febrile seizures don't cause brain injury or raise the risk of epilepsy; we'll treat the fever and its source.”",
   ("“Yes, epilepsy is diagnosed after one seizure.”", "Epilepsy is diagnosed after two or more seizures.", "diagnoses epilepsy after one seizure"),
   ("“Your child will likely have another seizure with this same illness.”", "Febrile seizures do not recur with the same illness.", None),
   ("“Febrile seizures usually last more than 30 minutes.”", "They are brief, usually under 15 minutes.", None)],
  "Febrile seizures happen in 3-5% of infants and young children with a rapid temperature rise in the first 24 hours of an illness. They do not recur with the same illness, do not cause brain injury or raise epilepsy risk, and are brief (usually under 15 minutes). The goal is safety, noting the time and activity, and treating the fever promptly. (Neurological Disorders outline)", kw="best")

Q("u3", "tf",
  "A nurse is teaching about seizures. Epilepsy is diagnosed after a single seizure.",
  (False, "Epilepsy is diagnosed after two or more seizures.", "diagnoses epilepsy after one seizure"),
  "Epilepsy is a brain disorder diagnosed after two or more seizures. Seizures are focal (one area of the brain) or generalized (both sides: tonic, atonic, myoclonic, clonic). True version: epilepsy needs two or more seizures. (Neurological Disorders outline)", kw="single")

Q("u3", "sata",
  "A 6-month-old is admitted with suspected bacterial meningitis. Which findings support this diagnosis? Select all that apply.",
  ["*A bulging fontanel",
   "*Sudden hyperthermia or hypothermia",
   "*Altered mental status and vomiting",
   "*Positive Kernig's and Brudzinski's signs",
   ("A sunken fontanel", "A sunken fontanel suggests dehydration; meningitis bulges it.", None),
   ("Improvement in neck stiffness when the head is flexed", "Neck stiffness and pain are meningitis signs.", None)],
  "Meningitis signs include severe headache, stiff neck, sudden hyperthermia or hypothermia (neonates), photosensitivity, nausea and vomiting, a bulging fontanel (infants), altered mental status, Kernig's and Brudzinski's signs, and a rash with Neisseria meningitidis. It is diagnosed with a CBC and lumbar puncture. (Neurological Disorders outline)")

Q("u3", "mc",
  "A child with bacterial meningitis was admitted 4 hours ago. Which room setup is correct?",
  ["*Droplet precautions, bed in the lowest position with 3 padded rails up, and suction and oxygen at the bedside",
   ("Standard precautions only, because meningitis is not contagious", "Use airborne or droplet precautions until 24 hours of antibiotics if bacterial.", None),
   ("All 4 rails down so the child can move freely", "Seizure precautions: lowest bed, 3 padded rails up.", None),
   ("Contact precautions only until the fever breaks", "Precautions continue until 24 hours after antibiotics start.", None)],
  "Meningitis care: airborne or droplet precautions until 24 hours after antibiotics (bacterial), hand hygiene and PPE; seizure precautions with the bed lowest, 3 rails up and padded, suction and oxygen at the bedside; monitoring of mental status, vital signs and labs. Complications include hearing loss, learning problems, intellectual disability, seizures and death. (Neurological Disorders outline)")

Q("u3", "tf",
  "A nurse is caring for a child with bacterial meningitis. Isolation can stop 24 hours after antibiotics are started.",
  (True, "Airborne or droplet precautions continue until 24 hours after antibiotic treatment.", None),
  "For bacterial meningitis, airborne or droplet precautions continue until 24 hours after antibiotic treatment, with hand hygiene and PPE. Vaccines prevent bacterial meningitis. (Neurological Disorders outline)")

# ---- u4 NAS ----
Q("u4", "sata",
  "A nurse uses the Finnegan scale on a newborn whose mother used opioids. Which findings are GI signs of withdrawal? Select all that apply.",
  ["*A disorganized, vigorous suck",
   "*A sensitive gag reflex",
   "*Vomiting and diarrhea",
   "*Poor feeding and weight loss",
   ("A high-pitched cry", "A high-pitched cry is a CNS sign.", "mixes up CNS and GI signs"),
   ("Sneezing, hiccups and yawning", "These are CNS signs.", "mixes up CNS and GI signs")],
  "Opioid receptors are mainly in the CNS and GI tract, so withdrawal shows in both. CNS signs: high-pitched cry, hyperirritability, increased tone, tremors, sneezing, hiccups, yawning, short sleep, seizures. GI signs: disorganized vigorous suck, sensitive gag, vomiting, diarrhea, poor feeding and weight loss. (Neurological Disorders outline)")

Q("u4", "sata",
  "Which nursing actions belong in the care of an infant with NAS? Select all that apply.",
  ["*Score symptoms with the Finnegan Neonatal Abstinence Scoring Tool",
   "*Protect the skin",
   "*Promote nutrition",
   "*Promote parent-infant interaction",
   ("Keep the room bright and active to keep the infant alert", "Care reduces the effects of withdrawal; stimulation worsens it.", None),
   ("Discharge without follow-up once feeding improves", "NAS needs long-term follow-up for neurobehavioral concerns.", None)],
  "NAS care: observe and score symptoms with the Finnegan tool, reduce the effects of withdrawal, promote nutrition, protect the skin (scratches, diarrhea), promote parent-infant interaction and early stimulation programs. Treatment is supportive, nonpharmacologic and pharmacologic, with long-term follow-up. (Neurological Disorders outline)")

# ---- u5 CP, MD, learning and intellectual disabilities ----
Q("u5", "mc",
  "A 5-year-old with spastic cerebral palsy is admitted. Which nursing intervention is the priority to keep mobility?",
  ["*Range-of-motion exercises to prevent contractures",
   ("Bed rest to save energy", "Immobility worsens contractures and skin breakdown.", None),
   ("Restricting calories to keep the child light", "CP increases caloric need; give frequent small feedings.", "restricts calories in CP"),
   ("Avoiding braces and splints", "Assistive equipment maintains function.", None)],
  "CP is a movement and posture disorder from an insult to the immature brain, usually with spasticity. Care maximizes abilities and independence: ROM to prevent contractures, increased calories with frequent small feedings, skin care, safety (helmets, special car seats) and PT, OT and speech. Most children with CP are not intellectually disabled. (Neurological Disorders outline)", kw="priority")

Q("u5", "mc",
  "A 4-year-old boy pushes on his thighs to stand up from the floor and has trouble running and jumping. Which condition does the nurse suspect?",
  ["*Muscular dystrophy",
   ("Cerebral palsy", "CP is a brain insult with spasticity, not a progressive loss of dystrophin.", "confuses CP with MD"),
   ("Spina bifida occulta", "Not the presentation described.", None),
   ("Hydrocephalus", "Hydrocephalus presents with a growing head or ICP signs.", None)],
  "Muscular dystrophy is a group of genetic disorders where a mutation removes or reduces dystrophin. Proximal and lower muscles weaken first, giving Gower's sign and difficulty walking, running and jumping, usually noted before age 6. There is no cure; death usually comes around 30 from respiratory or cardiac failure. (Neurological Disorders outline; Final Part 2 Jeopardy)", lp=True)

Q("u5", "sata",
  "A nurse is planning care for a child with muscular dystrophy. Which interventions are appropriate? Select all that apply.",
  ["*Chest physiotherapy and frequent turning and repositioning",
   "*A high-fiber, low-fat diet to prevent obesity",
   "*Range-of-motion exercises to prevent contractures",
   "*Emotional support for the child and family",
   ("A high-calorie diet to build muscle", "Obesity adds stress to weak muscles; a high-fiber, low-fat diet is recommended.", "feeds MD like CP"),
   ("Activity restriction to slow the disease", "Mobility aids and exercise are used; steroids may slow progression.", None)],
  "MD care: respiratory support (chest PT, trach/vent care, turning), nutrition that avoids obesity (high fiber, low fat), ROM to prevent contractures, skin care, safety belts and assistive devices, and family support. (Neurological Disorders outline; Final Part 2 Jeopardy)", lp=True)

Q("u5", "tf",
  "A parent asks about cerebral palsy. Most children with CP are intellectually disabled.",
  (False, "Children with CP are usually not intellectually disabled.", None),
  "CP can bring visual, hearing, speech, seizure or learning problems, but children with CP are usually not intellectually disabled. True version: most children with CP are not intellectually disabled. (Neurological Disorders outline)", kw="Most")

Q("u5", "cloze",
  "A school nurse is reviewing learning disabilities. Match each disability to the skill it affects.",
  [("Dyslexia", "Reading, writing and spelling"), ("Dyscalculia", "Math and computations"), ("Dyspraxia", "Manual dexterity and coordination")],
  "Learning disabilities affect 5-10% of school-age children and usually show up at school age. Dyslexia affects reading, writing and spelling; dyscalculia, math; dysgraphia, writing, spelling and composition; dyspraxia, manual dexterity and coordination. Treatment is compensating for the deficit with an IEP and protecting self-esteem. (Neurological Disorders outline)",
  extras=[("Developmental delays in all areas", "Delays in all areas (motor, language, social) point to intellectual disability, not a single learning disability.", "confuses learning and intellectual disability")])

Q("u5", "mc",
  "A nurse is assessing a toddler for a possible intellectual disability. What is usually the first clue?",
  ["*Developmental delays in all areas: motor, language and social",
   ("A low score on one school reading test", "A single skill problem fits a learning disability.", "confuses learning and intellectual disability"),
   ("A single febrile seizure", "Febrile seizures do not cause intellectual disability.", None),
   ("Being shorter than peers", "Height is not the first clue.", None)],
  "Intellectual disability is a significant limitation in intellectual function and adaptive behavior. Developmental delays in all areas are the first clue, and a functional assessment gives a more accurate picture than an IQ score alone. Causes can be prenatal, biologic (including inborn errors of metabolism) or external. Care uses early intervention, an IEP and long-term follow-up. (Neurological Disorders outline)", kw="first clue")

# ================= FINAL PART 1 JEOPARDY =================
Q("p3", "sata",
  "A nurse is teaching the parents of a newborn how to reduce the risk of SIDS. Which instructions should the nurse include? Select all that apply.",
  ["*Place the baby on the back to sleep",
   "*Keep the crib bare, with no pillows, bumpers or toys",
   "*Do not share a bed with the baby",
   "*Keep the baby away from tobacco smoke",
   ("Place the baby on the stomach after feedings to prevent choking", "Back to sleep is the rule.", "places infants prone to sleep"),
   ("Use soft blankets to keep the baby warm in the crib", "The crib should be bare.", None)],
  "SIDS prevention teaching is back to sleep, a bare crib, no bed sharing and no exposure to tobacco smoke. Reducing SIDS risk is part of infant disease prevention, and safe sleep also prevents suffocation. (Final Part 1 Jeopardy; Health Promotion outline)", lp=True)

Q("p1", "mc",
  "A nurse is explaining the purpose of well-child visits to new parents. Which statement best describes the primary purpose of health promotion?",
  ["*Preventing disease and injury and detecting and treating disease early",
   ("Treating illnesses after they become serious", "Health promotion focuses on prevention and early detection.", None),
   ("Completing paperwork for school entry", "Not the purpose.", None),
   ("Replacing visits to a specialist", "Not the purpose.", None)],
  "The goals of health promotion are preventing disease and injury and detecting and treating disease early. Visits include growth, development, nutrition, activity, oral and mental health, anticipatory guidance and prevention strategies. (Final Part 1 Jeopardy; Health Promotion outline)", lp=True)

Q("c1", "mc",
  "A parent says her 5-month-old now grasps toys with the whole hand, holds a bottle and has no head lag when pulled to sit. How should the nurse interpret this?",
  ["*These are expected milestones for 4-6 months.",
   ("The infant is behind; these are 2-3 month skills.", "Holding a bottle and no head lag are 4-6 month skills.", None),
   ("The infant is advanced; these are 10-12 month skills.", "10-12 months is standing alone and placing objects in containers.", None),
   ("These skills mean the infant can sit without support.", "Sitting without support comes at 7-8 months.", None)],
  "At 4-6 months infants hold a bottle, manipulate objects, have no head lag when pulled to sitting, support some weight when held standing, roll abdomen to back at 4 months and back to abdomen at 6, and sit with support by 6 months. (Final Part 1 Jeopardy; Concepts outline)", lp=True)

Q("c1", "mc",
  "A 9-year-old in the hospital is proud of finishing a model and wants to show the nurse how well he did. Which developmental stage does this reflect?",
  ["*Industry vs inferiority",
   ("Initiative vs guilt", "Initiative vs guilt is 3-6 years.", None),
   ("Identity vs role confusion", "Identity vs role confusion is 12-18 years.", None),
   ("Autonomy vs shame and doubt", "Autonomy is 1-3 years.", None)],
  "School-age children (6-12) are in Erikson's industry vs inferiority stage: they gain self-worth from performing more complex activities. Hospital care encourages projects and schoolwork for this reason. (Final Part 1 Jeopardy; Concepts outline)", lp=True)

Q("c1", "sata",
  "A nurse is assessing a 5-year-old at a well visit. Which milestones are expected for this age group? Select all that apply.",
  ["*Uses scissors",
   "*Rides a bicycle",
   "*Has a vocabulary of over 2,000 words",
   "*Climbs well",
   ("Builds a tower of only 4 blocks", "That is an age-2 toddler skill.", None),
   ("Says only mama and dada", "That is 8-10 months.", None)],
  "Preschool (3-6 years) milestones include using scissors, riding a bicycle, a vocabulary over 2,000 words, climbing well, drawing a circle, square and cross, and toileting alone by 5. (Final Part 1 Jeopardy; Concepts outline)", lp=True)

Q("y2", "mc",
  "A nurse invites a mother to help with her child's care and to share in decisions about the plan. Which approach is the nurse using?",
  ["*Family-centered care",
   ("Therapeutic play", "Therapeutic play uses toys, games and medical equipment to help children understand care.", None),
   ("Anticipatory guidance", "Anticipatory guidance prepares families for the next developmental stage.", None),
   ("Child life consultation", "A child life specialist focuses on psychosocial needs and play.", None)],
  "Family-centered care is a partnership with parents and child in the pediatric care delivery process. The nurse partners with the family, treats child and family as a unit, encourages parents to stay and keeps them informed. (Final Part 1 Jeopardy; Care of the Hospitalized Child outline)", lp=True)

Q("y1", "mc",
  "Four children are admitted to the pediatric unit. Which child is most at risk for a stressful hospital experience?",
  ["*A 2-year-old admitted for dehydration",
   ("A 7-month-old admitted for RSV", "Infants have no awareness of illness, though they sense parental anxiety.", None),
   ("A 10-year-old admitted for a fracture", "School-age children usually cooperate and understand illness better.", None),
   ("A 15-year-old admitted for appendicitis", "Teens understand illness; body image is their main concern.", None)],
  "Toddlers are most at risk for a stressful hospital experience. They notice changes in routine but don't know why, separation from parents is a major stressor, and they view pain as punishment. Keep routines, bring toys from home, offer choices and encourage parents to stay. (Final Part 1 Jeopardy; Care of the Hospitalized Child outline)", lp=True)

Q("y2", "mc",
  "A child life specialist lets a 5-year-old give a doll a shot with a real syringe before the child's own IV start. What is this called?",
  ["*Therapeutic play",
   ("Distraction", "Distraction redirects attention during the procedure.", None),
   ("Guided imagery", "Guided imagery is a relaxation technique.", None),
   ("Family-centered care", "FCC is a partnership with the family.", None)],
  "Therapeutic play uses games, toys, books, art and role-playing with real or simulated medical equipment to help children understand their disease and be more comfortable with tests, procedures and equipment. It helps the child feel secure, meet therapeutic goals and express feelings. (Final Part 1 Jeopardy; Care of the Hospitalized Child outline)", lp=True)

Q("y1", "mc",
  "A 4-year-old having a blood draw cries, \"I'm sorry, I'll be good!\" What does the nurse understand about this reaction?",
  ["*Toddlers and preschoolers often fear they are being punished for something they did or thought.",
   ("School-age children see procedures as punishment.", "School-age children better understand the causes of illness.", None),
   ("The child is showing signs of abuse.", "This is an expected developmental belief.", None),
   ("The child is trying to manipulate the nurse.", "This is fear, not manipulation.", None)],
  "Hospitalized toddlers and preschoolers often fear they are being punished for doing or thinking something bad. The nurse tells the child they are not responsible for the pain, is honest, and comforts and praises afterward. (Final Part 1 Jeopardy; Care of the Hospitalized Child outline)", lp=True)

Q("y2", "sata",
  "A nurse is preparing a 6-year-old for a painful procedure. Which interventions are appropriate? Select all that apply.",
  ["*Explain the procedure on the child's level",
   "*Gather all supplies, including items that might be needed",
   "*Do the procedure in the treatment room",
   "*Perform the procedure quickly and give comfort, praise and a reward after",
   ("Do the procedure in the child's bed so the child is comfortable", "Use the treatment room so the bed stays a safe place.", None),
   ("Avoid preparing the child so the child won't worry", "Prepare the child for procedures.", None)],
  "For painful or invasive procedures: prepare the child, explain on the child's level, have all supplies and anticipate what else might be needed, work quickly, use the treatment room, comfort during, and give comfort, praise and a reward afterward. (Final Part 1 Jeopardy; Care of the Hospitalized Child outline)", lp=True)

Q("c3", "mc",
  "A nurse is teaching a parent to measure a liquid medication at home. The dose is 1 teaspoon. How many mL is this?",
  ["*5 mL",
   ("15 mL", "15 mL is 1 tablespoon.", "confuses teaspoon and tablespoon"),
   ("30 mL", "30 mL is 1 ounce.", None),
   ("2.5 mL", "2.5 mL is half a teaspoon.", None)],
  "1 teaspoon = 5 mL; 1 tablespoon = 15 mL; 1 oz = 30 mL; 1 cup = 240 mL. Using a marked syringe or cup avoids measuring errors, one of the reasons children are at higher risk of medication errors. (Final Part 1 Jeopardy; Concepts outline)", lp=True)

Q("c3", "mc",
  "A parent asks how often acetaminophen (Tylenol) can be given for a child's fever. What should the nurse say?",
  ["*Every 4 hours as needed",
   ("Every 12 hours only", "Acetaminophen is given every 4 hours.", None),
   ("Every 6-8 hours, the same as ibuprofen", "Every 6-8 hours is the ibuprofen interval.", "confuses acetaminophen and ibuprofen intervals"),
   ("Once a day", "Not the interval.", None)],
  "Acetaminophen can be given every 4 hours for pain or fever; ibuprofen (if old enough) every 6-8 hours. No aspirin under 18 unless a provider orders it. (Final Part 1 Jeopardy; Health Promotion outline)", lp=True)

Q("c3", "mc",
  "A nurse is giving an oral medication to a 4-month-old. Which method is appropriate for this age?",
  ["*A syringe or a nipple",
   ("A medicine cup for the infant to drink from", "Cups are for older children.", None),
   ("A chewable tablet", "Infants can't chew tablets.", None),
   ("Mixing it in a full bottle of formula", "If the infant doesn't finish, the dose is lost.", None)],
  "Infants take oral medications from a syringe or a nipple. Safe administration also means verifying the rights, double-checking the math and involving the parents. (Final Part 1 Jeopardy; Concepts outline)", lp=True)

Q("c3", "mc",
  "A nurse is giving an IM medication to a 1-year-old. Which site is listed as approved for IM injections in children?",
  ["*Vastus lateralis",
   ("Dorsogluteal", "Not a listed site.", None),
   ("Back of the arm (fatty area)", "That is a subcutaneous site.", None),
   ("Side of the abdomen", "That is a subcutaneous site.", None)],
  "The Jeopardy review lists the ventrogluteal and vastus lateralis as approved IM sites; the Health Promotion outline lists the deltoid or vastus lateralis for vaccines. Both name the vastus lateralis. (Final Part 1 Jeopardy; Health Promotion outline)", lp=True)

Q("c3", "mc",
  "A provider orders 250 mg of penicillin oral solution for a child. The solution is 100 mg per 5 mL. How many mL should the nurse give?",
  ["*12.5",
   ("2.5", "2.5 is how many 5-mL units you need; multiply by 5 mL.", None),
   ("20", "20 is the concentration in mg per mL, not the dose.", None),
   ("125", "A decimal error: 250 / 100 x 5 = 12.5.", None)],
  "Dose desired / dose on hand x volume: 250 mg / 100 mg x 5 mL = 12.5 mL. Children have no standard dose, so double-check the math and validate with a second nurse. (Final Part 1 Jeopardy; Concepts outline)", lp=True,
  num={"answer": 12.5, "unit": "mL", "setup": "250 mg / 100 mg x 5 mL = 12.5 mL.", "wrong": {"2.5": "2.5 is the number of 5-mL units; multiply by 5.", "20": "20 is mg per mL.", "125": "Decimal error."}})

Q("c2", "mc",
  "A nurse is choosing a pain scale for a 4-year-old who can point to pictures. Which scale is appropriate?",
  ["*FACES or Oucher",
   ("CRIES", "CRIES is a neonatal postoperative scale.", None),
   ("NIPS", "NIPS is for preterm and term neonates.", None),
   ("Numeric 0-10 scale", "Numeric scales are for school-age and older.", None)],
  "FACES and Oucher are self-report scales for ages 3 and up. Self-report is preferred when possible; CRIES, NIPS and PIPP are for neonates, FLACC for 2 months to 7 years. (Final Part 1 Jeopardy; Concepts outline)", lp=True)

Q("c2", "mc",
  "A term neonate is 4 hours after surgery. The nurse scores crying, oxygen need, vital signs, expression and sleeplessness. Which tool is this?",
  ["*CRIES",
   ("FLACC", "FLACC is face, legs, activity, cry, consolability, from 2 months.", None),
   ("PIPP", "PIPP uses gestational age, HR, sats, brow bulge, eye squeeze and nasolabial furrow.", None),
   ("FACES", "FACES is self-report for 3 years and up.", None)],
  "CRIES stands for Crying, Requires oxygen, Increased vital signs, Expression and Sleeplessness; it is the neonatal postoperative pain scale, using behavioral and physiological indicators. (Final Part 1 Jeopardy; Concepts outline)", lp=True)

Q("c2", "mc",
  "Which child is the best candidate for a PCA pump after surgery?",
  ["*A 7-year-old who can report pain and understands how to use the button",
   ("A 3-year-old who is very anxious", "PCA needs the ability to self-report: 6 and older, some 5-year-olds.", None),
   ("A 9-month-old after hernia repair", "Infants cannot self-report or use a PCA.", None),
   ("A 6-year-old whose parent will press the button while the child sleeps", "The PCA should be self-initiated.", None)],
  "PCA candidates are 6 years and older (sometimes 5), able to self-report pain and understand how to use the pump. It works well in the first 48 hours after surgery or trauma, and the button should be self-initiated. (Final Part 1 Jeopardy; Concepts outline)", lp=True)

Q("c2", "mc",
  "A 6-year-old needs a laceration repaired and will not hold still. Which pain and cooperation approach does the nurse anticipate?",
  ["*Light or moderate sedation",
   ("Deep sedation as the first choice", "Deep sedation is avoided when possible because of its risks.", None),
   ("No pain control because the repair is quick", "Painful procedures need pain control.", None),
   ("A PCA pump", "PCA is for ongoing post-op or trauma pain.", None)],
  "Light or moderate sedation is used for painful procedures (burn or wound debridement, laceration repair, bone marrow aspiration) and for tests that need the child still (MRI, CT). Deep sedation is avoided if possible and needs careful monitoring. (Final Part 1 Jeopardy; Concepts outline)", lp=True)

Q("c2", "sata",
  "A nurse is explaining why pain must be treated in children. Which are consequences of unrelieved pain? Select all that apply.",
  ["*Shallow breathing",
   "*Irritability",
   "*Hyperglycemia",
   "*Loss of fluid and electrolytes",
   ("Faster wound healing", "Unrelieved pain does not speed healing.", None),
   ("Improved sleep", "Pain disrupts sleep.", None)],
  "Unrelieved pain in children causes shallow breathing, irritability, hyperglycemia and loss of fluid and electrolytes. That is why pain is the fifth vital sign and is reassessed after medication. (Final Part 1 Jeopardy; Concepts outline)", lp=True)

Q("h1", "mc",
  "A 31-week infant has repeated apnea with bradycardia spells. Which treatment does the nurse anticipate?",
  ["*Caffeine and monitoring of apnea and bradycardia spells",
   ("Surfactant through the ETT", "Surfactant treats RDS.", "confuses apnea of prematurity with RDS"),
   ("IV indomethacin", "Indomethacin closes a PDA.", None),
   ("Phototherapy", "Phototherapy treats hyperbilirubinemia.", None)],
  "Apnea of prematurity comes from immaturity that causes irregular breathing and can be worsened by sepsis, hypoglycemia, thermoregulation problems or reflux. Treatment is caffeine (a methylxanthine) with monitoring and documenting of apnea, bradycardia and desaturation episodes. (Final Part 1 Jeopardy; High-Risk Newborn outline)", lp=True)

Q("h2", "mc",
  "A parent asks why the preterm infant's isolette temperature is adjusted so carefully. Which response is best?",
  ["*“A neutral thermal environment keeps the baby's energy use and oxygen consumption low so the baby can grow.”",
   ("“The warmth prevents infection.”", "NTE is about energy and oxygen use.", None),
   ("“Every baby in the NICU uses the same temperature.”", "NTE is set by chronological age and weight.", None),
   ("“The warmth helps the baby learn to shiver.”", "Not the purpose.", None)],
  "A neutral thermal environment minimizes energy expenditure and oxygen consumption and facilitates growth. It is based on chronological age and weight. (Final Part 1 Jeopardy; High-Risk Newborn outline)", lp=True)

Q("h3", "mc",
  "A nurse is teaching a student about necrotizing enterocolitis. Which statement is accurate?",
  ["*It is the third cause of neonatal death and involves bowel wall inflammation followed by necrosis.",
   ("It is caused only by viral infections.", "Causes include intestinal ischemia, bacterial colonization and enteral feedings.", None),
   ("It is treated by increasing feedings.", "Treatment includes NPO, NG decompression and antibiotics.", None),
   ("It occurs mostly in post-term infants.", "It is a complication in preterm infants.", None)],
  "NEC is the third cause of neonatal death: inflammation of the bowel wall followed by areas of necrosis. Causes include intestinal ischemia, bacterial colonization and enteral feedings. Signs are distension, bloody stools, residuals and temperature instability; treatment is NPO, NG decompression, IV fluids/TPN, antibiotics and possible surgery. (Final Part 1 Jeopardy; High-Risk Newborn outline)", lp=True)

Q("h4", "mc",
  "A former 26-week infant was on a ventilator for 6 weeks. Which complication requires eye exams before discharge?",
  ["*Retinopathy of prematurity",
   ("Conjunctivitis", "Conjunctivitis is an eye infection.", None),
   ("Kernicterus", "Kernicterus comes from very high bilirubin.", None),
   ("Necrotizing enterocolitis", "NEC is a bowel condition.", None)],
  "Retinopathy of prematurity is injury to the developing retinal capillaries causing rupture and leakage, with increased risk in ventilated neonates. Treatment is vigilant oxygen management, cryotherapy or laser; it can cause retinal detachment and blindness. (Final Part 1 Jeopardy; High-Risk Newborn outline)", lp=True)

Q("h1", "mc",
  "A term infant born by cesarean has tachypnea and grunting 2 hours after birth. Which condition is most likely?",
  ["*Transient tachypnea of the newborn",
   ("Respiratory distress syndrome", "RDS is a surfactant deficiency in preterm infants.", "confuses TTN with RDS"),
   ("Bronchopulmonary dysplasia", "BPD is chronic lung disease after prolonged ventilation.", None),
   ("Apnea of prematurity", "AOP is irregular breathing in preterm infants.", None)],
  "TTN is slow absorption of lung fluid or excess fluid in the lungs, more common with cesarean, LGA, late preterm, prolapsed cord and breech births, occurring within the first 6 hours. It is time-limited (24-72 hours). The High-Risk Newborn outline marks TTN as not tested, but it appears on the Final Part 1 Jeopardy review. (Final Part 1 Jeopardy; High-Risk Newborn outline)", lp=True)

Q("p2", "mc",
  "A mother asks why her breastfed infant is protected against some illnesses. Which type of immunity is this?",
  ["*Passive immunity",
   ("Active natural immunity", "Active natural immunity follows infection.", "confuses active and passive immunity"),
   ("Active vaccine-induced immunity", "That follows a vaccine.", "confuses active and passive immunity"),
   ("Herd immunity", "Not the type described.", None)],
  "Passive immunity is receiving antibodies rather than making them, as with breastfeeding or antibodies from the placenta and immune globulin. Active immunity is producing antibodies after infection or a vaccine. (Final Part 1 Jeopardy; Health Promotion outline)", lp=True)

Q("p2", "mc",
  "A nurse is giving a 2-month-old's immunizations. Which comfort measure can be put on a pacifier?",
  ["*25% sucrose water",
   ("EMLA cream", "EMLA is a topical anesthetic applied to the skin.", None),
   ("Acetaminophen", "Acetaminophen is given after for fever or pain, not on a pacifier.", None),
   ("Vapocoolant spray", "Sprayed on the skin.", None)],
  "25% sucrose water on a pacifier or nipple comforts infants during immunizations. Other comfort measures include pressure at the site for 10 seconds, EMLA or vapocoolant spray, distraction and having the parent hold the infant. (Final Part 1 Jeopardy; Health Promotion outline)", lp=True)

Q("x2", "mc",
  "A child has red eyes with discharge after a classmate had the same symptoms. Which complication should the nurse teach the parents to watch for?",
  ["*Periorbital cellulitis",
   ("Orchitis", "A mumps complication.", None),
   ("Reye syndrome", "A varicella/aspirin complication.", None),
   ("Rheumatic fever", "A strep complication.", None)],
  "Conjunctivitis can be viral or bacterial and spreads through contact. Complications include vision loss, eye infection and periorbital cellulitis (rare). Teach handwashing, cleaning surfaces, no contacts and discarding eye makeup. (Final Part 1 Jeopardy; Communicable Diseases outline)", lp=True)

Q("x2", "mc",
  "A 10-year-old boy has swelling below and in front of the ear after contact with a sick sibling. Which condition is most likely?",
  ["*Parotitis (mumps)",
   ("Measles", "Measles has Koplik spots and a rash.", None),
   ("Fifth disease", "Fifth disease has a slapped-cheek rash.", None),
   ("Strep throat", "Strep has sore throat and fever without parotid swelling.", None)],
  "Mumps spreads by contact with oral and nasal secretions and swells the parotid gland, with orchitis in males and oophoritis in females. Use standard and droplet precautions. (Final Part 1 Jeopardy; Communicable Diseases outline)", lp=True)

Q("x1", "mc",
  "A child has a high fever, cough, runny nose, red eyes, photophobia and small bluish-white spots in the mouth. Which precautions does the nurse use?",
  ["*Airborne precautions",
   ("Contact precautions only", "Measles is spread through the air.", None),
   ("Standard precautions only", "Measles is one of the most infectious diseases.", None),
   ("Droplet precautions only", "The outline says airborne if hospitalized.", None)],
  "This is measles (rubeola): Koplik spots, photophobia, one of the most infectious diseases in the world, self-limiting. The Communicable Diseases outline lists airborne precautions if hospitalized; the Jeopardy review says droplet/airborne. Airborne covers both. (Final Part 1 Jeopardy; Communicable Diseases outline)", lp=True)

Q("p2", "mc",
  "A mother refuses all vaccines for her child because she believes that letting her child acquire diseases will help him fight off other diseases, establishing a robust immune system. The nurse provides evidence-based education to the mother when:",
  ["*Discussing that when vaccine-preventable diseases are acquired, there is risk of possible hospitalization.",
   ("Honoring the request because caregivers can refuse vaccinations", "Honoring the request is not education; the nurse encourages vaccination.", None),
   ("Explaining that developing antibodies through active disease can be beneficial in combatting future diseases.", "This supports the mother's mistaken belief.", None),
   ("Tell her that immunizing her child will benefit the health of all individuals the child is around.", "True, but it does not address her concern about her child's health.", None)],
  "Explain that if the child contracts any of the diseases that the immunizations help protect against, health complications can occur. The nurse's role is to encourage vaccination, screen, educate with the VIS and follow up. (Final Part 1 Jeopardy; Health Promotion outline)", lp=True)

# ================= FINAL PART 2 JEOPARDY clues not yet asked =================
Q("n1", "sata",
  "A 2-year-old had an orchiopexy for cryptorchidism today. Which discharge teaching is correct? Select all that apply.",
  ["*Monitor that the child is voiding",
   "*Give pain medication as ordered",
   "*Avoid tub baths for 48 hours",
   "*Avoid straddling on the hip and straddle toys for 14 days",
   ("Resume riding a tricycle the next day", "No straddle toys for 2 weeks.", None),
   ("Give a tub bath tonight to clean the incision", "No tub baths for 2 days.", None)],
  "Post-op cryptorchidism care: monitor voiding, pain management, bed rest, ice, incision care, no tub baths for 2 days, no straddling on the hip or straddle toys for 2 weeks, and teach signs of infection. Undescended testes raise the risk of infertility and malignancy. (Final Part 2 Jeopardy; Renal Disorders outline)", lp=True)
