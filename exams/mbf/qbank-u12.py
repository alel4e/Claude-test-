# Units 1-2: slide practice questions (kept as written, last pass) and new questions from each deck.
C11, C12, C13, MN, NN, BF, PG, FD, EF, FP = ("Contemporary MN slides", "Care of the Newborn slides", "Postpartum Care slides", "Maternal Nutrition slides",
    "Newborn Nutrition slides", "Breastfeeding slides", "Pregnancy Responses slides", "Fetal Development slides", "Fetal Monitoring slides", "Feto-Pelvic slides")
SPQ = "slide practice question"

# ===================== 1.1 CONTEMPORARY MATERNAL NEWBORN NURSING =====================
Q("c2", "mc", "A maternity nurse has been named in a negligence malpractice suit. The best defense against the accusation of negligence is that the nurse:",
  ["*Met the AWHONN standards of practice.",
   ("Followed the physician's written orders.", "Following an order does not prove the nurse met the standard of care.", "thinks following orders is a legal defense"),
   ("Is a certified nurse midwife or nurse practitioner.", "A credential doesn't show the care met the standard.", None),
   ("Was acting on the advice of the nurse manager.", "A manager's advice is not the standard of care.", None)],
  "Professional organizations such as AWHONN, ANA and NANN help agencies set the standards of nursing care, so meeting AWHONN standards is the best defense against negligence. Nursing goals include evidence-based care within standards of practice. (slide practice question)", lp=True)

Q("c2", "mc", "A laboring client is being tended by her mother, older sisters, and aunts. The husband is not at the hospital. The most likely explanation for this, based on an understanding of the client's culture, is:",
  ["*Labor support is to be provided by adult women, not men.",
   ("The husband is angry at his wife.", "This assumes conflict; the pattern fits a cultural role.", "assumes family conflict instead of culture"),
   ("The client and her husband are not legally married.", "Marital status isn't suggested by who attends labor.", None),
   ("This is the indirect communication of this culture.", "Indirect communication describes how people speak, not who attends labor.", None)],
  "Culturally sensitive care adapts practice to cultural differences: who makes family decisions, male and female roles, communication, taboos and religious practices. In some cultures labor support comes from adult women, not men. (slide practice question)", lp=True)

Q("c2", "sata", "A nurse is planning culturally sensitive care for a laboring family. Which questions should guide the nurse's care? Select all that apply.",
  ["*Who makes the family's decisions?", "*What are the male and female roles in this family?", "*Are there taboos or religious practices around birth?",
   "*Are there dietary preferences or herbal remedies the client uses?",
   ("Which family members should be asked to leave so the nurse can follow routine?", "Culturally sensitive care adapts to the family rather than enforcing routine.", None)],
  "Culturally sensitive care adapts clinical practices: who makes decisions, male and female roles, communication, taboos, cultural and religious practices, plus choice of provider, diet and medications or herbals. Keeping cultural traditions strengthens family life. (Contemporary MN slides)")

Q("c2", "mc", "Which client is part of a vulnerable population with cumulative risks during pregnancy?",
  ["*An uninsured 16-year-old who smokes and has no prenatal care",
   ("A 28-year-old with insurance and regular prenatal visits", "No listed risk factors.", None),
   ("A 30-year-old nonsmoker attending childbirth classes", "No listed risk factors.", None),
   ("A 25-year-old who exercises and takes prenatal vitamins", "No listed risk factors.", None)],
  "Vulnerable populations are more susceptible to risk and may have several risks that build on each other. Listed maternal-newborn risk factors include poverty, adolescent pregnancy, AMA, tobacco, drugs and alcohol, uninsured families and barriers to primary care. (Contemporary MN slides)")

Q("c1", "mc", "Mary is 38 weeks pregnant. She has 2 living children, one born prematurely, and has had 3 miscarriages. How should the nurse record her GTPAL?",
  ["*G6 T1 P1 A3 L2",
   ("G5 T1 P1 A3 L2", "The current pregnancy counts in gravida: 6, not 5.", "leaves the current pregnancy out of gravida"),
   ("G6 T2 P0 A3 L2", "One child was preterm, so T is 1 and P is 1.", None),
   ("G6 T1 P1 A2 L2", "She had 3 miscarriages, so A is 3.", None)],
  "Gravida counts every pregnancy including the current one (6). Term (1) and preterm (1) births, abortions or losses before 20 weeks (3) and living children (2) make G6 T1 P1 A3 L2, or G6 P1132. Para counts births at 20 weeks or more, living or stillborn. (Contemporary MN slides)")

Q("c1", "mc", "Karin is pregnant. Her first 2 pregnancies ended in elective abortions; her 3rd and 4th babies, born at 38 and 39 weeks, were placed for adoption; her last 2 pregnancies delivered at 33 and 35 weeks and both children are alive. What is her GTPAL?",
  ["*G7 T2 P2 A2 L4",
   ("G6 T2 P2 A2 L4", "Include the current pregnancy: 7.", "leaves the current pregnancy out of gravida"),
   ("G7 T2 P2 A2 L2", "Living children counts all 4 who are alive, including those placed for adoption.", "counts only children living with her"),
   ("G7 T4 P0 A2 L4", "Babies born at 33 and 35 weeks are preterm.", None)],
  "G = 7 (6 past pregnancies plus the current one), T = 2 (38 and 39 weeks), P = 2 (33 and 35 weeks), A = 2 (the EABs), L = 4 living children, including those placed for adoption. Written G7 P2224. (Contemporary MN slides)")

Q("c1", "mc", "Rosita is in her 7th pregnancy. Her first and third were term deliveries, her second was stillborn at 21 weeks, and the others were two miscarriages and an ectopic pregnancy. What is her GTPAL?",
  ["*G7 T2 P1 A3 L2",
   ("G7 T2 P0 A4 L2", "A stillbirth at 21 weeks is past 20 weeks, so it counts as a preterm birth, not an abortion.", "counts a stillbirth after 20 weeks as an abortion"),
   ("G7 T3 P0 A3 L2", "The stillbirth at 21 weeks was preterm, not term.", None),
   ("G6 T2 P1 A3 L2", "Include the current pregnancy: 7.", "leaves the current pregnancy out of gravida")],
  "A stillborn is a fetus born deceased after 20 weeks, so the 21-week stillbirth counts as preterm. Abortion is loss before 20 weeks, including miscarriages and ectopics. G7 T2 P1 A3 L2 (G7 P2132). (Contemporary MN slides)")

Q("c1", "mc", "A client's last menstrual period began on May 7, 2023. Using Naegele's rule, what is her estimated date of delivery?",
  ["*February 14, 2024",
   ("February 7, 2024", "This forgets to add 7 days.", None),
   ("February 14, 2023", "This forgets to add 1 year.", "forgets to change the year in Naegele's rule"),
   ("August 14, 2023", "This adds 3 months instead of subtracting.", None)],
  "Naegele's rule: first day of LMP minus 3 months, plus 7 days, plus 1 year. May minus 3 months is February; 7 + 7 = 14; 2023 + 1 = 2024. Ultrasound dating is the most accurate. (Contemporary MN slides)")

Q("c1", "mc", "A client's LMP began November 26, 2023. What is her EDD by Naegele's rule?",
  ["*September 2, 2024",
   ("August 33, 2024", "August has 31 days, so day 33 rolls over to September 2.", None),
   ("August 26, 2024", "This forgets to add 7 days.", None),
   ("September 2, 2023", "This forgets to add 1 year.", "forgets to change the year in Naegele's rule")],
  "November minus 3 months is August; 26 + 7 = 33, which rolls over to September 2; 2023 + 1 = 2024. When the added days pass the end of the month, move into the next month. (Contemporary MN slides)")

Q("c1", "sata", "A nurse is reviewing obstetric terms. Which statements are accurate? Select all that apply.",
  ["*Para counts births at 20 weeks or more, living or stillborn.", "*Abortion is a loss or termination before 20 weeks.", "*Term is 37.0-41.6 weeks.",
   "*Viability is 24 weeks or 500 grams.",
   ("Gravida counts only past pregnancies, not the current one.", "Gravida includes the current pregnancy.", "leaves the current pregnancy out of gravida"),
   ("Preterm begins at 32 weeks.", "Preterm is 20.0-36.6 weeks.", None)],
  "Gravida is the total number of pregnancies including the current one. Para is births at 20 weeks or more. Abortion is before 20 weeks; a stillborn is born deceased after 20 weeks, which differs from viability (24 weeks or 500 g). Preterm 20.0-36.6, term 37.0-41.6, post-term 42 weeks or more. (Contemporary MN slides)")

Q("c1", "mc", "A client is 28 weeks pregnant with a single fetus. Using McDonald's method, what fundal height does the nurse expect?",
  ["*About 26-30 cm",
   ("About 20 cm", "20 cm fits about 20 weeks.", None),
   ("About 36 cm", "36 cm fits about 36 weeks.", None),
   ("About 14 cm", "14 cm is too small for 28 weeks.", None)],
  "McDonald's method: fundal height in centimeters matches the weeks of gestation, plus or minus 2 weeks, between about 22-24 and 34 weeks. Ultrasound (gestational sac, crown-rump length, biparietal diameter) also dates pregnancy. (Contemporary MN slides)")

# ===================== 1.2 CARE OF THE NEWBORN =====================
Q("n3", "mc", "Which of the following is protective tissue that assist in thermoregulation in the neonate?",
  ["*Brown adipose tissue",
   ("Foramen ovale", "The foramen ovale is a fetal heart opening.", None),
   ("Bilirubin", "Bilirubin is a breakdown product of red cells.", None),
   ("Vernix", "Vernix is the cheesy skin coating.", None)],
  "Brown adipose tissue (brown fat) can be metabolized to generate warmth in the neonate through non-shivering thermogenesis. It is found in the upper body, neck, axillae, upper back and around the kidneys and adrenals. (slide practice question)", lp=True)

Q("n5", "mc", "The neonate is given which of the following to facilitate blood coagulation?",
  ["*Vitamin K",
   ("Oxygen", "Oxygen does not affect clotting.", None),
   ("Erythromycin", "Erythromycin prevents ophthalmia neonatorum.", None),
   ("Hepatitis B Vaccine", "The vaccine prevents hepatitis B.", None)],
  "Vitamin K is administered IM after birth to compensate for the absence of Vitamin K due to the lack of intestinal flora. It is needed to make prothrombin and prevents hemorrhagic disease of the newborn. (slide practice question)", lp=True)

Q("n5", "mc", "A nurse is giving a newborn's vitamin K injection. What is the appropriate site for an IM injection in a newborn?",
  ["*The middle third of the vastus lateralis",
   ("The deltoid", "The newborn deltoid is too small.", None),
   ("The dorsogluteal muscle", "This site is not used in newborns.", None),
   ("The abdomen", "The abdomen is not an IM site.", None)],
  "The middle third of the vastus lateralis muscle is the preferred site for intramuscular injection in the newborn. Vitamin K goes in the left vastus lateralis and the hepatitis B vaccine in the right. (slide practice question)", lp=True)

Q("n1", "mc", "A term newborn weighs 4,200 g, above the 90th percentile. Which complication should the nurse monitor for?",
  ["*Hypoglycemia",
   ("Hyperthermia from extra fat", "LGA risks include hypoglycemia, birth trauma and polycythemia, not hyperthermia.", None),
   ("Heat loss from little body fat", "Heat loss is an SGA risk.", "mixes up LGA and SGA risks"),
   ("Immature lungs from post-term birth", "Size, not gestational age, is the issue here.", None)],
  "LGA is above the 90th percentile (over 4,000 g at term). Risks are birth trauma, CPD, more inductions and cesareans, hypoglycemia, polycythemia and hyperviscosity. Maternal diabetes is a major risk factor. (Care of the Newborn slides)")

Q("n1", "sata", "A term infant weighs 2,300 g, below the 10th percentile. Which risks does the nurse anticipate? Select all that apply.",
  ["*Heat loss", "*Hypoglycemia", "*Meconium aspiration", "*Hyperbilirubinemia",
   ("Birth trauma from large size", "Birth trauma is an LGA risk.", "mixes up LGA and SGA risks"),
   ("Polycythemia from maternal diabetes", "This pattern fits LGA infants of diabetic mothers.", None)],
  "SGA is below the 10th percentile (under 2,500 g at term). Risks are heat loss, meconium aspiration, asphyxia, RDS, intrauterine infection, hyperbilirubinemia and hypoglycemia. Causes include malnutrition and placental or vascular problems. (Care of the Newborn slides)")

Q("n1", "mc", "Which statement about gestational age assessment is accurate?",
  ["*Gestational age correlates more closely with maturity than weight does.",
   ("Weight is the best measure of a newborn's maturity.", "Gestational age, not weight, predicts maturity.", None),
   ("AGA means above the 90th percentile.", "AGA is between the 10th and 90th percentile.", None),
   ("The Ballard assesses only physical features.", "The Ballard rates neuromuscular and physical maturity.", None)],
  "Gestational age correlates more closely with maturity (functional capacity) than weight. The Ballard scores neuromuscular maturity (posture, square window, arm recoil, popliteal angle, scarf sign, heel to ear) and physical maturity (skin, lanugo, plantar surface, breast, eye/ear, genitals). (Care of the Newborn slides)")

Q("n1", "mc", "A post-term infant is born at 42 weeks. Which risk is linked to decreasing placental function?",
  ["*Meconium aspiration syndrome",
   ("Respiratory distress syndrome from low surfactant", "RDS is a preterm risk.", "mixes up preterm and post-term risks"),
   ("Necrotizing enterocolitis", "NEC is a preterm risk.", None),
   ("Sepsis from an immature immune system", "Immature immunity is a preterm risk.", None)],
  "Post-term births may have decreasing placental function, leading to polycythemia, hypoglycemia and meconium aspiration syndrome. Preterm infants instead face RDS, NEC, thermoregulation problems, hypoglycemia, hyperbilirubinemia and sepsis. (Care of the Newborn slides)")

Q("n2", "mc", "A parent asks how to care for the newborn's umbilical cord. Which instruction is correct?",
  ["*“Don't clean it; just watch it and call for swelling, redness, foul odor, discharge or bleeding.”",
   ("“Clean it with alcohol at every diaper change.”", "The slides say do not clean the cord, just assess it.", "applies alcohol to the cord"),
   ("“It should fall off within 2 days.”", "It falls off in 7 to 14 days.", None),
   ("“Cover it with a tight bandage.”", "The cord stays open and dry.", None)],
  "Cord care: do not clean, just assess. Teach parents to report swelling, redness, foul odor, discharge or active bleeding. The cord falls off in 7 to 14 days. (Care of the Newborn slides)")

Q("n2", "sata", "A nurse is caring for a newborn after circumcision. Which actions are correct? Select all that apply.",
  ["*Assess the site every 15 minutes for 1 hour, then every 30 minutes twice, then at each diaper change.", "*Apply petroleum jelly generously unless a Plastibell was used.",
   "*Watch for the first void.", "*Expect a few drops of blood.",
   ("Clean the incision with alcohol.", "Do not use alcohol; cleanse with warm water and pat dry.", None),
   ("Withhold comfort measures so bleeding can be assessed.", "Comfort care and skin-to-skin help soothe the infant.", None)],
  "Circumcision: offer a sucrose nipple before. After, assess q15 min x 1 hr, then q30 min x 2, then each diaper change; a few drops of blood are normal; petroleum jelly unless Plastibell; watch for first void; clean with warm water, no alcohol; comfort and skin-to-skin. (Care of the Newborn slides)")

Q("n2", "mc", "A parent asks how to care for an uncircumcised penis. What should the nurse teach?",
  ["*“Leave it alone; don't retract the foreskin. It retracts naturally by age 2-5.”",
   ("“Retract the foreskin daily to clean underneath.”", "Do not attempt retraction.", None),
   ("“Use alcohol wipes on the tip.”", "Gently clean any smegma at the end of the foreskin.", None),
   ("“It should retract fully by 1 month.”", "Natural retraction happens by age 2-5.", None)],
  "Uncircumcised penis: leave it alone, do not retract, natural retraction by age 2-5, gently clean any smegma at the end of the foreskin, and teach other caregivers. (Care of the Newborn slides)")

Q("n2", "mc", "A nurse is planning a newborn's first bath. Which evidence-based practice applies?",
  ["*Delay the bath for at least 12 hours, or until home",
   ("Bathe right after birth before skin-to-skin", "Skin-to-skin and breastfeeding come first; delay the bath.", None),
   ("Bathe the head first and dry at the end", "Bathe quickly, dry as you go, head last.", None),
   ("Bathe regardless of temperature", "Check VS first; RRMC policy requires T of 98 F and R under 60.", None)],
  "Evidence-based practice delays the bath at least 12 hours or until home. When bathing: check VS first, include parents, bathe quickly, dry as you go, head last, then hat and double wrap or skin-to-skin for an hour and recheck the temperature. (Care of the Newborn slides)")

Q("n3", "mc", "A newborn is 20 minutes old, awake and alert, with a rapid heart rate and brief nasal flaring. What is the best nursing action?",
  ["*Keep the infant skin-to-skin and start the first feeding",
   ("Take the infant to the nursery for a bath", "The first period of reactivity is the golden hour for skin-to-skin.", None),
   ("Begin oxygen for the flaring", "Transient flaring and grunting can occur; monitor.", None),
   ("Let the infant sleep undisturbed", "The first 30 minutes are an alert period ideal for feeding.", None)],
  "The first period of reactivity (first 30 minutes, the golden hour) is awake, alert and active, with rapid RR and HR; transient flaring, grunting and retractions may occur and are monitored. It is the perfect time for skin-to-skin and the first feed. (Care of the Newborn slides)")

Q("n3", "mc", "A newborn was placed on a cold scale. Which mechanism of heat loss occurred?",
  ["*Conduction",
   ("Convection", "Convection is heat lost to cooler moving air.", None),
   ("Evaporation", "Evaporation is moisture leaving the skin.", None),
   ("Radiation", "Radiation is heat lost to a nearby cool surface without touching it.", "confuses radiation and conduction")],
  "Conduction is direct contact with a cooler surface; convection is heat flowing to cooler air; evaporation is body moisture converting to air; radiation is heat lost to a nearby cooler solid surface (a cold window) without contact. (Care of the Newborn slides)")

Q("n3", "sata", "A newborn is cold stressed. Which effects should the nurse expect? Select all that apply.",
  ["*Acrocyanosis from peripheral vasoconstriction", "*Increased oxygen requirement and respiratory rate", "*Hypoglycemia from increased metabolic rate",
   "*Metabolic acidosis", ("Increased surfactant production", "Cold stress raises oxygen need and can lead to RDS.", None)],
  "Cold stress causes peripheral vasoconstriction (acrocyanosis), increased RR and oxygen need (RDS risk), increased BMR and glucose use (hypoglycemia) and metabolic acidosis, which can cause death. Best prevention: skin-to-skin, a non-cotton hat, a warm blanket over the dyad and breastfeeding. (Care of the Newborn slides)")

Q("n3", "mc", "What is the normal blood glucose range for a newborn on day 1?",
  ["*40-60 mg/dL",
   ("50-90 mg/dL", "50-90 is the range after day 1.", None),
   ("20-40 mg/dL", "Under 40 is hypoglycemia.", None),
   ("90-120 mg/dL", "This is above the newborn range.", None)],
  "Newborn normal glucose is 40-60 mg/dL on day 1 and 50-90 mg/dL after. Glycogen stored in the liver is the main energy source in the first 4-6 hours; hypothermia, hypoxia and delayed feeding exhaust it quickly. (Care of the Newborn slides)")

Q("n4", "mc", "A newborn's mother is O negative and the infant is A positive. What should the nurse monitor closely?",
  ["*Jaundice and serum bilirubin levels",
   ("Blood glucose only", "Blood incompatibility raises the risk of hyperbilirubinemia.", None),
   ("Temperature only", "The concern is hemolysis and jaundice.", None),
   ("Hearing", "Hearing is screened for all infants; this concern is jaundice.", None)],
  "Hemolytic disease of the newborn occurs with Rh incompatibility (mother Rh-, infant Rh+) or ABO incompatibility (mother O, infant A, B or AB). These infants are watched for jaundice and bilirubin levels; the direct Coombs test measures antibody-coated RBCs in the newborn. (Care of the Newborn slides)")

Q("n4", "mc", "A newborn is 30 hours old and has mild jaundice. How does the nurse interpret this?",
  ["*Physiologic jaundice, which appears after the first 24 hours",
   ("Pathologic jaundice requiring emergency treatment", "Pathologic jaundice is present at birth or in the first 24 hours.", "calls physiologic jaundice pathologic"),
   ("A sign of hypoglycemia", "Jaundice comes from bilirubin, not glucose.", None),
   ("Normal only in formula-fed infants", "Jaundice may occur with breastfeeding if the baby isn't nursing often enough.", None)],
  "Physiologic jaundice (icterus neonatorum) appears after the first 24 hours because the immature liver clears bilirubin slowly. Pathologic jaundice is present at birth or in the first 24 hours. Indirect (unconjugated) bilirubin cannot be excreted and is a potential neurotoxin. (Care of the Newborn slides)")

Q("n4", "mc", "A nurse notes a brick-red stain in a newborn's diaper on day 2. What is the best interpretation?",
  ["*Uric acid crystals, a common finding in the first days",
   ("Blood in the urine requiring a urine culture", "Brick-red rust stain is uric acid crystals.", None),
   ("Meconium", "Meconium is tarry black stool.", None),
   ("Pseudomenstruation", "Pseudomenstruation is vaginal discharge from maternal hormones.", None)],
  "The newborn should void in the first 12-24 hours, then once per day of life up to day 5, then at least 5 times a day. Urine is straw-colored and almost odorless; uric acid crystals leave a brick-red rust stain. (Care of the Newborn slides)")

Q("n4", "mc", "A parent asks what a breastfed baby's stools should look like after the milk comes in. What is the best answer?",
  ["*Mustard yellow, semi-liquid and seedy",
   ("Tarry black", "Tarry black is meconium.", None),
   ("Pasty, pale yellow-brown with an odor", "That describes formula stools.", None),
   ("Hard and dark green", "This is not a normal breastfed stool.", None)],
  "Stools progress from meconium (tarry black) to transitional (green), then formula stools (pasty, pale yellow-brown, odor) or mature breastfed stools (mustard yellow, semi-liquid, seedy). Bowel sounds are heard within the first hour. (Care of the Newborn slides)")

Q("n5", "mc", "A nurse instills erythromycin ophthalmic ointment in a newborn. What is the purpose?",
  ["*To prevent ophthalmia neonatorum from gonorrhea or chlamydia in the birth canal",
   ("To treat jaundice", "Erythromycin ointment is an antibiotic for the eyes.", None),
   ("To prevent hemorrhagic disease", "Vitamin K prevents hemorrhagic disease.", "confuses erythromycin with vitamin K"),
   ("To provide immunity to hepatitis B", "The hepatitis B vaccine does that.", None)],
  "Erythromycin ophthalmic ointment, a 1/4 to 3/4 inch ribbon in both eyes within 1 hour of birth, prevents ophthalmia neonatorum: an eye infection in the first 30 days transmitted through a birth canal infected with gonorrhea or chlamydia. (Care of the Newborn slides)")

Q("n5", "mc", "A mother's HBsAg status is unknown at discharge. What does the nurse expect for the newborn?",
  ["*Hepatitis B vaccine plus HBIG in the opposite thigh",
   ("Hepatitis B vaccine only", "HBIG is added when the mother is HBsAg positive or unknown.", None),
   ("HBIG only, vaccine at 2 months", "The vaccine is given with HBIG.", None),
   ("No hepatitis B prophylaxis until the result returns", "Unknown status at discharge calls for HBIG and vaccine.", None)],
  "Hepatitis B vaccine is given IM in the right vastus lateralis, the first of 3 doses. HBIG is given in the opposite thigh for infants of HBsAg-positive mothers or mothers whose status is unknown at discharge; it provides passive immunity for 1-3 months. (Care of the Newborn slides)")

Q("n5", "mc", "A newborn's NIPS score is 4 during a heel stick. What should the nurse do?",
  ["*Intervene right away and reassess every minute until the score is 2 or less",
   ("Document and reassess at the next routine check", "A score of 3 or more needs immediate attention.", None),
   ("Give acetaminophen as the first measure", "Non-drug measures and sucrose come first; acetaminophen is rarely given.", None),
   ("Stop all care for an hour", "Intervene and reassess every minute.", None)],
  "RRMC policy: perform a NIPS on admission, with each assessment, and before and after painful procedures. A score of 3 or more needs immediate intervention; reassess every minute until 2 or less. Non-drug measures: skin-to-skin, swaddling, sucking, reduced stimuli. (Care of the Newborn slides)")

# ===================== 1.3 POSTPARTUM CARE =====================
Q("o4", "mc", "If a new mother is weepy and teary eyed, you should?",
  ["*Recognize this as normal behavior d/t hormonal shifts and it will resolve shortly",
   ("Get her a psych consult and ask the father to not leave her alone with the baby.", "Weepiness is postpartum blues, a normal finding.", "calls the blues depression"),
   ("Remove the baby from the room and give it a bottle so the mom can catch up on her sleep.", "Removing the baby interferes with bonding and feeding.", None),
   ("Tell her she is being ridiculous; doesn't she know how many people can't even have a baby?", "This is dismissive and unprofessional.", None)],
  "Postpartum blues are a mild, transient mood disturbance often starting on day 3 and lasting 2-3 days, affecting 50-75% of women, linked to the drop in estrogen and progesterone. They are temporary and usually need no treatment. (slide practice question)", lp=True)

Q("o1", "mc", "A nurse assesses a client 1 hour after vaginal birth. Where should the fundus be?",
  ["*Firm, midline, at or below the umbilicus",
   ("Boggy and 3 cm above the umbilicus", "Boggy and high suggests atony or a full bladder.", None),
   ("Not palpable", "The fundus is no longer palpable by about day 10.", None),
   ("Firm and deviated to the right", "Deviation suggests a full bladder.", None)],
  "Right after delivery the fundus is at or below the umbilicus, midline and firmly contracted. It then descends about 1 cm a day and is no longer palpable by day 10; involution takes 6-8 weeks. (Postpartum Care slides)")

Q("o1", "sata", "Which factors inhibit uterine involution? Select all that apply.",
  ["*A full bladder", "*Retained placental fragments", "*Prolonged labor", "*Infection",
   ("Breastfeeding", "Breastfeeding enhances involution.", None), ("Early ambulation", "Early ambulation enhances involution.", None)],
  "Involution is enhanced by an uncomplicated birth, early ambulation, complete expulsion of products of conception and breastfeeding. It is inhibited by prolonged labor, anesthesia, difficult birth, grandmultiparity, a full bladder, incomplete placental expulsion and infection. (Postpartum Care slides)")

Q("o1", "mc", "A client has a second-degree laceration. Which perineal care is correct in the first 24 hours?",
  ["*Ice packs to the perineum",
   ("Heat packs only", "Ice first 24 hours, heat after.", None),
   ("No pain medication so healing can be assessed", "Ibuprofen is usually enough for minor lacerations.", None),
   ("An enema for comfort", "Avoid enemas and suppositories with a 4th-degree laceration; they don't comfort a 2nd.", None)],
  "Perineal care: ice packs the first 24 hours, heat after; Tucks pads, Dermoplast spray, ibuprofen for minor lacerations and cramping, oxycodone for 3rd and 4th degree; sitz baths for soreness. A 2nd-degree laceration extends through the perineal muscles. (Postpartum Care slides)")

Q("o2", "mc", "Practice: the provider measures 250 mL in the under-buttocks drape, and the items on the scale weigh 1,183 g at 1 hour postpartum. What principle does the nurse use to find the QBL?",
  ["*1 g of weighed blood-soaked items equals 1 mL, after subtracting the dry weight of the items",
   ("Estimate visually from the pad size", "Visual EBL is less accurate; QBL weighs items.", None),
   ("Count each pad as 100 mL", "QBL weighs items; pads are not counted at a set amount.", None),
   ("Use only the drape measurement", "QBL adds the drape plus the weighed items.", None)],
  "Quantification of blood loss is the most objective method: the provider measures the under-buttocks drape, and the nurse weighs pads, clots and blood-soaked items, where 1 g = 1 mL, after knowing the dry weight of each item. AWHONN recommends quantifying at every delivery. (Postpartum Care slides)")

Q("o2", "mc", "Which postpartum lab change indicates hemorrhage?",
  ["*A hematocrit drop of 10% or more from pre-delivery",
   ("A hematocrit drop of 2%", "A small drop is expected.", None),
   ("A WBC of 18,000", "WBCs may rise without infection postpartum.", None),
   ("A rise in hematocrit", "Hemorrhage lowers hematocrit.", None)],
  "Compare admission and postpartum H&H: a 6-8% hematocrit drop is significant blood loss and a 10% drop is postpartum hemorrhage. At RRMC, PPH is anything over 1,000 mL for vaginal or cesarean birth; typical loss is 200-500 mL vaginal. (Postpartum Care slides)")

Q("o2", "mc", "A client's fundus is boggy and she is bleeding heavily 1 hour after birth. What is the most likely cause?",
  ["*Uterine atony",
   ("Retained fragments causing late PPH", "Late PPH happens after 24 hours.", None),
   ("Endometritis", "Endometritis causes fever and foul lochia.", None),
   ("Thrombophlebitis", "Thrombophlebitis causes leg pain and swelling.", None)],
  "Causes of early PPH (first 24 hours) are uterine atony, lacerations, retained placental fragments and previa or accreta; late PPH (24 hours to 1-2 weeks) is retained fragments. Risks include grandmultiparity, overdistension, induction, prolonged labor, operative delivery and magnesium or tocolytics. (Postpartum Care slides)")

Q("o2", "mc", "A client who had an epidural has not voided in 6 hours and her fundus is deviated. Why is this a concern?",
  ["*Urinary retention impedes involution and can lead to hemorrhage",
   ("It shows normal diuresis", "Retention is not diuresis.", None),
   ("It causes hypertension", "Retention is linked to infection and hemorrhage.", None),
   ("It means the epidural is still working well", "Retention after an epidural needs action.", None)],
  "Urinary retention after an epidural, Pitocin or edema increases infection and impedes involution, leading to hemorrhage. Expect at least 300 mL per void at least every 4-6 hours; check for distension, encourage voiding and catheterize if unable. (Postpartum Care slides)")

Q("o3", "mc", "A client on postpartum day 3 has a high fever, chills, tachycardia, foul-smelling lochia and abdominal tenderness. What does the nurse suspect?",
  ["*Endometritis",
   ("Postpartum blues", "Blues are a mood change.", None),
   ("Thrombophlebitis", "Thrombophlebitis causes leg pain and swelling.", None),
   ("Normal involution", "Fever and foul lochia are abnormal.", None)],
  "Endometritis is invasion of the endometrium by microbes, most often at the placental site: high fever, tachycardia, chills, foul-smelling lochia and abdominal tenderness. It can spread to peritonitis, treated with IV broad-spectrum antibiotics. (Postpartum Care slides)")

Q("o3", "mc", "A postpartum client suddenly has shortness of breath, chest pain, tachycardia and anxiety. What is the priority concern?",
  ["*Pulmonary embolism",
   ("Postpartum blues", "This is a respiratory emergency.", None),
   ("Endometritis", "Endometritis causes fever and foul lochia.", None),
   ("Mastitis", "Mastitis is a breast infection.", None)],
  "A pulmonary embolism is a clot from a DVT that blocks the lungs: SOB, tachypnea, tachycardia, dyspnea, pleural chest pain, fever, anxiety and possible death. Stabilize and transfer to ICU. Risks include obesity, older age, high parity, varicosities, immobility and operative birth. (Postpartum Care slides)")

Q("o4", "sata", "Which findings in a new mother suggest postpartum depression rather than the blues? Select all that apply.",
  ["*Lack of pleasure in daily activities", "*Feeling worthless", "*Being unable to care for herself or the infant", "*Symptoms appearing months after birth",
   ("Crying spells on day 3 that resolve in 2 days", "This is the blues.", "calls the blues depression")],
  "Postpartum depression is a major depressive disorder affecting about 11% of mothers, anytime in the first year: lack of pleasure, insomnia or hypersomnia, worthlessness, fatigue, and inability to care for self or infant; it requires intervention. Blues start around day 3 and last 2-3 days. (Postpartum Care slides)")

Q("o4", "mc", "A mother avoids looking at her infant, refuses to name him and says she is disappointed with his sex. What should the nurse do?",
  ["*Encourage skin-to-skin and eye contact and role model interaction with the infant",
   ("Document normal adjustment", "These are malattachment behaviors.", None),
   ("Take the infant to the nursery", "Separation interferes with bonding.", None),
   ("Tell her she will bond later on her own", "Malattachment needs intervention.", None)],
  "Postnatal malattachment behaviors include negative comments, disappointment with the infant's sex, and failure to look at, touch, name or respond to the infant. Interventions: time with the infant, early and frequent skin-to-skin and eye contact, and role modeling. (Postpartum Care slides)")

Q("o4", "mc", "A client 12 hours after birth is passive, depends on others and keeps talking about her delivery. Which phase is she in?",
  ["*Taking-in",
   ("Taking-hold", "Taking-hold focuses on the infant and her performance as a mother.", None),
   ("Letting-go", "Letting-go is incorporating the infant into her life with returning independence.", None),
   ("Postpartum psychosis", "This is a normal phase.", None)],
  "Rubin's phases: taking-in (about 24-48 hours) is dependent and passive and wants to talk about the delivery; taking-hold focuses on the infant and her mothering performance; letting-go incorporates the infant into her life as independence returns. (Postpartum Care slides)")

Q("o5", "mc", "An Rh-negative mother delivers an Rh-positive infant. When should RhoGAM be given?",
  ["*Within 72 hours of delivery",
   ("Only at 28 weeks of the next pregnancy", "It is given at 28 weeks AND within 72 hours of delivery.", None),
   ("Within 7 days", "The window is 72 hours.", None),
   ("Only if the infant is Rh negative", "It is given when the infant is Rh positive.", None)],
  "RhoGAM prevents Rh isoimmunization in Rh-negative mothers exposed to Rh-positive cells. It is given at 28 weeks, after invasive procedures or bleeding, and within 72 hours of delivery if the baby is Rh positive. Follow blood-product protocol; at RRMC MMR is not given if RhoGAM was given. (Postpartum Care slides)")

Q("o5", "sata", "Which danger signs should a postpartum client report after discharge? Select all that apply.",
  ["*Temperature over 100.4 F", "*Return of bright red bleeding or clots", "*A painful, red, warm, swollen leg", "*Severe headache or blurred vision",
   "*Thoughts of harming herself or the infant", ("Night sweats in the first week", "Diaphoresis is common the first week as extra fluid leaves.", None)],
  "Postpartum danger signs: temperature over 100.4 F, return of bright red bleeding or clots, foul vaginal discharge, a painful red warm swollen leg, burning or inability to urinate, severe headache or blurred vision, and severe mood swings or thoughts of harming self or infant. (Postpartum Care slides)")

Q("o5", "mc", "A breastfeeding client is starting Depo-Provera. Which teaching is accurate?",
  ["*It is an injection every 3 months, and long-term use can cause bone loss.",
   ("It contains estrogen.", "Depo-Provera is a progestin with no estrogen.", None),
   ("It is taken by mouth daily.", "It is a single injection every 3 months.", None),
   ("It cannot be used while breastfeeding.", "The slide asks about lactation safety; as a progestin-only method it is used in breastfeeding.", None)],
  "Depo-Provera (DMPA) 150 mg IM is a long-acting progestin with no estrogen, given every 3 months to suppress ovulation; it suits clients who struggle with adherence. Prolonged use risks bone loss, and a 104 mg SQ dose reduces that risk. (Postpartum Care slides)")

Q("o3", "tf", "A postpartum client has a WBC of 16,000 on day 1 with no other signs of infection. This can be a normal finding.",
  (True, "Non-pathological leukocytosis from labor and birth is common.", None),
  "Non-pathological leukocytosis from labor and birth is common in the early postpartum period, and WBCs may rise without infection. (Postpartum Care slides)")

Q("o3", "tf", "A client asks about thrombophlebitis treatment. Massaging the painful calf helps the clot dissolve.",
  (False, "Treatment is anticoagulants, warm soaks, elevation and rest; the calf is not massaged.", None),
  "Thrombophlebitis or DVT causes leg pain, swelling and shiny blanched skin; treatment is anticoagulants, warm soaks, elevating the limb and rest. True version: treat with anticoagulants, warm soaks and elevation. (Postpartum Care slides)", kw="Massaging")

# ===================== 1.4 MATERNAL & NEWBORN NUTRITION =====================
Q("t1", "mc", "You realize a newly pregnant patient needs more teaching about her diet when she states-",
  ["*There is a lot of iron in wood ash.",
   ("Because my BMI is 38%, I should only gain 12lbs", "An obese client gains 11-20 lb, so 12 lb fits.", None),
   ("I have always had anemia; I should take 2 prenatal vitamins to compensate.", "The answer key marks only the wood ash statement as needing teaching.", None),
   ("My mother told me nutri-sweet is safe, but I told her I would not be eating any artificial sweeteners just in case.", "Avoiding artificial sweeteners is reasonable; their safety is not established.", None)],
  "Eating wood ash is pica, which risks inadequate nutrition, iron deficiency anemia, constipation and lead poisoning; assess honestly and without judgment. Obese clients gain 11-20 lb and artificial sweetener safety is not established. (slide practice question)", lp=True)

Q("t1", "mc", "A client with a normal BMI asks how much weight to gain in pregnancy. What is the recommended total?",
  ["*25-35 lb",
   ("11-20 lb", "11-20 lb is for obese clients.", None),
   ("15-25 lb", "15-25 lb is for overweight clients.", None),
   ("40-50 lb", "This is more than recommended.", None)],
  "Normal BMI: 25-35 lb; underweight or multiples: 28-40; overweight: 15-25; obese: 11-20. Gain is about 0-1 lb a month in the first trimester, then about 1 lb a week in the second and third. (Maternal Nutrition slides)")

Q("t1", "mc", "A pregnant client in her second trimester asks how many extra calories she needs. What is the best answer?",
  ["*About 340-452 extra calories a day",
   ("Double her usual calories", "“Eating for two” overstates the need.", "eats for two"),
   ("No extra calories", "Calorie needs rise in the 2nd and 3rd trimesters.", None),
   ("1,000 extra calories a day", "That is more than recommended in pregnancy.", None)],
  "Calorie needs in the 2nd and 3rd trimesters are 340-452 kcal a day above the pre-pregnancy diet, with an extra serving of dairy. Focus on quality over quantity, small frequent meals and 8-10 glasses of fluid a day. (Maternal Nutrition slides)")

Q("t1", "sata", "A pregnant client asks what to avoid. Which should the nurse include? Select all that apply.",
  ["*Caffeine of 200 mg or more a day", "*Deli meats, pate and raw meat (Listeria)", "*Alcohol, drugs and nicotine", "*Fish high in mercury",
   ("Ginger for nausea", "Ginger is the exception to avoiding herbal supplements.", None), ("All fish", "Fish is a good protein source; 8-10 oz a week, avoiding high-mercury fish.", None)],
  "Avoid caffeine of 200 mg or more (LBW, preterm labor, loss), artificial sweeteners, alcohol, drugs and nicotine, most herbal supplements (ginger is an exception), raw and deli meats, lox, pate, raw eggs, shellfish and unwashed vegetables. Eat 8-10 oz of fish a week, avoiding high-mercury fish. (Maternal Nutrition slides)")

Q("t1", "mc", "A vegan client is pregnant. Which supplements should the nurse anticipate?",
  ["*Vitamin B12, calcium, vitamin D, zinc and iron",
   ("Vitamin C only", "Vegans need B12, calcium, vitamin D, zinc and iron.", None),
   ("No supplements if she eats well", "Vegans need specific supplements.", None),
   ("Extra vitamin A", "Not on the vegan supplement list.", None)],
  "Vegetarians and vegans need supplements for vitamin B12, calcium, vitamin D, zinc and iron, and complete proteins from unrefined grains, legumes, nuts, vegetables and fruits. (Maternal Nutrition slides)")

Q("t1", "mc", "A lactating mother asks how many extra calories she needs. What does the nurse teach?",
  ["*500 to 1,000 calories above her pre-pregnancy diet",
   ("No extra calories", "Lactation increases calorie needs.", None),
   ("300 fewer calories", "Reducing by 300 kcal is for bottle-feeding mothers returning to pre-pregnancy intake.", None),
   ("2,000 extra calories", "This is more than recommended.", None)],
  "During lactation needs are 500 to 1,000 calories above the pre-pregnancy diet, with fat stores supplying some. Bottle-feeding mothers reduce by 300 kcal a day until back to pre-pregnancy levels. Protein needs rise for healing, and fluids are 2-3 liters a day. (Maternal Nutrition slides)")

Q("t2", "mc", "A newborn weighed 2,856 g at birth and 2,790 g at 2 days. What is the percent weight loss? Round to one decimal.",
  ["*2.3",
   ("66", "66 is the grams lost, not the percent.", None),
   ("23", "A decimal error: 66 / 2856 = 0.023 = 2.3%.", None),
   ("0.023", "Multiply by 100 to get a percent.", None)],
  "Setup: birth weight 2,856 g minus current 2,790 g = 66 g lost; 66 / 2,856 = 0.023; x 100 = 2.3%. Up to 10% loss is normal; 10% of 2,856 g is 285.6 g. (Newborn Nutrition slides)", False, None, None,
  {"answer": 2.3, "unit": "%", "setup": "2856 - 2790 = 66 g; 66 / 2856 x 100 = 2.3%.", "wrong": {"66": "66 is grams lost.", "23": "Decimal error.", "0.023": "Multiply by 100."}})

Q("t2", "mc", "A 7-lb newborn is formula-fed. Using 50 kcal/lb/day and 20 kcal/oz formula, how many ounces does the infant need per day? Round to one decimal.",
  ["*17.5",
   ("350", "350 is the calories per day; divide by 20 kcal/oz.", None),
   ("2.5", "2.5 oz is about one feeding, not the daily total.", None),
   ("35", "This divides by 10 instead of 20.", None)],
  "Setup: 50 kcal x 7 lb = 350 kcal/day; 350 / 20 kcal/oz = 17.5 oz/day, given as 6-8 feedings of 2-3 oz. Standard formula is 20 kcal/oz, about the same as breast milk. (Newborn Nutrition slides)", False, None, None,
  {"answer": 17.5, "unit": "oz", "setup": "50 x 7 = 350 kcal; 350 / 20 = 17.5 oz.", "wrong": {"350": "350 is kcal per day.", "35": "Divided by 10, not 20."}})

Q("t2", "mc", "A newborn's heel-stick glucose is 36 mg/dL. What is the first action under the hypoglycemia protocol?",
  ["*Breastfeed or give formula, then recheck in 30 minutes",
   ("Start an IV right away", "IV therapy is for glucose that stays under 40 after feeding.", None),
   ("Recheck in 4 hours", "Recheck in 30 minutes.", None),
   ("Give sterile water", "Feed breast milk or formula.", None)],
  "Hypoglycemia protocol: check the initial glucose by heel stick; if under 40 mg/dL, breastfeed or give formula and repeat in 30 minutes. If over 40, feed every 2-3 hours and continue pre-feeding checks x 3; if it stays under 40, report to the provider for possible IV therapy. (Newborn Nutrition slides)")

Q("t2", "sata", "A parent asks how to tell if a breastfed newborn is getting enough. Which signs should the nurse teach? Select all that apply.",
  ["*Sleeps between feedings", "*Loses no more than 10% of birth weight", "*Regains birth weight by 2 weeks", "*Progresses to 5-8 voids a day by the end of week 1",
   ("Has 1-2 stools a day like a formula-fed baby", "Breastfed babies have 6-10 stools a day early on.", None)],
  "Signs of enough intake: sleeps between feedings, loses no more than 10% of birth weight, regains it by 2 weeks, good skin turgor, 5-8 voids a day by the end of the first week, and stools 6-10 a day if breastfed (1-2 if formula). Feed on demand 8-12 times in 24 hours. (Newborn Nutrition slides)")

Q("t2", "mc", "A parent plans to give whole cow's milk at 6 months. What should the nurse teach?",
  ["*No whole cow's milk in the first 12 months because its proteins are poorly digested",
   ("Whole milk is fine after 4 months", "Wait until after 12 months.", None),
   ("Mix cow's milk with honey to help digestion", "No honey or corn syrup in the first year.", None),
   ("Homemade formula is a safe substitute", "No homemade formula.", None)],
  "AAP: breastfeed at least the first year; no whole cow's milk in the first 12 months because it is high in poorly digested proteins; no corn syrup, homemade formula or honey. (Newborn Nutrition slides)")

Q("t2", "mc", "Which formula-feeding teaching is correct?",
  ["*Hold the baby to feed, burp every half ounce and keep upright 20-30 minutes after",
   ("Prop the bottle so the baby can feed alone", "Hold, don't prop.", None),
   ("Reuse hospital bottles and nipples", "Bottles and nipples are one-time use in the hospital.", None),
   ("Mix formula stronger for faster growth", "Follow label mixing directions.", None)],
  "Formula feeding is an attachment opportunity: hold, don't prop, talk to the baby, burp every half ounce, hold upright 20-30 minutes. Bottles and nipples are single-use in the hospital; follow label mixing directions with clean bottles. (Newborn Nutrition slides)")

# ===================== 2.5 BREASTFEEDING =====================
Q("b1", "tf", "Prolactin isn't released in mothers who do not breastfeed.",
  (False, "Prolactin rises in the first 2 weeks and then declines rapidly if the mother does not breastfeed.", "thinks prolactin needs breastfeeding to start"),
  "Prolactin comes from the anterior pituitary after the third stage of labor and drives milk production; levels rise the first 2 weeks and decline rapidly to pre-pregnant levels if not breastfeeding. True version: prolactin is released, then falls without breastfeeding. (slide practice question)", lp=True)

Q("b2", "tf", "Bring the infant straight onto the nipple regardless of what position you are in.",
  (True, "The infant is brought straight to the breast at a natural lie; the breast is never brought to the baby.", None),
  "When latching, the infant's nose aims for the nipple, the chin is against the breast, and the infant is brought to the breast at a natural lie, never the breast to the baby. (slide practice question)", lp=True)

Q("b3", "tf", "Empty the breasts with a pump after each feed to reduce engorgement.",
  (False, "Pumping stimulates more milk; hand express only to soften.", "pumps to relieve engorgement"),
  "For engorgement in breastfeeding mothers: frequent feeds every 2-3 hours, empty one side each feed, hand express to soften, but do not empty with a pump, which stimulates more supply. True version: don't pump to empty; feed often and hand express to soften. (slide practice question)", lp=True)

Q("b3", "tf", "Nursing mothers should be advised to give up foods they like which contain spices.",
  (False, "Mothers are not told to give up spicy foods.", None),
  "Lactation cautions cover alcohol, drugs, tobacco and caffeine, not spicy foods. True version: nursing mothers don't need to give up spicy foods. (slide practice question)", lp=True)

Q("b1", "tf", "A nurse is teaching about lactation hormones. Oxytocin from the posterior pituitary causes the let-down reflex.",
  (True, "Oxytocin causes milk ejection; prolactin causes production.", None),
  "Prolactin from the anterior pituitary drives milk production; oxytocin from the posterior pituitary causes milk ejection (let-down). Suckling and the mother's emotional response release both; stress and anxiety can diminish let-down. (Breastfeeding slides)")

Q("b1", "tf", "A mother asks about breastfeeding benefits. Breastfeeding promotes uterine involution through oxytocin.",
  (True, "Oxytocin released with breastfeeding contracts the uterus.", None),
  "Maternal advantages of breastfeeding include uterine involution from oxytocin, postpartum weight loss, bonding, protection against ovarian and breast cancer, cost savings, and delayed menses and fertility. (Breastfeeding slides)")

Q("b2", "mc", "How often should the infant be put to breast?",
  ["*Ad lib, about every 2-3 hours",
   ("Every 6 hours", "Too infrequent; feed every 2-3 hours.", None),
   ("Only when the breasts feel full", "Feed on demand, 8-12 times a day.", None),
   ("Every 4 hours on a strict schedule", "Feeding is ad lib, every 2-3 hours.", None)],
  "Infants are put to breast ad lib, every 2-3 hours, at least 8 times a day. Frequent feeding stimulates milk production and gives the infant practice at the breast. (slide practice question)", lp=True)

Q("b3", "sata", "It is time for a baby who is in the drowsy behavioral state to breastfeed. Which of the following techniques should the mother use to arouse the baby? Select All That Apply:",
  ["*Hand express milk onto the baby's lips", "*Talk with the baby while making eye contact", "*Remove the baby's shirt and/or change the baby's diaper",
   ("Swaddle or tightly bundle the baby", "Swaddling keeps a baby sleepy; undress the baby instead.", None),
   ("Play pat-a-cake with the baby", "The answer key does not include play as an arousal technique.", None)],
  "For a sleepy infant: skin-to-skin, wake every 2-3 hours, at least 8 feedings a day, undress down to the diaper, rub and roll, express milk onto the lips and talk with eye contact. (slide practice question)", lp=True)

Q("b3", "mc", "A breastfeeding baby is born with a tight frenulum. Which of the following is an important assessment for the nurse to make?",
  ["*Presence of maternal nipple damage.",
   ("Integrity of the baby's uvula.", "The uvula is not affected by a tight frenulum.", None),
   ("Presence of neonatal tongue injury.", "The concern is the mother's nipples from a poor latch.", None),
   ("The baby's breathing pattern.", "A tight frenulum affects latch, not breathing.", None)],
  "A tight frenulum (tongue tie) causes a poor latch, which damages the mother's nipples. Nipple tenderness is usually from improper latch, poor care or anatomy, and the infant should be assessed for lip or tongue tie. (slide practice question)", lp=True)

Q("b3", "sata", "A mother is told that she should bottle feed her child for medical reasons. Which of the following maternal disease states are consistent with the recommendation? Select All That Apply:",
  ["*Untreated, active tuberculosis (TB)", "*Human immunodeficiency virus positive with a viral load of 150,000.",
   ("Hepatitis B surface antigen positive", "HBsAg is not on the list of breastfeeding contraindications.", None),
   ("Chorioamnionitis", "Chorioamnionitis is not a reason to bottle feed.", None),
   ("Mastitis", "Mastitis is treated with effective breastfeeding.", "stops breastfeeding for mastitis")],
  "Breastfeeding cautions include HIV depending on viral load, a herpes lesion on the nipple, untreated active TB and illicit drug use. Mastitis is treated with antibiotics, warm compresses and effective breastfeeding. (slide practice question)", lp=True)

Q("b2", "mc", "A nurse has brought a two-hour old infant to its mother from the nursery. The nurse is going to assist the mother with the first breastfeeding experience. Which of the following actions should the nurse perform first?",
  ["*Compare mother's and baby's identification bands.",
   ("Help the mother into a comfortable position.", "Comfort matters, but identification comes first for safety.", None),
   ("Teach the mother about a proper breast latch.", "Teaching follows identification.", None),
   ("Tickle the baby's lips with the mother's nipple.", "Latching follows identification.", None)],
  "Safety first: whenever an infant is brought to a mother, the nurse compares the mother's and baby's ID bands. Then the nurse positions the mother and helps the infant latch. (slide practice question)", lp=True, kw="first")

Q("t2", "mc", "A four-day old breastfeeding neonate whose birth weight was 5lbs 9oz (2678g) has lost 100g since the cesarean birth. Which of the following actions should the nurse take?",
  ["*Nothing because this is an acceptable finding.",
   ("Advise the mother to supplement feedings with formula.", "A 3.7% loss is within the 10% limit; supplementing is not needed.", None),
   ("Notify the primary healthcare provider of the excessive weight loss.", "100 / 2678 = 3.7%, not excessive.", "calls normal newborn weight loss excessive"),
   ("Give the baby dextrose water between breast feedings.", "Dextrose water is not given.", None)],
  "100 g / 2,678 g = 3.7%, well under the 10% loss that is normal. Up to 10% of birth weight can be lost and should be regained by 2 weeks. (slide practice question)", lp=True)

Q("b2", "sata", "A nurse is assessing a breastfeeding latch. Which findings show a good latch? Select all that apply.",
  ["*The baby's mouth is wide open with the tongue over the lower gum", "*The latch is asymmetrical", "*The chin is against the breast", "*The mother reports no sharp pain",
   ("Only the nipple is in the baby's mouth", "A nipple-only latch is not a good latch and causes soreness.", None)],
  "A good latch: nose aimed at the nipple, chin against the breast, mouth wide open while rooting, tongue over the lower gum line, asymmetrical latch, and no sharp pain for the mother. The LATCH score rates Latch, Audible swallowing, Type of nipple, Comfort and Hold, 0-2 each. (Breastfeeding slides)")

Q("b2", "mc", "A mother had a cesarean birth. Which breastfeeding position should the nurse suggest?",
  ["*Football hold",
   ("Cradle hold with the baby across the incision", "The football hold keeps the baby off the incision.", None),
   ("Lying prone", "Not recommended after a cesarean.", None),
   ("Standing", "Not practical after surgery.", None)],
  "After a cesarean: reassure, encourage mobility and self-care, use the football hold, encourage night feedings and frequent rest. Positions include cradle, cross-cradle, football, side-lying and laid-back: whatever works. (Breastfeeding slides)")

Q("b2", "mc", "A breastfeeding mother asks when she can give her baby a pacifier. What is the best answer?",
  ["*“Avoid bottles and pacifiers for the first 4 weeks to prevent nipple confusion.”",
   ("“A pacifier from birth will help breastfeeding.”", "Early pacifiers can cause nipple confusion.", None),
   ("“After 1 week.”", "The slides say the first 4 weeks.", None),
   ("“Pacifiers never affect breastfeeding.”", "They can cause nipple confusion early on.", None)],
  "To prevent nipple confusion, avoid bottles and pacifiers the first 4 weeks; use a supplemental nursing system if fluids are medically necessary, and feed every 2-3 hours. The lactation consultant is the first step for nursing issues. (Breastfeeding slides)")

Q("b3", "mc", "A breastfeeding mother at 3 weeks has fever, chills and a red, warm, painful area on the outer breast. What should the nurse teach?",
  ["*Take the antibiotics, use warm compresses and keep breastfeeding effectively",
   ("Stop breastfeeding until the infection clears", "Effective breastfeeding is part of treatment.", "stops breastfeeding for mastitis"),
   ("Apply ice and bind the breasts", "Binding is for non-breastfeeding engorgement.", None),
   ("This is normal engorgement", "Fever with a localized red area at 3 weeks is mastitis.", None)],
  "Mastitis is a breast infection associated with lactation, often in primiparas, around 2-8 weeks postpartum: flu-like symptoms with localized redness, warmth and swelling, often in the outer lobes. Treatment: pain relief, antibiotics, warm compresses and effective breastfeeding. (Breastfeeding slides)")

Q("b3", "mc", "A breastfeeding mother asks about drinking alcohol. Which statement is accurate?",
  ["*Blood alcohol equals breast milk alcohol, and one serving clears in 1-3 hours.",
   ("Pumping and dumping removes alcohol faster.", "Pumping does not reduce alcohol in milk.", None),
   ("Any alcohol requires stopping breastfeeding.", "An occasional glass is OK.", None),
   ("Routine heavy drinking increases milk supply.", "Heavy drinking reduces supply and impairs infant motor development.", None)],
  "Blood alcohol equals breast milk alcohol; one serving passes in 1-3 hours, and an occasional glass is OK. Pumping won't reduce alcohol in milk; excessive routine drinking reduces supply and impairs infant motor development. LactMed is the best medication resource. (Breastfeeding slides)")

# ===================== 2.6 PREGNANCY RESPONSES =====================
Q("g1", "sata", "(Select all that apply) Prepared childbirth:",
  ["*encourages informed choices in health care", "*feels more in control by using techniques for coping with labor", "*empowers women to allow “inner wisdom” to guide them through birth",
   ("is totally pain-free", "Prepared childbirth is not pain-free.", None),
   ("is easier than using medications", "It is not described as easier than medication.", None)],
  "Prenatal childbirth education aims for informed decisions, role transition and coping techniques (relaxation, breathing, effleurage). Prepared childbirth helps a woman feel in control and make informed choices; it is not pain-free. (slide practice question)", lp=True)

Q("g1", "mc", "An expectant father has nausea and weight gain during his partner's pregnancy. What does the nurse recognize?",
  ["*Couvade, a father's observance of the transition to fatherhood",
   ("A sign he will not bond with the baby", "Fathers tend to be more involved in preparing for fatherhood.", None),
   ("A medical emergency", "Couvade is a recognized response.", None),
   ("Postpartum depression", "This is during pregnancy.", None)],
  "Couvade is the male observance of rituals signifying the transition to fatherhood. Fathers react in varying ways and benefit from being at labor: less alienation, more sense of importance, support for the partner and bonding. (Pregnancy Responses slides)")

Q("g2", "mc", "A client at 32 weeks becomes dizzy lying flat for an ultrasound. What should the nurse do?",
  ["*Turn her to her left side",
   ("Raise her legs", "The uterus is compressing the vena cava; turn her.", None),
   ("Give oxygen first", "Repositioning relieves the cause.", None),
   ("Have her sit upright and hold her breath", "Turning to the left side is the intervention.", None)],
  "Supine hypotensive syndrome: the gravid uterus compresses the vena cava, reducing blood return and causing maternal hypotension. The left lateral position relieves it. (Pregnancy Responses slides)")

Q("g2", "mc", "A pregnant client's hematocrit is 34%. How does the nurse interpret this?",
  ["*Anemia, because a hematocrit under 35% is anemia in pregnancy",
   ("Normal physiologic anemia", "Hemodilution lowers H&H, but under 35% is anemia.", None),
   ("Polycythemia", "Polycythemia is too many red cells.", None),
   ("Dehydration", "Dehydration raises hematocrit.", None)],
  "Blood volume rises 40-45% and RBC volume 30%, causing physiologic anemia (hemodilution). A hematocrit under 35% is anemia. WBCs rise (15k; 20-25k in labor and postpartum) and clotting factors rise (hypercoagulation). (Pregnancy Responses slides)")

Q("g2", "sata", "Which findings are expected physiologic changes of pregnancy? Select all that apply.",
  ["*Heart rate up 15-20 bpm", "*Nasal congestion and nosebleeds", "*Glycosuria", "*Gum hyperplasia and constipation",
   ("Proteinuria", "Proteinuria is abnormal in pregnancy.", None), ("A blood volume decrease", "Blood volume rises 40-45%.", None)],
  "Expected: HR up 15-20, blood volume up 40-45%, BP slightly down at mid-pregnancy, tidal volume up, nasal congestion and epistaxis, physiologic hydronephrosis, glycosuria may occur, gum hyperplasia, constipation, pyrosis and hemorrhoids. Proteinuria is abnormal. (Pregnancy Responses slides)")

Q("g2", "mc", "A client at 36 weeks has intense itching of her hands and feet and yellowing skin. What does the nurse suspect?",
  ["*Intrahepatic cholestasis of pregnancy",
   ("Normal striae", "Striae are stretch marks.", None),
   ("Melasma", "Melasma is facial darkening.", None),
   ("Hyperemesis", "Hyperemesis is severe vomiting in early pregnancy.", None)],
  "Intrahepatic cholestasis of pregnancy causes pruritus, especially of the hands and feet, yellowing skin, and nausea and vomiting. It raises the risk of preterm labor, stillbirth and meconium, and delivery at 37 weeks is recommended. (Pregnancy Responses slides)")

Q("g3", "mc", "A client asks which hormone keeps the corpus luteum active in early pregnancy. What is the answer?",
  ["*hCG",
   ("hPL", "hPL opposes insulin to supply glucose for fetal growth.", None),
   ("Relaxin", "Relaxin softens the cervix and joints.", None),
   ("Oxytocin", "Oxytocin causes contractions and let-down.", None)],
  "hCG, made by the trophoblast and chorionic villi, stimulates the corpus luteum to keep producing estrogen and progesterone until the placenta takes over; it is the basis of pregnancy tests. (Pregnancy Responses slides; Fetal Development slides)")

Q("g3", "mc", "A nurse palpates fetal rebound during a vaginal exam (ballottement). How is this classified?",
  ["*A probable sign of pregnancy",
   ("A positive sign of pregnancy", "Positive signs are fetal heartbeat, outline on ultrasound, or movement felt by the examiner.", "thinks probable signs are positive"),
   ("A presumptive sign of pregnancy", "Presumptive signs are reported by the woman.", None),
   ("Not a sign of pregnancy", "Ballottement is a probable sign.", None)],
  "Presumptive signs are reported by the woman (amenorrhea, nausea, quickening). Probable signs are observed by professionals but not diagnostic: Hegar's, Goodell's, Chadwick's, Braxton Hicks, ballottement, hCG tests. Positive signs: fetal heartbeat, outline on ultrasound, movement felt by the examiner. (Pregnancy Responses slides)")

Q("g3", "mc", "A client asks why her joints feel loose in pregnancy. Which hormone explains this?",
  ["*Relaxin",
   ("Prolactin", "Prolactin drives milk production.", None),
   ("hCG", "hCG maintains the corpus luteum.", None),
   ("Insulin", "Insulin regulates glucose.", None)],
  "Relaxin, from the corpus luteum and placenta, softens the cervix and the collagen in joints and diminishes contractions; with progesterone it causes the waddle gait. (Pregnancy Responses slides)")

# ===================== 2.7 FETAL DEVELOPMENT =====================
Q("d1", "mc", "A client asks where fertilization takes place. What is the answer?",
  ["*The outer third of the fallopian tube (ampulla)",
   ("The uterus", "Implantation, not fertilization, occurs in the uterus.", None),
   ("The ovary", "The ovum leaves the ovary before fertilization.", None),
   ("The cervix", "Fertilization is in the tube.", None)],
  "Fertilization occurs in the outer third of the fallopian tube (ampulla), producing a zygote with 46 chromosomes. It migrates to the uterus in about 3-4 days and implants between days 5 and 10. (Fetal Development slides)")

Q("d1", "mc", "Which germ layer forms the skin, hair, nails and nerves?",
  ["*Ectoderm",
   ("Mesoderm", "Mesoderm forms muscles, bones, circulation and urogenital systems.", None),
   ("Endoderm", "Endoderm lines the respiratory, digestive, urinary and vaginal tracts.", None),
   ("Trophoblast", "The trophoblast forms the placenta.", None)],
  "Around day 14 three germ layers form: ectoderm (skin, hair, eyes, ears, teeth, nails, nerves), mesoderm (musculoskeletal, connective tissue, circulatory, lymphatic, urogenital) and endoderm (linings of respiratory, digestive, urinary and vaginal tracts). (Fetal Development slides)")

Q("d1", "mc", "Which twins are always the same sex?",
  ["*Monozygotic (identical)",
   ("Dizygotic (fraternal)", "Fraternal twins come from two eggs and can differ.", None),
   ("All twins", "Fraternal twins can be different sexes.", None),
   ("Neither", "Identical twins are always the same sex.", None)],
  "Fraternal twins are dizygotic and identical twins are monozygotic; monozygotic twins are always the same sex. Mono-mono twins are high risk. (Fetal Development slides)")

Q("d2", "sata", "Which are functions of the placenta? Select all that apply.",
  ["*Oxygen and carbon dioxide exchange", "*Transport of nutrients", "*Removal of waste", "*Hormone production",
   ("Making amniotic fluid surfactant", "Surfactant comes from fetal lungs.", None)],
  "Placental functions: fetal respiration (O2 and CO2 exchange), nutrition, excretion of waste, storage (carbohydrates, protein, calcium, iron) and endocrine (hormones). It begins developing in the third week, usually in the upper posterior uterus. (Fetal Development slides)")

Q("d2", "mc", "A nurse inspects the umbilical cord. How many vessels are normal?",
  ["*One vein and two arteries",
   ("Two veins and one artery", "This reverses them.", "reverses the umbilical vein and arteries"),
   ("One vein and one artery", "There are two arteries.", None),
   ("Two veins and two arteries", "There is one vein.", None)],
  "The umbilical cord, cushioned by Wharton's jelly, has 1 vein (carrying oxygen) and 2 arteries (carrying CO2): AVA. The amnion is the inner membrane holding amniotic fluid. (Fetal Development slides)")

Q("d3", "mc", "When is a fetus traditionally considered viable?",
  ["*At 24 weeks or more than 500 g",
   ("At 20 weeks", "20 weeks separates abortion from birth in para counting.", None),
   ("At 28 weeks", "Viability is traditionally 24 weeks.", None),
   ("At 37 weeks", "37 weeks is term.", None)],
  "Viability is traditionally 24 weeks or more than 500 g, when surfactant appears and fetal breathing movements begin, though advances make it more subjective. An L/S ratio over 2:1 by 38 weeks shows lung maturity. (Fetal Development slides)")

Q("d3", "mc", "At 20 weeks, where does the nurse expect the fundus?",
  ["*At the umbilicus",
   ("At the symphysis pubis", "This is about 12 weeks.", None),
   ("At the xiphoid process", "This is near term.", None),
   ("Not yet palpable", "The fundus is palpable well before 20 weeks.", None)],
  "At 20 weeks the uterine fundus is at the umbilicus; lanugo, vernix and quickening appear in the first half of the fetal stage. Sucking, swallowing and movements begin at 13-16 weeks. (Fetal Development slides)")

Q("d3", "mc", "When can a fetal heartbeat first be heard with an electronic Doppler?",
  ["*8-12 weeks",
   ("4 weeks", "The heart beats by 4 weeks but is not heard by Doppler.", None),
   ("16-20 weeks", "16-20 weeks is for a conventional fetoscope.", None),
   ("28 weeks", "It is heard much earlier.", None)],
  "The heart beats by 4 weeks, is visible on ultrasound at 6 weeks, is audible with an electronic fetoscope or Doppler at 8-12 weeks, and with a conventional fetoscope at 16-20 weeks. (Fetal Development slides)")

Q("d3", "mc", "Which fetal structure lets blood bypass the liver?",
  ["*Ductus venosus",
   ("Ductus arteriosus", "The ductus arteriosus bypasses the lungs.", "mixes up the fetal shunts"),
   ("Foramen ovale", "The foramen ovale bypasses the lungs between the atria.", None),
   ("Umbilical artery", "Umbilical arteries return blood to the placenta.", None)],
  "Blood enters the fetus through the umbilical vein and returns through the umbilical arteries. The ductus venosus bypasses the liver; the foramen ovale and ductus arteriosus bypass the lungs. (Fetal Development slides)")

# ===================== 2.8 FETAL MONITORING =====================
Q("e1", "sata", "A woman has just arrived at the labor and delivery suite. Before reporting the patient's arrival to her healthcare practitioner, which of the following assessments should the nurse perform? (SATA)",
  ["*Fetal heart rate", "*Contraction pattern", "*Vital signs",
   ("Urinalysis", "A urinalysis is not needed before reporting arrival.", None),
   ("Biophysical profile", "A BPP is a test ordered later, not an admission assessment.", None)],
  "On arrival the nurse assesses the fetal heart rate, contraction pattern and maternal vital signs before reporting to the provider. EFM assessment covers uterine activity (resting tone, frequency, duration, intensity) and the FHR (baseline, variability, accelerations, decelerations). (slide practice question)", lp=True)

Q("e2", "mc", "A patient is in the second stage of labor. She falls asleep immediately after a contraction. Which of the following actions should the nurse perform at this time?",
  ["*Cover the woman's perineum with a sheet.",
   ("Awaken the woman and remind her to push.", "Resting between contractions is normal; let her rest.", None),
   ("Assess the woman's blood pressure and pulse.", "Sleeping between contractions is not a vital sign concern.", None),
   ("Administer oxygen to the woman via face mask.", "Oxygen is not indicated.", None)],
  "Falling asleep between second-stage contractions is normal; the nurse lets her rest and protects her privacy and warmth by covering the perineum. (slide practice question)", lp=True)

Q("e1", "mc", "The nurse auscultate a fetal heart rate of 150 beats per minute (bpm) on a patient in early labor. Which of the following actions by the nurse is appropriate?",
  ["*Inform the mother that the rate is normal.",
   ("Reassess in five minutes to verity the result.", "150 bpm is normal and needs no immediate recheck.", None),
   ("Immediately report the rate to the healthcare practitioner.", "A normal rate needs no report.", None),
   ("Place the patient on her left side and apply oxygen by face mask.", "Intrauterine resuscitation is not needed for a normal rate.", None)],
  "An FHR of 150 bpm is within the normal range, so the nurse tells the mother the rate is normal. (slide practice question)", lp=True)

Q("e2", "mc", "While evaluating the fetal heart rate (FHR) monitor tracing on a patient in labor, the nurse notes that there are decelerations present. Which of the following assessments must the nurse make at this time?",
  ["*The relationships between the decelerations and the labor contractions.",
   ("The maternal blood pressure.", "BP matters, but decels are classified by their timing with contractions.", None),
   ("The gestational age of the fetus.", "Gestational age does not classify decels.", None),
   ("The placement of the fetal heart rate transducer in relation to the fetal position", "Placement doesn't classify decels.", None)],
  "Decelerations are classified by their relationship to contractions: early (head compression), late (uteroplacental insufficiency) or variable (cord compression), remembered with VEAL CHOP. (slide practice question)", lp=True)

Q("e1", "mc", "A client in labor is being considered for internal monitoring. Which criteria must be met?",
  ["*At least 2 cm dilation, ruptured membranes and a known presenting part",
   ("Intact membranes", "Internal monitoring needs ROM.", None),
   ("Any dilation", "At least 2 cm dilation is needed.", None),
   ("Unknown presenting part", "The presenting part must be known.", None)],
  "Internal monitoring (FSE or IUPC) requires at least 2 cm dilation, ruptured membranes and a known presenting part. It is invasive and carries risks but is more accurate. (Fetal Monitoring slides)")

Q("e2", "mc", "A 35-week fetus has an NST. Which acceleration criterion makes it reactive?",
  ["*15 beats above baseline for 15 seconds",
   ("10 beats for 10 seconds", "10 x 10 applies under 32 weeks.", None),
   ("5 beats for 5 seconds", "This is too small.", None),
   ("25 beats for 25 seconds", "Not the criterion.", None)],
  "Accelerations must be 15 x 15 after 32 weeks and 10 x 10 before 32 weeks. An NST is quick, inexpensive and noninvasive and is classified as reactive or nonreactive; a nonreactive NST needs further testing. (Fetal Monitoring slides)")

Q("e2", "mc", "A tracing shows decelerations that begin after the peak of each contraction. What is the cause?",
  ["*Uteroplacental insufficiency",
   ("Head compression", "Head compression causes early decels.", "confuses early and late decelerations"),
   ("Cord compression", "Cord compression causes variable decels.", None),
   ("Fetal movement", "Movement causes accelerations.", None)],
  "VEAL CHOP: Variable = Cord compression, Early = Head compression, Accelerations = OKAY, Late = Placental insufficiency. Late decels are Category II and recurrent lates with absent variability are Category III. (Fetal Monitoring slides)")

Q("e2", "mc", "A tracing has absent variability with recurrent late decelerations. How is it categorized?",
  ["*Category III",
   ("Category I", "Category I is normal.", None),
   ("Category II", "Isolated late or variable decels are Category II; absent variability with recurrent lates is III.", None),
   ("Normal reactive", "This is abnormal.", None)],
  "Category I is normal; Category II is indeterminate (late or variable decels) and needs surveillance; Category III is abnormal (absent variability with bradycardia or recurrent late or variable decels, or sinusoidal) and needs prompt evaluation, possible O2, position change, stopping stimulation and treating hypotension, and delivery if not corrected. (Fetal Monitoring slides)")

Q("e1", "mc", "A low-risk client asks why the nurse is listening intermittently instead of using continuous monitoring. What is the best answer?",
  ["*“Intermittent auscultation lets you move freely and has lower surgical birth rates with no difference in outcome.”",
   ("“Continuous monitoring is never used in labor.”", "EFM is used for high-risk situations and certain medications.", None),
   ("“Intermittent auscultation is required for high-risk clients.”", "High-risk clients get EFM.", None),
   ("“It is more accurate than EFM.”", "Outcomes are similar; it isn't more accurate.", None)],
  "AWHONN recommends intermittent auscultation for low-risk labor: fewer surgical births, freedom of movement, empowering, no difference in outcome, noninvasive. EFM is chosen for high risk (preeclampsia, GDM, multiples, meconium), epidurals, IV pain meds, induction and Pitocin. (Fetal Monitoring slides)")

# ===================== 2.9 FETO-PELVIC RELATIONSHIPS =====================
Q("f1", "mc", "The nurse is assessing for fetal station during a vaginal examination. Which of the following structures should the nurse palpate?",
  ["*Ischial spines",
   ("Sacral promontory", "The sacral promontory is used for the diagonal conjugate.", None),
   ("Cervix", "The cervix is assessed for dilation and effacement, not station.", None),
   ("Symphysis pubis", "The symphysis is not the station landmark.", None)],
  "The ischial spines are zero station. The presenting part moves from minus (above the spines) to plus (below them); engagement is the BPD at the inlet or the presenting part at 0 station. (slide practice question)", lp=True)

Q("f1", "mc", "During a vaginal examination, the nurse palates fetal buttocks that are in the left posterior position and are 1 cm above the ischial spine. Which of the following is consistent with this assessment?",
  ["*Lsp, -1 station",
   ("LOA, -1 station", "LOA is a vertex (occiput) presentation, not buttocks.", None),
   ("Left mentum posterior (lmp). +1 station", "Mentum is the chin, and +1 is below the spines.", "reverses minus and plus station"),
   ("Left sacral anterior, +1 station", "The buttocks are posterior and above the spines.", "reverses minus and plus station")],
  "Position uses the landmark (occiput, mentum, sacrum or acromion) and its side and direction in the pelvis. Buttocks are the sacrum (S); left posterior is LSP; 1 cm above the spines is -1 station. (slide practice question)", lp=True)

Q("f1", "mc", "A nurse determines that a patient is carrying a fetus in the vertical lie. The nurse's judgment should be questioned if the fetal presenting part is which of the following?",
  ["*scapula",
   ("Sacrum", "A breech (sacrum) presentation is a vertical lie.", None),
   ("Occiput", "A vertex (occiput) presentation is a vertical lie.", None),
   ("Mentum", "A face (mentum) presentation is a vertical lie.", None)],
  "Lie is the relationship of the fetal spine to the mother's spine: longitudinal (vertical) or transverse. A scapula (shoulder) presentation means a transverse lie, so a vertical lie with a scapula presenting is wrong. (slide practice question)", lp=True)

Q("f2", "order", "A nurse is educating a pregnant woman regarding the moves a fetus makes during the birthing process. Please place the following cardinal movements of labor in order:",
  ["Descent", "Internal rotation", "Extension", "External rotation", "Expulsion"],
  "Cardinal movements: engagement, descent, flexion and internal rotation occur concurrently, followed by extension, external rotation and restitution, and expulsion. For the five listed: descent, internal rotation, extension, external rotation, expulsion. (slide practice question)", lp=True)

Q("f2", "mc", "A midwife advises a mother that her obstetric conjugate is of average size. How should the nurse interpret that information for the mother?",
  ["*The anterior to posterior diameter of the pelvis will accommodate a fetus with an average-sized head.",
   ("The fetal head is flexed so that it is of average diameter.", "The obstetric conjugate is a maternal pelvic measurement.", None),
   ("The mother's cervix is of average dilation for the start of labor.", "Conjugates measure the pelvis, not the cervix.", None),
   ("The distance between the mother's physiological retraction ring and the fetal head is of average dimensions.", "This is not the obstetric conjugate.", None)],
  "The obstetric (true) conjugate is an estimated anterior-posterior pelvic diameter; the diagonal conjugate is measurable. An average size means the pelvis can accommodate an average-sized fetal head. Gynecoid and anthropoid pelves are favorable. (slide practice question)", lp=True)

Q("f1", "sata", "Which are the five factors that affect labor progress? Select all that apply.",
  ["*Passenger", "*Passageway", "*Powers", "*Position of the mother", "*Psyche",
   ("Pitocin", "Pitocin is a medication, not one of the five P's.", None)],
  "The five P's: passenger (fetus), passageway (birth canal and pelvis), powers (contractions and abdominal muscles), position of the mother (body mechanics and gravity) and psyche (emotions and response). (Feto-Pelvic slides)")

Q("f2", "mc", "A client in early labor asks what position is best. What should the nurse suggest?",
  ["*Upright positions such as sitting, standing or walking, with frequent changes",
   ("Flat on her back", "Supine is not ideal; upright and frequent changes help.", None),
   ("Staying still in one position", "Frequent position changes help.", None),
   ("Lying prone", "Not a recommended labor position.", None)],
  "Maternal body mechanics facilitate delivery: frequent position changes help, upright positions (sitting, standing, walking) are ideal in early labor, and side-lying, kneeling and squatting (good for pushing) are options. (Feto-Pelvic slides)")

Q("f2", "mc", "Which part of the uterus becomes shorter and thicker with contractions?",
  ["*The upper uterine segment",
   ("The lower uterine segment", "The lower segment becomes longer and thinner.", None),
   ("The cervix", "The cervix thins and dilates.", None),
   ("The whole uterus equally", "The segments behave differently.", None)],
  "Functional differentiation: the upper segment is active contractile muscle that becomes shorter and thicker; the lower segment is passive fibroelastic tissue that becomes longer and thinner. Contractions are the primary power; abdominal muscles are the secondary power. (Feto-Pelvic slides)")
