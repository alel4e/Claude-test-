# Extra questions so lighter chapters get more practice. Same sources as the main files.
AB, DT, HO2, RN2, GI2, DE2, RE2, CA2, CD2 = ("Abuse/Neglect", "Death", "Care of the Hospitalized Child", "Renal", "GI",
                                             "Derm", "Respiratory", "Cardiac", "Communicable Diseases")
A_S, D_S = "Abuse & Neglect slides", "Dying Child slides"

# ---- Abuse / Neglect ----
M(AB, "Abuse vs neglect", "For each finding, indicate whether it suggests abuse or neglect.",
  ["Abuse", "Neglect"],
  [("Bruises and fractures in various stages of healing", 0, "Multiple injuries at different healing stages are a physical abuse sign."),
   ("Clothing that is wrong for the season and an unclean body", 1, "Listed neglect signs."),
   ("A burn with sharp, demarcated lines", 0, "Demarcated burn lines suggest abuse."),
   ("Untreated dental problems and poor growth", 1, "Untreated medical/dental problems and poor growth are neglect.")],
  "Abuse = injuries (patterns, stages, instruments). Neglect = unmet needs (food, hygiene, clothing, care, supervision).", A_S)

Q(AB, "Physical abuse", "Which children are at higher risk for physical abuse? Select all that apply.",
  ["*A 2-year-old born prematurely at low birth weight. || Age under 3 and prematurity/LBW are listed risk factors.",
   "*A child cared for by an unrelated male primary caretaker. || Listed risk factor.",
   "*A child with a disability or chronic condition. || Listed risk factor.",
   "*A child whose parents are young and socially isolated. || Both are listed.",
   "A child whose parents have stable mental health and strong supports. || Supports are protective; poor mental health is the risk.",
   "A 10-year-old with no chronic conditions in a nonviolent home. || Does not match listed risk factors."],
  "Physical abuse risks: poverty, family violence, prematurity/LBW, unrelated male caretaker, abused parents, age <3, disability, substance use, isolation, young parents, mental illness.", A_S)

Q(AB, "Physical abuse", "A parent says a 6-month-old's spiral femur fracture happened when the infant rolled off the couch. What is the nurse's best action?",
  ["*Compare the story with the injury and the infant's developmental level, document in the parent's own words, and report. || Evaluating abuse: compare the incident with the degree of injury and developmental level; nurses are legally required to report.",
   "Accept the explanation because infants roll at 6 months. || The injury must match the story and development.",
   "Confront the parent and demand the truth. || Interview alone and together; document and report.",
   "Wait for the provider to decide whether to report. || Nurses are legally required to report."],
  "Suspected abuse: compare the story with the injury and development, interview alone and together, document own words, photos, report.", A_S)

Q(AB, "Physical abuse", "Which documentation practices are correct when abuse is suspected? Select all that apply.",
  ["*Use photographs and diagrams of the injuries. || Listed.",
   "*Record the child's and parent's own words in quotes. || Listed.",
   "*Maintain chain of custody for specimens. || Listed.",
   "Summarize the story in the nurse's own interpretation. || Use their own words.",
   "*Use video surveillance when Munchausen by proxy is suspected. || Listed."],
  "Abuse documentation: photos, diagrams, own words, chain of custody; video for Munchausen.", A_S)

Q(AB, "Abuse vs neglect", "A child's mother is very cooperative and knowledgeable, and the child's symptoms stop whenever she is not present. What should the nurse suspect?",
  ["*Munchausen by proxy || Jeopardy and slides: symptoms disappear when the parent is absent; mother is proxy 90%; child usually <6.",
   "Physical neglect || Neglect is unmet needs, not fabricated illness.",
   "Normal parental concern || Symptoms stopping in the parent's absence is a red flag.",
   "Emotional neglect || Not the pattern described."],
  "Munchausen by proxy: deadly; usually under 6; mother 90%; cooperative, knowledgeable; symptoms stop when she's absent.", A_S + "; Final Part 2 Jeopardy")

Q(AB, "Physical abuse", "What is the nurse's role in preventing child abuse? Select all that apply.",
  ["*Know the risk factors and identify families at risk. || Listed prevention.",
   "*Provide resources and support to families. || Listed.",
   "*Identify and report suspected abuse and neglect. || Listed.",
   "Report only when the child confirms the abuse. || Suspected abuse is reported.",
   "Avoid asking about family stress to protect privacy. || Assessing risk is part of prevention."],
  "Prevention: know risks, identify families, give resources, identify and report.", A_S)

# ---- Death ----
M(DT, "Developmental concepts of death", "Match each child's understanding of death to the age group.",
  ["Toddler", "Preschooler", "School-age", "Adolescent"],
  [("Believes death is temporary and that wishes can cause or reverse it", 1, "Preschool: magical thinking; death is temporary."),
   ("Knows death is permanent, has fears and is curious about what happens to the body", 2, "School-age: permanent and irreversible by 8-10, death anxiety (Jeopardy)."),
   ("Cannot tell the difference between separation, abandonment and death", 0, "Toddler."),
   ("Feels invincible and worries about hair loss and losing friends", 3, "Adolescent: body image, isolation from friends, may show anger.")],
  "Death concepts: infant none; toddler = separation; preschool = temporary, magical thinking; school-age = permanent (8-10); teen = invincible, body image.", D_S + "; Final Part 2 Jeopardy")

Q(DT, "Developmental concepts of death", "A 5-year-old whose brother died says, \"It's my fault because I wished he'd go away.\" How does the nurse interpret this?",
  ["*Magical thinking typical of preschoolers can cause guilt after a sibling's death. || Preschool: magical thinking can cause death (guilt with death of a sibling).",
   "The child understands death is permanent. || Preschoolers see death as temporary.",
   "This is typical adolescent anger. || The child is 5.",
   "The child has no concept of death. || Infants have no concept; preschoolers do."],
  "Preschoolers: magical thinking → guilt; reassure that wishes don't cause death.", D_S)

Q(DT, "Family care considerations", "Which actions support the family of a dying child? Select all that apply.",
  ["*Encourage parents to keep vigil at the bedside. || Listed.",
   "*Do not take the family's anger personally. || Listed.",
   "*Support the family's cultural and spiritual practices. || Listed.",
   "*It is okay for the nurse to cry with the family. || Listed.",
   "Limit the family's time with the child to protect them. || Encourage vigil and time with the child.",
   "Avoid talking about death to keep hope. || Open communication is listed."],
  "Family support: open communication, accept anger, vigil, cultural practices, keepsakes, okay to cry.", D_S)

Q(DT, "Family care considerations", "A 6-year-old has just died. Which postmortem action is appropriate?",
  ["*Ask about the family's wishes for postmortem care and allow them time with the child's body. || Listed postmortem care.",
   "Remove the body quickly to reduce the family's distress. || Allow time with the body.",
   "Discard the child's personal items. || Save all personal items.",
   "End contact with the family at discharge. || Offer ongoing support and bereavement services."],
  "Postmortem: call family/chaplain, follow wishes, time with the body, save items, bereavement team, ongoing support.", D_S)

Q(DT, "Coping", "A nurse is assessing a family whose child is terminally ill. Which areas are part of the nursing assessment? Select all that apply.",
  ["*The child's comfort level and physiologic status. || Listed.",
   "*The child's awareness of death. || Listed.",
   "*Family coping skills and social supports. || Listed.",
   "*Cultural or spiritual practices. || Listed.",
   "The family's insurance plan. || Not on the list."],
  "Dying child assessment: family-centered, physiologic status, comfort, awareness of death, coping/supports, culture/spirituality.", D_S)

Q(DT, "Coping", "Which statement about bereavement is accurate?",
  ["*Families grieve differently, and a child's death may affect family relationships and siblings. || Listed bereavement points.",
   "All families follow the same grief stages on the same timeline. || Families grieve differently.",
   "Siblings are too young to be affected. || Siblings' reactions are listed.",
   "Expected deaths cause no grief. || Sudden vs expected death both bring grief."],
  "Bereavement: sudden vs expected, families grieve differently, relationships and siblings affected, support groups.", D_S)

# ---- Hospitalized child ----
Q(HO2, "Reactions to hospitalization", "Which factors affect how a child responds to hospitalization? Select all that apply.",
  ["*Developmental age. || Listed.",
   "*Previous experiences. || Listed.",
   "*Coping skills. || Listed.",
   "*Seriousness of the diagnosis and available support people. || Both are listed.",
   "The color of the hospital room. || Not listed."],
  "Response depends on age, past experiences, coping, seriousness and support people.", "Care of the Hospitalized Child outline")

Q(HO2, "Strategies to improve the hospital experience", "A 10-year-old is admitted for 5 days. Which nursing action best supports this child?",
  ["*Knock before entering and keep the child covered during care. || School-age: privacy is important (gowns, covers, underwear), knock before entering.",
   "Keep the same toys as for a toddler. || Use age-appropriate play.",
   "Explain procedures only to the parents. || Encourage participation.",
   "Discourage schoolwork so the child can rest. || Encourage projects and schoolwork."],
  "School-age: privacy, participation, schoolwork, explain causes.", "Care of the Hospitalized Child outline")

Q(HO2, "Strategies to improve the hospital experience", "How can the nurse help the siblings and parents of a hospitalized child?",
  ["*Keep parents informed of what to expect and encourage siblings to visit with explanations. || Listed family support.",
   "Keep siblings away so they are not scared. || Encourage siblings to visit.",
   "Give updates only at discharge. || Keep parents informed.",
   "Ask parents to leave during all care. || Encourage parents to stay."],
  "Family response: support parents, keep them informed, encourage siblings to visit and explain.", "Care of the Hospitalized Child outline")

Q(HO2, "Stressors & safety", "A baby's Hugs tag alarms at the NICU exit. What does this mean?",
  ["*The tag was removed or the infant is leaving the unit without authorization. || Hugs tags alarm when removed or taken off the unit without notification.",
   "The infant's temperature is low. || The tag is a security device.",
   "The tag battery is charging. || It is a security alarm.",
   "The parents are visiting. || Visiting does not trigger it."],
  "Hugs tag: alarms if removed or leaving the unit; locates the infant via wifi.", "Care of the Hospitalized Child outline")

# ---- Renal ----
Q(RN2, "Nephrotic syndrome", "A child with nephrotic syndrome has massive edema but tachycardia and orthostatic hypotension. How does the nurse explain this?",
  ["*Circulating volume is low even though extracellular fluid is high. || Tachycardia, oliguria and orthostatic hypotension occur from decreased circulating volume despite the extracellular volume.",
   "The child is fluid overloaded in the vessels. || Albumin loss pulls fluid out of the vessels.",
   "The child has a cardiac defect. || Not the explanation.",
   "This is a side effect of albumin. || Not the explanation."],
  "Nephrotic: albumin lost in urine → fluid shifts to tissues → low circulating volume, tachycardia, orthostatic hypotension.", "Renal Disorders outline")

Q(RN2, "Acute glomerulonephritis", "Which nursing goal shows that acute glomerulonephritis is resolving?",
  ["*Normal urine output and no hematuria || Goal: normal urine output and no hematuria.",
   "No proteinuria and loss of massive edema || That is the nephrotic goal.",
   "A sweat chloride under 40 || Not related.",
   "Weight gain of 1 kg per day || Not the goal."],
  "AGN goal: normal UO, no hematuria. Nephrotic goal: normal weight, no proteinuria.", "Renal Disorders outline")

# ---- GI ----
Q(GI2, "Pyloric stenosis", "Which preoperative care is appropriate for an infant with pyloric stenosis?",
  ["*NPO with IV fluids containing electrolytes and daily weights. || Pre-op: NPO, IVFs with electrolytes, monitor labs, weigh daily, I&O.",
   "Thickened feeds every 2 hours. || The infant is NPO before surgery.",
   "Encourage large bottle feeds. || Projectile vomiting continues; NPO.",
   "Withhold IV fluids until after surgery. || Fluids and electrolytes are corrected first."],
  "Pyloric stenosis pre-op: correct fluids and electrolytes, NPO, daily weights, I&O.", "GI Disorders outline")

Q(GI2, "Celiac disease", "Which test confirms celiac disease?",
  ["*Endoscopy with duodenal biopsy || Test for diagnosis: endoscopy with duodenal biopsy.",
   "Sweat chloride || CF test.",
   "Barium enema || Used for intussusception and Hirschsprung's.",
   "Throat culture || Strep test."],
  "Celiac: IgA antibodies screen; endoscopy with duodenal biopsy confirms.", "GI Disorders outline")

Q(GI2, "Cleft lip repair", "Which complications are associated with cleft lip and palate? Select all that apply.",
  ["*Feeding difficulties. || Listed.",
   "*Speech problems. || Listed.",
   "*Otitis media and hearing problems. || Listed.",
   "*Dental deformities. || Listed.",
   "Metabolic alkalosis. || That is pyloric stenosis."],
  "Cleft complications: feeding, dental, speech, otitis media, hearing.", "GI Disorders outline; Respiratory Disorders outline")

Q(GI2, "Normal urine output", "A 16-year-old weighing 60 kg had 20 mL of urine in the last hour. What should the nurse do?",
  ["*Report it, because it is below the adolescent minimum of 30 mL/hr (0.5 mL/kg/hr). || Adolescent minimum 0.5 mL/kg/hr = 30 mL/hr.",
   "Document it as normal. || It is below minimum.",
   "Restrict fluids. || Low output needs assessment, not restriction.",
   "Recheck in 8 hours. || Report now."],
  "Adolescent minimum UO 0.5 mL/kg/hr; children and infants 1 mL/kg/hr.", "Renal Disorders outline")

# ---- Derm ----
Q(DE2, "Pressure injuries", "A nurse finds a child's heel has persistent maroon discoloration over intact skin. How should this be classified?",
  ["*Deep tissue injury || Persistent nonblanchable deep red, maroon or purple discoloration.",
   "Stage 1 || Stage 1 is nonblanchable erythema (redness), not maroon.",
   "Stage 2 || Partial-thickness loss.",
   "Unstageable || Obscured full-thickness loss."],
  "Deep tissue injury = persistent maroon/purple; unstageable = obscured base.", "Dermatological Disorders outline")

Q(DE2, "Impetigo", "Which statement about impetigo is accurate?",
  ["*It is the most common bacterial skin infection in children and occurs on damaged skin. || Listed.",
   "It is a fungal infection diagnosed with a Wood's lamp. || That is tinea.",
   "It is caused by mites. || That is scabies.",
   "It is not contagious. || Highly contagious."],
  "Impetigo: most common bacterial skin infection; strep/staph; damaged skin; self-inoculation.", "Dermatological Disorders outline")

Q(DE2, "Eczema", "A child with eczema needs an antihistamine at bedtime to help with itching and sleep. Which drug fits?",
  ["*Diphenhydramine (Benadryl) or hydroxyzine || PM antihistamines: Benadryl, hydroxyzine (sedation).",
   "Loratadine (Claritin) || An AM, non-sedating choice.",
   "Cetirizine (Zyrtec) || An AM choice.",
   "Benzoyl peroxide || An acne drug."],
  "Eczema antihistamines: AM Claritin/Zyrtec; PM Benadryl/hydroxyzine.", "Dermatological Disorders outline")

Q(DE2, "Eczema", "A child's eczema flare has resolved. Which medication is used as maintenance to lengthen the time to the next flare?",
  ["*Crisaborole (Eucrisa) || Used more as maintenance after a flare; may burn or sting.",
   "Isotretinoin || Severe acne drug.",
   "Permethrin || Scabies and lice.",
   "Nystatin || Candida."],
  "Eucrisa: maintenance, 3 months+, safe on face/genitals, may sting.", "Dermatological Disorders outline")

# ---- Respiratory ----
Q(RE2, "Respiratory distress", "Why are young infants more vulnerable to nasal congestion than older children?",
  ["*They are obligatory nose breathers until about 4 weeks of age. || Listed pediatric difference.",
   "They have a small tongue. || Infants have a LARGE tongue and epiglottis.",
   "They have more alveoli. || Fewer alveoli.",
   "They use less oxygen. || Higher O2 consumption."],
  "Obligatory nose breathers to 4 weeks: suction gently before feeds.", "Respiratory Disorders outline; High-Risk Newborn outline")

Q(RE2, "Croup", "Why do croup symptoms often worsen at night, and how can parents help?",
  ["*Cool night air or a steamy bathroom adds humidity, and keeping the child calm prevents laryngospasm. || Humidity and calm are the core treatments.",
   "Give an antibiotic before bed. || Croup (LTB) is viral.",
   "Make the child lie flat. || The child won't lie down; keep upright and calm.",
   "Let the child cry it out. || Crying increases O2 need and can cause laryngospasm."],
  "Croup at home: steamy bathroom or cool night air, keep calm, seek care for stridor at rest.", "Respiratory Disorders outline")

Q(RE2, "RSV", "Which infant needs palivizumab (Synagis) prophylaxis?",
  ["*A former 26-week infant with bronchopulmonary dysplasia || Synagis is for high-risk children; BPD teaching stresses RSV prophylaxis.",
   "A healthy term 6-month-old || Not high risk.",
   "A healthy 5-year-old || Not in the target group.",
   "A teen with acne || Not related."],
  "RSV prophylaxis (Synagis/Beyfortus) for high-risk infants such as BPD and prematurity.", "Respiratory Disorders outline; Communicable Diseases outline")

Q(RE2, "Respiratory distress", "A child with asthma is learning about triggers. Which teaching points are listed? Select all that apply.",
  ["*Learn the child's triggers, medications and warning signs. || Listed teaching.",
   "*Inform school, daycare and camps about the care plan. || Listed.",
   "*Keep follow-up appointments and maintain healthy weight. || Listed.",
   "Stop inhalers once symptoms resolve for a day. || Long-term control is the goal.",
   "Avoid all physical activity. || Age-appropriate participation is encouraged."],
  "Asthma teaching: triggers, meds, signs, school plan, follow-up, weight control, stepwise approach.", "Respiratory Disorders outline")

# ---- Cardiac ----
Q(CA2, "Coarctation of the aorta", "What is the best timing for surgical resection of coarctation of the aorta?",
  ["*In the first year of life || Surgical resection in the first year is best; balloon dilation for sick newborns.",
   "In adolescence || Too late.",
   "Only after CHF resolves on its own || Symptomatic newborns get CHF meds and early repair.",
   "Never; it resolves on its own || COA does not resolve and can recur."],
  "COA: CHF meds for symptomatic newborns, balloon dilation, resection in first year; may recur; lifelong follow-up.", "Cardiovascular Disorders outline")

Q(CA2, "Ventricular septal defect", "Which medications are used for a child with a large VSD and CHF? Select all that apply.",
  ["*Digoxin to increase contractility. || Listed VSD meds.",
   "*Diuretics to decrease the workload on the heart. || Listed.",
   "Prostaglandin E1 to keep the ductus open. || Used for TOF/TGA.",
   "Indomethacin to close the septum. || Indomethacin closes a PDA, not a VSD.",
   "Aspirin and IVIG. || Kawasaki treatment."],
  "VSD with CHF: digoxin + diuretics; surgery (patch) for large or symptomatic defects.", "Cardiovascular Disorders outline")

Q(CA2, "Patent ductus arteriosus", "Within what time does the ductus arteriosus normally close after birth, according to the PDA section?",
  ["*72 hours || PDA section: should close within 72 hours; takes longer in preemies.",
   "24 days || Not stated.",
   "6 months || That is when most small VSDs close.",
   "1 year || Not stated."],
  "Ductus closes within 72 h (PDA section); longer in preemies.", "Cardiovascular Disorders outline",
  flag="Your cardiac outline gives two times: the PDA section says the ductus closes within 72 hours; the TOF section says 10-15 hours.")

Q(CA2, "Transposition of the great vessels", "Which complications occur if transposition of the great arteries is not treated?",
  ["*Neurological deficits and death || TGA complications: neurological deficits, other heart defects, death if untreated.",
   "Hearing loss only || Not listed.",
   "Rheumatic fever || Follows strep.",
   "Coronary aneurysm || Kawasaki."],
  "TGA: nonoxygenated blood to the brain → neuro deficits, death without surgery.", "Cardiovascular Disorders outline")

# ---- Communicable ----
Q(CD2, "Immunizations", "A parent asks which vaccine prevents measles, mumps and rubella and when it is given. What is the correct answer?",
  ["*MMR, a live vaccine given at 12 months with a second dose at 4-6 years || Listed.",
   "DTaP at 2 months || DTaP prevents diphtheria, tetanus, pertussis.",
   "Hib at 2 months || Hib prevents Haemophilus influenzae type b.",
   "IPV at birth || IPV prevents polio and starts at 2 months."],
  "MMR: live, 12 months + 4-6 years. Varicella: same schedule.", "Health Promotion outline; Communicable Diseases outline")

Q(CD2, "Varicella", "Which home care helps a child with chickenpox? Select all that apply.",
  ["*Change linens frequently and provide rash care. || Listed.",
   "*Keep the child away from fragile hosts in the home. || Listed.",
   "*Encourage fluids because oral lesions affect intake. || Listed.",
   "Give aspirin for fever and itching. || No aspirin (Reye syndrome).",
   "Send the child to school once the fever is gone. || Wait until all lesions crust."],
  "Varicella home care: isolate, rash care, linens, fluids, no aspirin, school after all lesions crust.", "Communicable Diseases outline")
