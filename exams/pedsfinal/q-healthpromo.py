HP = "Health Promotion & Maintenance"
S = "Health Promotion outline"

Q(HP, "Nurse's role", "Which actions are part of the pediatric nurse's role in health promotion? Select all that apply.",
  ["*Providing anticipatory guidance so families know what to expect at the next stage. || Listed nurse role.",
   "*Advocating for children and families. || Listed nurse role.",
   "*Partnering with families and establishing trusting relationships. || Both are listed nurse roles.",
   "Making care decisions for the family so they don't feel burdened. || The nurse partners with families rather than deciding for them.",
   "*Implementing prevention strategies for disease and injury. || Listed nurse role."],
  "Nurse's role: assess, support, anticipatory guidance, teach, prevent, advocate, build trust, partner with families.", S)

Q(HP, "Nurse's role", "A nurse is doing a first well-child visit with a new family. Which action is the priority at this visit?",
  ["*Establish a partnership and explain why regular visits are important. || First visit: establish relationship (partnership), explain importance of regular visits and what each visit includes.",
   "Complete all immunizations through 6 months at once. || Vaccines follow the CDC schedule.",
   "Teach adolescent safety topics. || Teaching is matched to the child's age.",
   "Skip parent concerns to save time. || Encourage parents to express concerns."],
  "First visit: partnership, why regular visits matter, what each visit includes, invite concerns, identify risks.", S)

Q(HP, "Assessment", "A nurse is examining a 2-year-old who is crying. When should the nurse examine the ears and throat?",
  ["*Last, because intrusive or invasive activities are done at the end. || The outline: do intrusive or invasive activities last; order of assessment may vary.",
   "First, before the child gets more upset. || Intrusive steps go last.",
   "Only after sedating the child. || Not indicated.",
   "Never at this age. || Ears and throat are still examined."],
  "Peds exam: order may vary; intrusive or invasive parts last; incorporate play.", S)

M(HP, "Assessment", "For each age group, select the approach the nurse should use during a health visit.",
  ["Infant", "Toddler", "School-age", "Adolescent"],
  [("Ask the parent to step out so you can speak to the child alone", 3, "Adolescent: ask to speak alone, maintain confidentiality."),
   ("Let the child handle the equipment; expect a 5-10 minute attention span", 1, "Toddler: handle equipment, choices, 5-10 minute attention span."),
   ("Give explanations as you assess and give the child more responsibility", 2, "School-age: concrete explanations, more responsibility, teaching and demonstrations."),
   ("Keep the parent holding the child and talk calmly to the parent", 0, "Infant: parent holds, nurse calm, parent calm, baby calm.")],
  "Infant: parent holds. Toddler: handle equipment, choices. School-age: explain as you go. Adolescent: alone, confidential.", S)

Q(HP, "Growth & development", "A 6-month-old weighed 7 lb at birth. Which weight shows expected growth?",
  ["*14 lb || Weight doubles by 6 months (7 x 2 = 14 lb).",
   "10 lb || Less than double.",
   "21 lb || That is triple, expected by 1 year.",
   "28 lb || Four times birth weight is far above expected."],
  "Infant weight doubles by 6 months and triples by 1 year.", S)

Q(HP, "Growth & development", "Which growth finding in an infant is a red flag?",
  ["*A drop in the weight percentile range on the growth chart. || The outline: Red Flag = drop in percentile range for weight.",
   "Weight that stays on the 40th percentile at every visit. || Consistent growth is expected.",
   "Head circumference that tracks along the 60th percentile. || Consistent percentile is expected.",
   "Doubling the birth weight by 6 months. || Expected growth."],
  "Red flag: dropping percentiles. Track length, weight and head circumference on a growth chart.", S)

Q(HP, "Growth & development", "At what age does the nurse start plotting BMI?",
  ["*2 years || BMI starts at 2 years in the young-child assessment.",
   "Birth || Infants are tracked by length, weight and head circumference.",
   "6 years || BMI begins earlier.",
   "12 years || BMI begins at 2."],
  "BMI starts at age 2; healthy growth stays consistent (5th-85th percentile).", S)

Q(HP, "Assessment", "Which assessments are added for an adolescent at a health maintenance visit? Select all that apply.",
  ["*A scoliosis screen. || Listed adolescent assessment.",
   "*A HEADDS interview and depression screen. || Both are listed.",
   "*Hemoglobin and hematocrit for females to check for iron deficiency. || Listed adolescent assessment.",
   "*Tanner staging and cholesterol. || Both are listed.",
   "Head circumference plotted on a growth chart. || Head circumference is an infant and young child measure."],
  "Adolescent visit: scoliosis, cholesterol, Tanner, H&H (females), HEADDS, depression, BSE/TSE, sexual health teaching.", S)

Q(HP, "Immunizations", "A mother is hepatitis B positive. What does the nurse expect for the newborn?",
  ["*Hepatitis B vaccine and hepatitis B immune globulin at birth. || If the mother is HBV positive, HBIG is given along with the vaccine.",
   "Hepatitis B vaccine at 2 months only. || HepB is the only vaccine given at birth.",
   "Immune globulin only; the vaccine waits until 12 months. || The vaccine is given at birth with HBIG.",
   "No vaccines until the mother tests negative. || The infant needs protection now."],
  "HepB: only vaccine at birth (plus HBIG if mom is HBV+); 3 doses by age 2; missed dose = continue, don't restart.", S)

Q(HP, "Immunizations", "A 7-month-old missed the second hepatitis B dose. What should the nurse do?",
  ["*Continue the series; it does not need to be restarted. || If a dose is missed, the series does not need to be restarted, just continued.",
   "Restart the series from dose 1. || Not needed.",
   "Skip hepatitis B for this child. || The series is completed.",
   "Give the remaining two doses on the same day. || Doses follow timing and spacing rules."],
  "Missed doses: continue the series; catch-up schedules exist.", S)

Q(HP, "Immunizations", "An infant is 16 weeks old and has not started the rotavirus series. What should the nurse do?",
  ["*Do not give rotavirus vaccine, because the series cannot start after 15 weeks. || If the series has not been started by 15 weeks of age, it will not be given.",
   "Give the first rotavirus dose today. || Too late to start.",
   "Give rotavirus with MMR. || MMR is not given until 12 months, and rotavirus cannot start now.",
   "Give a double dose to catch up. || Never double vaccine doses."],
  "Rotavirus: live oral; don't start after 15 weeks; not given with a history of intussusception.", S)

Q(HP, "Immunizations", "Which history is a contraindication to rotavirus vaccine?",
  ["*Intussusception || Rotavirus is not given with a history of intussusception because of incidents of causing it.",
   "Egg allergy || Egg allergy is a caution for influenza vaccine.",
   "A family history of vaccine reactions || This is listed as safe to immunize.",
   "Breastfeeding || Breastfeeding is safe."],
  "Rotavirus is withheld with a history of intussusception.", S)

M(HP, "Immunizations", "For each vaccine, select when the nurse expects the first dose.",
  ["Birth", "2 months", "12 months", "11-12 years"],
  [("Hepatitis B", 0, "The only vaccine given at birth."),
   ("DTaP", 1, "DTaP at 2, 4, 6 and 15-18 months, then 4-6 years."),
   ("MMR", 2, "MMR minimum age is 12 months; second dose 4-6 years."),
   ("Meningococcal (Menactra or Menveo)", 3, "Given at 11-12 years with a booster at 16.")],
  "HepB birth; DTaP/Hib/IPV/PCV13/rotavirus 2 mo; MMR, varicella, HepA 12 mo; Tdap, MenACWY, HPV 11-12 yr.", S)

Q(HP, "Immunizations", "Why is Tdap given at 11-12 years of age?",
  ["*Immunity to pertussis wanes. || Tdap is given at 11-12 because of waning immunity of pertussis.",
   "Children younger than 11 can't receive tetanus. || DTaP gives tetanus to children under 7.",
   "It replaces the MMR booster. || Tdap does not replace MMR.",
   "It prevents HPV. || HPV has its own vaccine."],
  "Tdap at 11-12 because pertussis immunity wanes. DTaP is for under 7.", S)

Q(HP, "Immunizations", "A child is starting the Hib vaccine at 18 months of age. How many doses are needed?",
  ["*1 dose || Only 1 dose is needed if Hib is started at 15-39 months of age.",
   "2 doses || Not if started at 15-39 months.",
   "3 doses || Not if started at 15-39 months.",
   "4 doses || The 4-dose series is for infants starting at 2 months."],
  "Hib: 2, 4, 6, 12-15 months; only 1 dose if started at 15-39 months.", S)

Q(HP, "Immunizations", "A 4-year-old needs MMR and varicella vaccines but the nurse gives only MMR today. When can the varicella vaccine be given?",
  ["*At least 4 weeks later || Live virus injectable vaccines, if not given together, should be separated by at least 4 weeks.",
   "The next day || Live injectables not given together need 4 weeks.",
   "After 1 year || Only 4 weeks is required.",
   "Never, once MMR is given || Both can be given, together or 4 weeks apart."],
  "Vaccines can be given together; live injectables given separately must be 4 weeks apart.", S)

Q(HP, "Immunizations", "Which children should receive PPSV23 in addition to PCV13? Select all that apply.",
  ["*A 4-year-old with a cochlear implant. || PPSV23 may be given to children over 2 with a special condition such as a cochlear implant.",
   "*A 5-year-old who is asplenic from sickle cell anemia. || Listed special condition.",
   "A healthy 3-year-old who finished the PCV13 series. || PPSV23 is for special medical conditions.",
   "A 1-year-old with a cold. || PPSV23 is for children over 2 with special conditions.",
   "A healthy 10-year-old before a sports physical. || Not a special condition."],
  "PCV13 at 2, 4, 6, 12-15 months; PPSV23 for >2 years with cochlear implant or asplenia (sickle cell).", S)

Q(HP, "Immunizations", "A parent asks about the HPV vaccine for an 11-year-old. Which information is accurate?",
  ["*It is a two-dose series 6 months apart and can be given as early as 9 years. || Recommended at 11-12, minimum age 9, two doses 6 months apart.",
   "It is given only to females. || The outline lists prevention of penile and anal cancers too.",
   "It is a single dose at 16. || The 16-year booster is meningococcal.",
   "It is a live vaccine and can't be given with others. || There are no contraindications to giving vaccines together."],
  "HPV: 11-12 (min 9), 2 doses 6 months apart; prevents genital warts and cervical, anal, oral, penile cancers.", S)

Q(HP, "Immunizations", "Which situations are safe for a child to receive vaccines? Select all that apply.",
  ["*A mild cold with a low-grade temperature. || Mild to moderate illness is safe.",
   "*Currently taking an antibiotic for otitis media. || Antibiotic therapy is safe.",
   "*Born prematurely. || Premature birth is safe.",
   "*Had a TB skin test recently. || Recent TB test is listed as safe.",
   "An acute illness with a high fever. || Acute illness with HIGH fever is a possible contraindication.",
   "An anaphylactic reaction to this vaccine's components before. || A prior hypersensitivity reaction is a contraindication."],
  "Safe: mild illness, exposure, antibiotics, breastfeeding, prematurity, most allergies, recent TB test, family history of reaction.", S)

Q(HP, "Immunizations", "A 6-year-old receiving chemotherapy is due for MMR and varicella. What should the nurse do?",
  ["*Hold these live vaccines and notify the provider, because immunodeficiency from chemotherapy is a contraindication. || MMR and varicella are contraindicated with immunodeficiency, including chemo or steroid therapy.",
   "Give both vaccines to protect the child. || Live vaccines are contraindicated in immunodeficiency.",
   "Give MMR only. || MMR is also live.",
   "Give them in different arms to lower the risk. || Site does not change the contraindication."],
  "MMR/varicella contraindications: immunoglobulin in last 3-11 months, immunodeficiency (chemo, steroids, transplant, HIV), pregnancy.", S)

Q(HP, "Immunizations", "After a 4-month visit, which reaction should the parent report by calling 911?",
  ["*Facial or throat swelling || Call 911 for facial or throat swelling, respiratory symptoms or an unresponsive child.",
   "Redness and swelling at the injection site || Local reactions are common; use cool packs.",
   "Fussiness and a low fever || Systemic reactions are managed with acetaminophen or ibuprofen.",
   "Decreased appetite for a day || A common systemic reaction."],
  "Vaccine reactions: local (common), systemic (fever, irritability), severe (anaphylaxis: call 911).", S)

Q(HP, "Immunizations", "Which items must the nurse document after giving a vaccine? Select all that apply.",
  ["*Dose, route and site. || Listed documentation.",
   "*Vaccine name, manufacturer, lot number and expiration date. || Listed documentation.",
   "*Name and address of the provider and name and title of the nurse. || Listed documentation.",
   "The parent's insurance policy number. || Not part of vaccine documentation.",
   "*That the VIS was given and consent was signed. || The nurse's role includes VIS education and signed consent."],
  "Document: dose/route/site, vaccine, manufacturer, lot, expiration, provider, nurse; give VIS; report reactions to VAERS.", S)

Q(HP, "Immunizations", "Which injection site is approved for an IM vaccine in an infant?",
  ["*Vastus lateralis || Approved IM sites are the deltoid or vastus lateralis.",
   "Dorsogluteal || Not listed.",
   "Side of the abdomen || That is a subcutaneous site.",
   "Back of the arm (fatty area) || That is a subcutaneous site."],
  "IM: deltoid or vastus lateralis. SubQ: back of arm, side of abdomen, outer thigh.", S)

Q(HP, "Immunity", "A breastfed infant has antibodies from the mother. Which type of immunity is this?",
  ["*Passive || Passive: the body receives antibodies (breastfeeding, placenta, immune globulin).",
   "Active natural || Active natural follows infection.",
   "Active vaccine-induced || This follows a vaccine.",
   "Herd || Not a type listed in the outline."],
  "Active = body makes antibodies (infection or vaccine). Passive = receives them (breast milk, placenta, immune globulin).", S)

Q(HP, "Oral health", "Which teaching prevents early childhood caries in a toddler?",
  ["*Give only water at bedtime; no bottle or breast. || Water at bedtime only; no bottle at bedtime to prevent ECC.",
   "Offer juice in a bottle at nap time. || Limit juice and never at bedtime.",
   "Wait until all 20 teeth are in before the first dental visit. || First dentist visit by 1 year.",
   "Brush once a week. || Brush twice and floss once daily."],
  "Oral health: wipe gums, no bottle at bed, first dentist by 1 year then every 6 months, 20 teeth by 2 years, fluoride.", S)

Q(HP, "Physical activity", "A parent asks how much activity a 9-year-old needs. What does the nurse recommend?",
  ["*60 minutes of vigorous activity every day || School-age and adolescents: 60 minutes of vigorous activity daily.",
   "30 minutes three times a week || Less than recommended.",
   "60 minutes once a week || Activity is daily.",
   "No set amount if the child is not overweight || Activity builds lifetime habits for all children."],
  "Activity: infants daily tummy time and no screens before 2; young children 60 min structured + 60 unstructured; school-age/teens 60 min vigorous daily.", S)

Q(HP, "Physical activity", "Which teaching is correct for the parents of a 4-month-old? Select all that apply.",
  ["*Give supervised tummy time each day. || Listed infant activity.",
   "*Avoid all screen time until age 2. || No screen time until 2 years old.",
   "*Play with the baby using faces, talking and stimulating toys. || Listed.",
   "Leave the baby in a bouncer most of the day to build leg strength. || Infants need active play time daily.",
   "Give fruit juice daily for energy. || Limit fruit juice; none is ideal."],
  "Infant: tummy time, no screens until 2, interactive play, no juice.", S)

Q(HP, "Accident prevention", "What is the leading cause of death in adolescents?",
  ["*Unintentional injuries such as motor vehicle accidents and drowning || The outline states this directly.",
   "Cancer || Not the leading cause listed.",
   "Infections || Not the leading cause listed.",
   "Heart disease || Not the leading cause listed."],
  "Teens: unintentional injuries (MVAs, drowning) lead; never drink or text and drive; seat belts; buddy system.", S)

M(HP, "Accident prevention", "For each injury-prevention teaching, select the age group it is listed for.",
  ["Infant", "Toddler/Preschool", "School-age", "Adolescent"],
  [("No ties around the neck and keep blind cords away", 0, "Infant: strangulation prevention."),
   ("Turn pot handles inward and use a fireplace screen", 1, "Young child: burn prevention."),
   ("Leave guns alone and know emergency phone numbers", 2, "School-age teaching."),
   ("Never text and drive and keep guns unloaded in a locked safe", 3, "Adolescent teaching.")],
  "Injury prevention is matched to age: infant (choking, suffocation, falls), young child (burns, poisoning), school-age (guns, strangers), teen (driving, guns).", S)

Q(HP, "Disease/injury prevention & safety", "Which statement about infant safe sleep and SIDS risk is supported by the health promotion outline?",
  ["*Reducing SIDS risk is a disease-prevention goal for infants, and safe sleep practices prevent suffocation. || The outline lists reduce SIDS risk under infant disease prevention and safe sleep under suffocation prevention.",
   "Parental smoking does not affect infant health. || The outline says discourage parental smoking.",
   "SIDS screening is done with newborn metabolic tests. || Metabolic screening is for diseases like SCA and CF.",
   "Infants should sleep with soft toys to self-soothe. || Small toys are choking hazards; safe sleep prevents suffocation."],
  "Infant prevention: reduce SIDS risk, safe sleep, no parental smoking, screenings (SCA, CF, vision, hearing, lead).", S,
  flag="SIDS is on the blueprint, but your Health Promotion outline only says to reduce SIDS risk and use safe sleep practices; specific sleep-position rules are not in your uploads.")

Q(HP, "Nutrition", "Which nutrition teaching is appropriate for the parent of a 1-year-old? Select all that apply.",
  ["*Transition from breast milk or formula around 1 year. || Listed.",
   "*Introduce new foods gradually and avoid choking hazards. || Listed.",
   "*A decreased appetite is normal for a young child. || Listed: decreased intake normal for young child.",
   "Offer fruit juice with every meal. || Limit juices; none is ideal.",
   "Force the child to finish every meal. || Decreased intake is normal; teach healthy choices."],
  "Nutrition: transition ~1 year, new foods gradually, no choking foods, limit juice, decreased intake is normal.", S)

P(HP, ["Primary purpose of health promotion: prevent disease and avoid injury.",
       "Intrusive/invasive parts of the exam last. Adolescent: talk alone, confidential.",
       "Weight doubles by 6 mo, triples by 1 yr. Red flag: dropping percentiles. BMI from age 2.",
       "HepB at birth (+HBIG if mom HBV+); missed dose = continue. HepA from 12 mo, 2 doses 6-8 mo apart.",
       "DTaP 2/4/6/15-18 mo + 4-6 yr; Tdap 11-12 (pertussis wanes). Hib 2/4/6/12-15 mo; 1 dose if started 15-39 mo.",
       "Rotavirus: live, oral; not started after 15 weeks; no if intussusception history.",
       "MMR & varicella: live, from 12 mo, 2nd dose 4-6 yr. Live injectables not given together = 4 weeks apart.",
       "MenACWY 11-12 + booster 16. HPV 11-12 (min 9), 2 doses 6 months apart. Flu yearly from 6 mo (caution egg allergy).",
       "Safe to vaccinate: mild illness, antibiotics, prematurity, breastfeeding, recent TB test. Hold: high fever, prior anaphylaxis; live vaccines with immunodeficiency/pregnancy.",
       "Call 911 for facial/throat swelling. Report reactions to VAERS. IM: deltoid or vastus lateralis.",
       "Teeth: no bottle at bed, dentist by 1 yr then q6 mo, 20 teeth by 2. Activity 60 min daily. Teens: injuries are the #1 cause of death."])
