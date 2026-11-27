CA = "Cardiac"
S = "Cardiovascular Disorders outline"
J = "Final Part 2 Jeopardy"

Q(CA, "Coarctation of the aorta", "A 2-month-old has bounding pulses in the arms and weak femoral pulses. What should the nurse do next?",
  ["*Compare blood pressures in the arms and legs. || COA: BP lower in legs than arms, UE pulses bounding, LE weak or absent.",
   "Give oxygen and recheck in an hour. || Assess for COA by comparing upper and lower BP.",
   "Elevate the legs. || Not indicated.",
   "Document as a normal finding. || Unequal upper/lower pulses are abnormal."],
  "COA: high BP and bounding pulses in the arms, low BP and weak/absent pulses in the legs, cool feet.", S)

Q(CA, "Coarctation of the aorta", "Which findings are consistent with coarctation of the aorta? Select all that apply.",
  ["*Feet that are cooler than the hands. || Listed mild COA finding.",
   "*Leg cramps in an older child. || Listed.",
   "*Lower blood pressure in the legs than in the arms. || Listed.",
   "*Decreased urine output with signs of CHF. || COA presentation includes decreased urine output and CHF.",
   "Weak pulses in the arms with bounding femoral pulses. || Reversed: arms bounding, legs weak.",
   "Cyanosis that worsens with crying from birth. || That fits TGA."],
  "COA is an obstructive defect: constriction of the descending aorta; 30% CHF by 3 months; balloon dilation or resection, lifelong follow-up.", S)

Q(CA, "Coarctation of the aorta", "Which type of congenital heart defect is coarctation of the aorta?",
  ["*Obstructive || COA is classified as an obstructive disorder.",
   "Increased pulmonary blood flow || That is PDA and VSD.",
   "Decreased pulmonary blood flow || That is TOF.",
   "Mixed || That is TGA."],
  "Increased flow: PDA, VSD. Decreased: TOF. Obstructive: COA. Mixed: TGA/TGV.", S)

Q(CA, "Ventricular septal defect", "Which statement about ventricular septal defect is accurate?",
  ["*It is the most common CHD, and most small VSDs close on their own by 6 months. || VSD: most common (40%); most small ones close by 6 months.",
   "It always causes CHF. || Only about 15% cause CHF.",
   "It shunts blood from the right to the left ventricle. || L to R shunt.",
   "It always needs surgery at birth. || Conservative if no CHF."],
  "VSD: most common CHD (40%), L→R, loud harsh systolic murmur at left sternal border 3rd-4th ICS, many close by 6 months.", S)

Q(CA, "Ventricular septal defect", "An infant with a large VSD has a classic finding during feeds. Which is it?",
  ["*Grunting during feeds from increased respiratory effort || Grunting during feeds is a classic VSD sign.",
   "Squatting after feeds || Squatting is not listed for VSD.",
   "Projectile vomiting after feeds || That is pyloric stenosis.",
   "A cat-like cry during feeds || That is an ICP sign."],
  "Large VSD: tachypnea, tachycardia, poor feeding, FTT, recurrent respiratory infections, grunting with feeds, CHF.", S)

Q(CA, "Ventricular septal defect", "Where does the nurse expect to hear the murmur of a VSD?",
  ["*Loud, harsh and systolic at the left sternal border around the 3rd or 4th intercostal space || Listed VSD murmur.",
   "Loud and machine-like || That describes PDA.",
   "Soft and only in the back || Not described.",
   "Only during diastole at the apex || Not the VSD murmur."],
  "VSD murmur: loud, harsh, systolic, LSB 3rd-4th ICS. PDA: machine-like.", S)

Q(CA, "Patent ductus arteriosus", "A 28-week infant has a loud, machine-like murmur, bounding pulses and a widened pulse pressure. Which medication does the nurse anticipate?",
  ["*IV indomethacin or ibuprofen to close the ductus || PDA treatment: IV indomethacin or ibuprofen, paracetamol, or surgical ligation.",
   "Prostaglandin E1 to keep the ductus open || PGE1 keeps the ductus OPEN, used in TOF and TGA.",
   "Propranolol for tet spells || That is TOF.",
   "Aspirin and immunoglobulin || That is Kawasaki disease."],
  "PDA: machine-like murmur, bounding pulses, widened pulse pressure → indomethacin/ibuprofen/acetaminophen or ligation.", S + "; " + J)

Q(CA, "Patent ductus arteriosus", "Which findings are expected in a premature infant with a PDA? Select all that apply.",
  ["*Tachycardia and tachypnea. || Listed.",
   "*Diaphoresis during feeds with poor growth. || Listed.",
   "*Widened pulse pressure with hypotension. || Listed.",
   "*Crackles from pulmonary congestion. || Listed.",
   "Weak, thready pulses in all extremities. || PDA has BOUNDING pulses.",
   "Squatting to relieve cyanosis. || Not a PDA sign."],
  "PDA: L→R shunt aorta to pulmonary artery; should close within 72 h; common <27 weeks.", S)

Q(CA, "Transposition of the great vessels", "A newborn becomes deeply cyanotic, especially when crying. The nurse suspects transposition of the great arteries. Which medication keeps the infant alive until surgery?",
  ["*Prostaglandin E1 drip || TGA treatment: PGE1 drip keeps the ductus arteriosus and foramen ovale open to mix blood; immediate surgical repair.",
   "IV indomethacin || That closes the ductus, which would worsen TGA.",
   "Aspirin || That is Kawasaki disease.",
   "Propranolol || That is for tet spells."],
  "TGA: aorta and pulmonary artery reversed; cyanosis with crying; PGE1 drip and immediate surgery.", S)

Q(CA, "Transposition of the great vessels", "Which CHD classification is transposition of the great vessels?",
  ["*Mixed || TGA/TGV is a mixed disorder: systemic and pulmonary blood mix.",
   "Obstructive || That is COA.",
   "Increased pulmonary blood flow || That is PDA/VSD.",
   "Decreased pulmonary blood flow || That is TOF."],
  "TGA: mixed disorder; nonoxygenated blood flows to the brain; death if not treated.", S)

Q(CA, "Tetralogy of Fallot", "Which four defects make up tetralogy of Fallot?",
  ["*Pulmonic stenosis, right ventricular hypertrophy, VSD and overriding aorta || The four TOF defects.",
   "PDA, ASD, VSD and coarctation || Not TOF.",
   "Aortic stenosis, left ventricular hypertrophy, ASD and PDA || Not TOF.",
   "Transposed vessels, VSD, ASD and PDA || Not TOF."],
  "TOF: pulmonic stenosis, RVH, VSD, overriding aorta → R→L shunt, cyanosis, tet spells.", S + "; " + J)

Q(CA, "Tetralogy of Fallot", "A toddler with unrepaired tetralogy of Fallot suddenly becomes deeply cyanotic and irritable. What is the nurse's first action?",
  ["*Place the child in a knees-to-chest position and keep the child calm. || Tet spell treatment: knees to chest, keep calm, oxygen; then morphine/propranolol, fluids, vasopressors.",
   "Lay the child flat with legs elevated. || Knees to chest is the position.",
   "Give IV indomethacin. || That closes a PDA.",
   "Have the child walk to improve circulation. || Keep the child calm."],
  "Tet spell: knees to chest, calm, O2 → IV morphine and propranolol, fluid bolus, dopamine/phenylephrine.", S)

Q(CA, "Congestive heart failure", "Which findings in an infant with a CHD suggest congestive heart failure? Select all that apply.",
  ["*Tiring easily with diaphoresis during feeds and poor weight gain. || Listed CHF signs.",
   "*Periorbital and facial edema. || Listed.",
   "*Crackles, cough and respiratory distress. || Listed.",
   "*Weak peripheral pulses with cool extremities. || Listed.",
   "Rapid weight gain from muscle growth. || CHF shows poor weight gain; gain from fluid is edema.",
   "Strawberry tongue. || That is Kawasaki disease."],
  "CHF: tires, poor gain, diaphoresis, irritable, respiratory signs, facial edema, cardiomegaly, weak pulses.", S)

Q(CA, "Congestive heart failure", "An infant on digoxin and furosemide for CHF has a low potassium level. Why is this a concern?",
  ["*Low potassium increases the risk of digoxin toxicity. || The outline highlights the digoxin-potassium relationship; loop diuretics excrete potassium.",
   "Low potassium makes digoxin less effective. || The risk is toxicity.",
   "Furosemide raises potassium. || Furosemide excretes potassium.",
   "Potassium is unrelated to digoxin. || They are closely related."],
  "Furosemide (loop) wastes K; spironolactone spares K; low K + digoxin = toxicity risk.", S)

Q(CA, "Congestive heart failure", "Why do infants increase heart rate rather than stroke volume to raise cardiac output?",
  ["*The immature ventricle has decreased compliance and cannot stretch to increase stroke volume. || Listed pediatric difference.",
   "Infants have a lower oxygen demand. || Infants need double the BMR oxygen.",
   "Infant hearts are less sensitive to volume overload. || They are MORE sensitive.",
   "Infants have more stroke volume reserve. || They cannot increase stroke volume."],
  "Infant heart: low compliance, raises HR not SV, very sensitive to volume overload; chronic hypoxia → polycythemia.", S)

Q(CA, "Endocarditis", "A child with a repaired CHD has fever, splinter hemorrhages and a new murmur. What does the nurse expect for treatment?",
  ["*Up to 6 weeks of antibiotics through a central line. || Endocarditis treatment: antibiotics up to 6 weeks via central line.",
   "Oral antibiotics for 3 days. || Treatment is long and IV.",
   "Aspirin and immunoglobulin. || That is Kawasaki disease.",
   "Prostaglandin E1. || Not for endocarditis."],
  "Endocarditis: fever, splinter hemorrhages, petechiae, murmur; 6 weeks IV antibiotics; prevention and teaching are key.", S)

Q(CA, "Tetralogy of Fallot", "Which statement about prostaglandin E1 is correct?",
  ["*It keeps the ductus arteriosus and foramen ovale open to help circulation. || PGE1 is a vasodilator used for that purpose (TOF, TGA).",
   "It closes a PDA. || Indomethacin/ibuprofen close a PDA.",
   "It is a beta blocker. || Propranolol is the beta blocker.",
   "It is used for Kawasaki disease. || KD uses aspirin and IVIG."],
  "PGE1 keeps the ductus open (TOF, TGA). Indomethacin/ibuprofen/acetaminophen close it (PDA).", S)

Q(CA, "Kawasaki disease", "Which teaching is correct for the parents of a child recovering from Kawasaki disease? Select all that apply.",
  ["*Peeling of the hands and feet is expected. || Listed education.",
   "*Avoid live immunizations until the immune response has cleared. || Listed.",
   "*Follow up with the cardiologist and learn CPR. || Listed: cardiac complications such as MI can occur.",
   "*Offer a soft, bland diet with lip and mouth care. || Listed.",
   "Stop aspirin as soon as the fever is gone. || Not stated; aspirin is a main KD treatment under the provider's order.",
   "Live vaccines should be given right away to boost immunity. || Live vaccines are delayed."],
  "Kawasaki: fever >=101.3 F for 5+ days + 4 signs; aspirin + IVIG; coronary aneurysm risk; no live vaccines; cardiology f/u.", S)

Q(CA, "Congestive heart failure", "What is the leading cause of death in the first year of life, excluding prematurity?",
  ["*Congenital heart defects || CHD is the leading cause of death (excluding prematurity) in the first year.",
   "RSV || The #1 cause of infant hospitalization, not death.",
   "SIDS || Not stated in the outline as the leading cause.",
   "Cystic fibrosis || Not the leading cause."],
  "CHD: leading cause of first-year death (excluding prematurity) and most common cause of heart failure in children.", S)

P(CA, ["Classes: increased flow (PDA, VSD), decreased (TOF), obstructive (COA), mixed (TGA).",
       "PDA: machine-like murmur, bounding pulses, widened pulse pressure; close with IV indomethacin/ibuprofen or acetaminophen; ligation.",
       "VSD: most common (40%); L→R; harsh systolic murmur LSB 3-4 ICS; grunting with feeds; small ones close by 6 mo.",
       "COA: arms bounding/high BP, legs weak/low BP, cool feet, leg cramps; balloon or resection; lifelong follow-up.",
       "TGA: cyanosis with crying; PGE1 drip; immediate surgery.",
       "TOF: PS, RVH, VSD, overriding aorta; tet spell → knees to chest, calm, O2, morphine/propranolol.",
       "CHF: tires, diaphoresis with feeds, poor gain, facial edema; digoxin + diuretics; low K → digoxin toxicity.",
       "Outline note: PDA section says ductus closes within 72 h; TOF section says 10-15 h."])
