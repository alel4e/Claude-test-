CD = "Communicable Diseases"
S = "Communicable Diseases outline"

Q(CD, "Varicella", "A 5-year-old with chickenpox is admitted. Which precautions should the nurse use?",
  ["*Airborne and contact precautions || Varicella spreads airborne and by direct contact with lesions.",
   "Droplet precautions only || Droplet is for mumps, pertussis and fifth disease.",
   "Standard precautions only || Varicella needs airborne and contact.",
   "Contact precautions only || Airborne is also required."],
  "Varicella: airborne + contact precautions; contagious 1-2 days before rash until all lesions crust.", S)

Q(CD, "Varicella", "A parent asks when a child with chickenpox can return to school. What is the nurse's best answer?",
  ["*When all of the lesions have crusted over. || Communicable period: 1-2 days before the rash until all lesions have crusted.",
   "As soon as the fever is gone. || Lesions must all be crusted.",
   "Five days after the rash appears, regardless of lesions. || The rule is crusting.",
   "After 24 hours of antibiotics. || That is strep; varicella is viral."],
  "Varicella is contagious until every lesion crusts; lesions appear in all stages at once.", S)

Q(CD, "Varicella", "Which findings are expected in varicella? Select all that apply.",
  ["*A rash that starts on the trunk, scalp and face. || Rash begins on trunk, scalp and face.",
   "*Lesions in all stages at once: macules, papules, vesicles and crusts. || Lesions at all stages; they do not erupt together.",
   "*Intense itching during the first 1-5 days of eruption. || 1-5 days of eruption = itchy.",
   "Koplik spots in the mouth. || Koplik spots are measles.",
   "*Oral lesions that reduce oral intake. || Listed.",
   "A slapped-cheek appearance. || That is fifth disease."],
  "Varicella rash: trunk/scalp/face; macule → papule → vesicle → crust, all stages at once; itchy.", S)

Q(CD, "Varicella", "Which child with varicella should receive acyclovir?",
  ["*A 7-year-old receiving chemotherapy for leukemia || Acyclovir is for immunocompromised children.",
   "A healthy 4-year-old with 20 lesions || Healthy children get supportive care.",
   "A 10-year-old with itching || Itching is managed with rash care.",
   "A 3-year-old who is fully immunized and exposed || Prevention is vaccination; VZIG is for exposed newborns and unimmunized children."],
  "Acyclovir for immunocompromised; VZIG for exposed newborns and unimmunized children; vaccine prevents.", S)

Q(CD, "Varicella", "A child with chickenpox has a fever. Which antipyretic must the parent avoid?",
  ["*Aspirin || Reye syndrome is a varicella complication; no aspirin until 18.",
   "Acetaminophen || Acceptable.",
   "Ibuprofen if the child is old enough || Acceptable.",
   "Cool fluids || Not a medication; encouraged."],
  "Varicella complications: secondary infection, thrombocytopenia, Reye syndrome (avoid aspirin).", S + "; Concepts of Pediatric Nursing outline")

Q(CD, "PPE", "Match each disease to the precautions the nurse should use. Which pairing is correct?",
  ["*Measles - airborne precautions || Measles: airborne precautions if hospitalized.",
   "Pertussis - airborne precautions || Pertussis: droplet until 5 days of antibiotics.",
   "Mumps - contact precautions only || Mumps: standard and droplet.",
   "Conjunctivitis - droplet precautions || Conjunctivitis: standard precautions."],
  "Airborne: measles, varicella (+contact). Droplet: pertussis, mumps, fifth disease (+standard). RSV: contact/droplet.", S)

M(CD, "PPE", "Select the precautions for each hospitalized child.",
  ["Airborne", "Airborne + contact", "Droplet", "Contact/droplet"],
  [("A 2-year-old with measles", 0, "Measles: airborne if hospitalized."),
   ("A 6-year-old with chickenpox", 1, "Varicella: airborne and contact."),
   ("A 3-month-old with pertussis", 2, "Pertussis: droplet until antibiotics for 5 days."),
   ("A 4-month-old with RSV", 3, "RSV: contact/droplet precautions.")],
  "Know the PPE per disease: measles airborne, varicella airborne+contact, pertussis droplet, RSV contact/droplet.", S)

Q(CD, "Pertussis", "An unimmunized 2-month-old has pertussis. How long should droplet precautions continue?",
  ["*Until the infant has received antibiotics for 5 days || Droplet precautions until antibiotics x 5 days.",
   "Until the cough stops || The cough lasts much longer; precautions end after 5 days of antibiotics.",
   "For 24 hours after the first antibiotic dose || That rule is strep throat.",
   "Until all lesions crust || That is varicella."],
  "Pertussis: droplet until 5 days of macrolide antibiotics; treat close contacts.", S)

Q(CD, "Pertussis", "Which statement about pertussis is accurate?",
  ["*About 80% of pertussis deaths are in children younger than 1 year. || Listed epidemiology; most severe under 1.",
   "Adults with pertussis are usually very sick. || Adults usually do not get very sick.",
   "Pertussis is treated with acyclovir. || It is treated with macrolides (erythromycin, azithromycin).",
   "Only the patient needs treatment. || Close contacts are treated too."],
  "Pertussis: most deaths under 1 year; macrolides; treat close contacts; DTaP and Tdap prevent.", S)

Q(CD, "Pertussis", "Which interventions belong in the care of an infant with pertussis? Select all that apply.",
  ["*Cardiac monitor and pulse oximetry with oxygen as needed during coughing spells. || Listed care.",
   "*Humidification and gentle suctioning as needed. || Listed care.",
   "*Avoid coughing triggers such as crying and exercise. || Avoid triggers (emotional response, exercise).",
   "*Teach parents the signs of respiratory failure and dehydration. || Listed teaching.",
   "Restrict fluids to decrease secretions. || Increase fluid intake.",
   "Give amoxicillin as the drug of choice. || Macrolides (erythromycin, azithromycin) are listed."],
  "Pertussis care: monitor, O2, humidity, gentle suction, fluids, rest, avoid triggers, macrolides.", S)

Q(CD, "Parotitis (mumps)", "A 12-year-old boy has swollen parotid glands. Which complication should the nurse assess for?",
  ["*Orchitis || Mumps presentation includes orchitis in males (oophoritis and mastitis in females).",
   "Koplik spots || Those are measles.",
   "Slapped-cheek rash || That is fifth disease.",
   "Nail loss || That is HFMD."],
  "Mumps: parotid swelling, orchitis, oophoritis; complications include meningitis, deafness, sterility, glomerulonephritis.", S)

Q(CD, "Parotitis (mumps)", "When is a child with mumps contagious?",
  ["*From 2-3 days before the swelling until 5 days after the swelling starts || Listed communicable period.",
   "Only while the child has a fever || Not the rule.",
   "Until all lesions crust over || That is varicella.",
   "For one week before symptoms until the rash appears || That is fifth disease."],
  "Mumps: contagious 2-3 days before swelling to 5 days after; standard + droplet precautions.", S)

Q(CD, "Parotitis (mumps)", "Which are complications of mumps? Select all that apply.",
  ["*Permanent deafness || Listed complication.",
   "*Viral meningitis with stiff neck, photophobia and headache || Listed (<10%).",
   "*Sterility || Listed complication.",
   "*Glomerulonephritis || Listed complication.",
   "Retinopathy of prematurity || Not related.",
   "Fetal anemia || That is a fifth disease risk in pregnancy."],
  "Mumps complications: meningitis, encephalitis, deafness, sterility, myocarditis, glomerulonephritis, arthritis.", S)

Q(CD, "Measles", "A child with measles has a cough, runny nose, red eyes and small bluish-white spots in the mouth. What are these spots called?",
  ["*Koplik spots || Koplik spots are small red, bluish/white spots in the mouth in measles.",
   "Satellite lesions || Those are candida.",
   "Circumoral pallor || That is fifth disease.",
   "Vesicles || Vesicles are in varicella and HFMD."],
  "Measles: prodrome (fever, cough, coryza, red eyes), Koplik spots, rash face → trunk, photophobia.", S)

Q(CD, "Measles", "Which nursing measures are appropriate for a child with measles? Select all that apply.",
  ["*Dim the lights and close the shades for photophobia. || Listed.",
   "*Use warm compresses to remove crusting on the eyelids and around the nose. || Listed.",
   "*Keep the skin clean and dry without soaps. || Listed.",
   "*Use a cool-mist vaporizer and suction gently. || Listed.",
   "Place the child on droplet precautions only. || Measles needs airborne precautions.",
   "Give aspirin for fever. || No aspirin under 18."],
  "Measles care: airborne, respiratory assessment, cool mist, gentle suction, dim lights, warm compresses, no soap.", S)

Q(CD, "Rubella", "A pregnant nurse asks about rubella protection. Which statement is supported by the materials?",
  ["*MMR is a live vaccine and is contraindicated during pregnancy. || MMR is live; pregnancy is a listed contraindication to MMR.",
   "MMR can be given at any point in pregnancy. || Pregnancy is a contraindication.",
   "Rubella is prevented by the DTaP vaccine. || MMR prevents rubella.",
   "Rubella is treated with acyclovir. || Not in the materials."],
  "Rubella prevention is MMR (live; from 12 months; 2nd dose 4-6 years; not in pregnancy).", "Health Promotion outline",
  flag="Rubella is on the blueprint, but your Communicable Diseases outline does not cover rubella itself; only the MMR vaccine rules are in your uploads.")

Q(CD, "Fifth disease", "A child has fiery red cheeks with pallor around the mouth and then a lacy rash on the trunk. Which teaching is most important?",
  ["*Keep the child away from pregnant women. || Fifth disease can cause severe fetal anemia or miscarriage.",
   "Keep the child home until all lesions crust. || That is varicella.",
   "The child is now highly contagious. || Fifth disease is NOT contagious once the rash appears.",
   "Start antibiotics today. || It is viral; care is supportive."],
  "Fifth disease: slapped cheek, lacy rash, not contagious once rash appears; avoid pregnant women; SCA crisis risk.", S)

Q(CD, "Hand, foot & mouth", "A toddler with hand, foot and mouth disease refuses to eat. Which intervention is best?",
  ["*Offer soft, bland foods and favorite cold drinks, and give acetaminophen for pain. || Mouth lesions: soft bland foods, encourage fluids, pain management.",
   "Offer citrus juices for vitamin C. || Acidic drinks hurt mouth lesions.",
   "Withhold fluids until lesions heal. || Dehydration is the main complication.",
   "Start antibiotics. || HFMD is viral."],
  "HFMD: vesicles in mouth, palms, soles; risk dehydration; soft bland foods, fluids, pain control, handwashing.", S)

Q(CD, "RSV", "Which statement about RSV is accurate?",
  ["*It is the number one reason infants are hospitalized. || Per the CDC in the outline.",
   "It only causes cold symptoms in infants. || Infants can develop respiratory distress.",
   "It cannot live on surfaces. || It lives on surfaces for several hours.",
   "It is prevented with acyclovir. || Synagis or Beyfortus prevent it."],
  "RSV: #1 cause of infant hospitalization; contact/droplet; Synagis monthly x5 or Beyfortus single dose.", S)

Q(CD, "RSV", "A parent asks how palivizumab (Synagis) is given. What does the nurse explain?",
  ["*Monthly injections for 5 months during RSV season, starting in October or November. || Listed.",
   "A single injection that lasts for life. || Beyfortus is a single injection, possibly repeated next season.",
   "A daily oral medication. || Synagis is an injection.",
   "A nasal spray given once. || Not Synagis."],
  "Synagis: monthly x 5 months (Oct/Nov start) for high-risk. Beyfortus: single injection, maybe next season.", S)

Q(CD, "Strep throat", "A child with strep throat started antibiotics this morning. When can the child return to school?",
  ["*After 24 hours of the first antibiotic dose || With treatment, no longer contagious 24 hours after the first dose.",
   "After 10 days || 10 days is the communicable period without treatment.",
   "After the full course is finished || Contagiousness ends 24 hours into treatment.",
   "Immediately || Wait 24 hours."],
  "Strep: contagious 24 h after first antibiotic dose (10 days untreated); complications rheumatic fever, PSGN.", S)

Q(CD, "Strep throat", "Which complications of strep throat should the nurse teach the family about? Select all that apply.",
  ["*Rheumatic fever || Listed.",
   "*Post-streptococcal glomerulonephritis || Listed.",
   "Reye syndrome || That is varicella with aspirin.",
   "Orchitis || That is mumps.",
   "Fetal anemia || That is fifth disease."],
  "Strep complications: rheumatic fever and post-strep glomerulonephritis: finish antibiotics.", S + "; Final Part 2 Jeopardy")

Q(CD, "Conjunctivitis", "A child has red eyes with purulent discharge and crusted eyelids in the morning. Which teaching is correct?",
  ["*Use warm compresses to wipe crusting, give antibiotic drops and discard eye makeup. || Bacterial conjunctivitis care.",
   "Keep wearing contact lenses. || No contacts while symptomatic.",
   "Use the same washcloth for both eyes. || Prevent spread; clean surfaces and wash hands.",
   "This is viral; no treatment is needed. || Purulent discharge suggests bacterial."],
  "Bacterial conjunctivitis: purulent, crusted lids, antibiotic drops; viral: watery, may be one eye.", S)

P(CD, ["Varicella: airborne + contact; contagious 1-2 days before rash until ALL lesions crust; lesions in all stages; acyclovir if immunocompromised; VZIG for exposed newborns.",
       "Measles: airborne; prodrome (fever, cough, coryza, red eyes), Koplik spots, rash face→trunk, photophobia (dim lights).",
       "Mumps: standard + droplet; contagious 2-3 days before to 5 days after swelling; orchitis, deafness, sterility, meningitis.",
       "Pertussis: droplet until 5 days of macrolides; treat contacts; 80% of deaths <1 year; DTaP/Tdap.",
       "Fifth disease: slapped cheek, lacy rash; not contagious once rash appears; avoid pregnant women.",
       "RSV: #1 infant hospitalization; contact/droplet; Synagis monthly x5 or Beyfortus once.",
       "Strep: no longer contagious 24 h into antibiotics; rheumatic fever, PSGN.",
       "Rubella (blueprint) is only covered as part of MMR in your uploads."])
