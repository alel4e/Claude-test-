# ALLERGIES & ANAPHYLAXIS  (sources: Hypersensitivity slides, Assessment of Immune Function slides, immune Jeopardy review, slide practice questions)

# ---- a1 Immune assessment and WBCs ----
Q("a1", "mc",
  "A client with seasonal allergies has a CBC with differential. Which white blood cell is MOST specifically elevated with allergies?",
  ["*Eosinophils",
   ("Neutrophils", "Neutrophils are elevated with ACUTE infections.", "mixes up WBC types"),
   ("Monocytes", "Monocytes are elevated with CHRONIC infections.", "mixes up WBC types"),
   ("Lymphocytes", "Lymphocytes (B and T cells) are not the allergy-specific cell.", None)],
  "Eosinophils are the white cells most specifically elevated with allergies (basophils may be too); they destroy allergens and fight parasitic infections. Neutrophils rise with acute infections, monocytes with chronic infections. (Jeopardy review)", kw="MOST specifically", lp=True)

Q("a1", "cloze",
  "A nurse is reviewing a CBC with differential. Match each white blood cell to the condition in which it is typically elevated.",
  [("Neutrophils", "Acute infection"), ("Monocytes", "Chronic infection"), ("Eosinophils", "Allergies and parasites"), ("Basophils", "Allergic reactions (release histamine and heparin)")],
  "Neutrophils are phagocytes of early inflammation that destroy bacteria and rise in acute infection. Monocytes are linked to chronic infection and tissue repair. Eosinophils destroy allergens and parasites and rise in allergies. Basophils release heparin and histamine in the early inflammatory response and take part in allergic reactions. (Assessment of Immune Function slides)",
  extras=[("Thyroid storm", "Thyroid storm is an endocrine emergency, not a WBC pattern.", None)],
  rows={"Monocytes": "A client's differential shows elevated monocytes. Which kind of infection does this usually suggest?"})

Q("a1", "mc",
  "A client is scheduled for allergy skin testing. Which medications should the nurse expect to be held for 5 days before the test?",
  ["*Glucocorticoids, H1 antihistamines, H2 blockers and NSAIDs",
   ("Levothyroxine", "Levothyroxine does not interfere with skin testing.", None),
   ("Antiretrovirals", "ART is never stopped for an allergy test.", None),
   ("Lactulose", "Lactulose does not affect skin tests.", None)],
  "Before an allergy skin test, glucocorticoids, H1 antihistamines and H2 blockers (acid reducers) are held for 5 days, and NSAIDs may also be stopped, because they would blunt the wheal and interfere with the results. Allergens are introduced by scratch test; a wheal within 15 minutes is positive. (Jeopardy review)", lp=True)

Q("a1", "mc",
  "Which statement by a patient undergoing a bone marrow biopsy indicates a need for additional teaching?",
  ["*“Odds are that I will die from this procedure.”",
   ("“My lymph nodes are enlarged because of my immune system disorder.”", "This is correct: lymph nodes enlarge with immune disorders.", None),
   ("“I might need something to calm my nerves before having this biopsy.”", "This is correct: anxiety may need medication.", None),
   ("“My biopsy results may show that I have a problem with my immune system.”", "This is correct: a bone marrow biopsy can show disorders such as leukemia.", None)],
  "A bone marrow biopsy examines where WBCs are produced and mature and can reveal disorders such as leukemia. The procedure may cause anxiety that needs medication, but it does not carry a likely risk of death, so that statement shows a need for teaching. (slide practice question)", kw="additional teaching", lp=True)

Q("a1", "tf",
  "A client's skin test is read 15 minutes after the allergen scratch. A localized wheal indicates a positive result.",
  (True, "A localized wheal, hive or urticaria within 15 minutes is positive.", None),
  "Skin testing introduces allergens by scratch to the forearm or back; a localized wheal, hive or urticaria within 15 minutes indicates a positive result for that allergen. A RAST blood test for IgE takes a few days. (Hypersensitivity slides)")

Q("a1", "tf",
  "A client is scheduled for allergy skin testing tomorrow. The client should take the usual antihistamine the morning of the test.",
  (False, "Antihistamines and glucocorticoids are stopped 5 days before; they would block the reaction.", None),
  "Glucocorticoids and antihistamines (H1 and H2) are discontinued 5 days before skin testing, and NSAIDs may also be stopped, so the test can show a true reaction. True version: hold the antihistamine for 5 days. (Hypersensitivity slides)", kw="usual antihistamine")

# ---- a2 Type I hypersensitivity and allergic rhinitis ----
Q("a2", "mc",
  "A client asks what “type I hypersensitivity” means. Which response by the nurse is best?",
  ["*“It's the immediate reaction usually called allergies; hay fever is the most common kind.”",
   ("“It's a delayed reaction 24-72 hours after contact, like poison ivy.”", "That is type IV (delayed) hypersensitivity.", "mixes up hypersensitivity types"),
   ("“It's an immune-complex disease such as lupus.”", "Lupus is type III.", "mixes up hypersensitivity types"),
   ("“It's a transfusion reaction.”", "A hemolytic transfusion reaction is type II.", "mixes up hypersensitivity types")],
  "Type I (immediate) hypersensitivity is commonly called allergies; hay fever (allergic rhinitis) is the most common, and anaphylaxis is the most severe. On first exposure, B cells make IgE that attaches to mast cells; on second exposure the allergen binds the IgE and mast cells release histamine, leukotrienes and prostaglandins, causing vasodilation, swelling and bronchoconstriction. (Jeopardy review)", kw="type I", lp=True)

Q("a2", "sata",
  "A client with allergic rhinitis is assessed. Which findings are expected? Select all that apply.",
  ["*Nasal discharge and postnasal drip",
   "*Sneezing",
   "*Itchy, red, watery eyes",
   "*Sinus pressure and headache",
   "*Swollen, boggy nasal turbinates",
   ("Stridor and hoarseness", "Stridor and hoarseness are signs of anaphylaxis, an airway emergency.", "treats anaphylaxis signs as hay fever")],
  "Allergic rhinitis (hay fever) is a local type I reaction: nasal discharge, postnasal drip, swollen boggy turbinates, sneezing, pruritus of the upper airways, sinus pressure and headache, and itchy, watery eyes. It is often atopic, so these clients may also have asthma or eczema. (Hypersensitivity slides)")

Q("a2", "mc",
  "A client with seasonal allergies works as a truck driver and asks for an antihistamine that causes less drowsiness. Which medication should the nurse suggest the client discuss with the provider?",
  ["*Loratadine",
   ("Diphenhydramine", "Diphenhydramine causes drowsiness.", "picks a sedating antihistamine"),
   ("Montelukast", "Montelukast is a leukotriene inhibitor, not an antihistamine.", None),
   ("Epinephrine", "Epinephrine is for anaphylaxis.", None)],
  "Less-drowsy second-generation antihistamines are fexofenadine, loratadine and cetirizine; diphenhydramine causes drowsiness. Other allergy medications are glucocorticoids (fluticasone nasal, prednisone, methylprednisolone), montelukast (leukotriene inhibitor), cromolyn (mast cell stabilizer, local only) and decongestants used with caution in hypertension. (Jeopardy review)", kw="less drowsiness", lp=True)

Q("a2", "mc",
  "A client with allergic rhinitis is prescribed montelukast. Which statement about this medication is correct?",
  ["*It is a leukotriene inhibitor that blocks one of the chemicals mast cells release",
   ("It is a mast cell stabilizer with local effects only", "That is cromolyn sodium.", None),
   ("It is a first-generation antihistamine", "Montelukast is not an antihistamine.", None),
   ("It is the first-line drug for anaphylaxis", "Epinephrine is first-line for anaphylaxis.", None)],
  "In type I hypersensitivity, mast cells degrade and release leukotrienes and prostaglandins in addition to histamine. Montelukast is a leukotriene inhibitor; antihistamines are the most common allergy drugs, and cromolyn sodium is a mast cell stabilizer used locally by nasal spray or inhaler. (Jeopardy review)", lp=True)

Q("a2", "sata",
  "A client with seasonal pollen allergies asks how to reduce exposure. Which teaching should the nurse include? Select all that apply.",
  ["*Stay indoors when the pollen count is high",
   "*Keep windows closed in the morning",
   "*Put the car's air on recirculate",
   "*Keep dust to a minimum",
   ("Open windows early in the morning for fresh air", "Pollen counts tend to be highest in the morning.", None)],
  "Allergy management starts with identifying and avoiding allergens: stay indoors on high-pollen or poor-air days, keep windows closed in the morning when pollen is highest, use the car's air conditioning on recirculate, and keep dust down. Medications are added if avoidance is not enough. (Hypersensitivity slides)")

Q("a2", "mc",
  "A client receives a scheduled allergy immunotherapy injection in the clinic. Which action is MOST important afterward?",
  ["*Keep the client in the office for 30 minutes to watch for anaphylaxis",
   ("Send the client home right away", "The client is monitored for 30 minutes after each injection.", None),
   ("Give an antihistamine before every injection", "Monitoring, not routine premedication, is the listed action.", None),
   ("Apply heat to the injection site", "Heat is not part of the listed care.", None)],
  "Allergy shot immunotherapy gives gradually increasing doses of allergen over 3-5 years to reduce sensitivity. Its main side effect is anaphylaxis, so the client must be monitored in the office for 30 minutes after each injection. Sublingual immunotherapy tablets are a newer option. (Hypersensitivity slides)", kw="MOST important")

Q("a2", "tf",
  "A client with hypertension has nasal congestion. Pseudoephedrine can be used without any caution.",
  (False, "Decongestants such as pseudoephedrine are used with caution in hypertension.", None),
  "Nasal decongestants such as pseudoephedrine can be taken for allergic rhinitis but with caution in hypertension, since they constrict blood vessels; saline sinus irrigation is another option. True version: use pseudoephedrine cautiously with hypertension. (Hypersensitivity slides)", kw="without any caution")

# ---- a3 Anaphylaxis ----
Q("a3", "sata",
  "A client develops a reaction 5 minutes after a new IV antibiotic. Which findings are early signs of anaphylaxis? Select all that apply.",
  ["*Dyspnea",
   "*Hives (urticaria)",
   "*Anxiety and a flush of heat",
   "*Angioedema",
   "*Hoarseness and stridor",
   ("Bradycardia with hypertension", "Anaphylaxis causes tachycardia and HYPOtension.", "reverses the anaphylaxis vital signs")],
  "Early anaphylaxis: dyspnea, skin reactions (urticaria/hives), anxiety, a flush of heat, angioedema, bronchospasm, a nagging cough, wheezing, hoarseness, stridor and GI upset. Extreme anaphylactic shock is life threatening: airway closure and circulatory collapse. (Jeopardy review)", lp=True)

Q("a3", "mc",
  "The nurse monitors for which clinical manifestation in the patient diagnosed with a severe anaphylactic reaction?",
  ["*Hypotension",
   ("Bradycardia", "Anaphylaxis causes tachycardia.", "reverses the anaphylaxis vital signs"),
   ("Diuresis", "Diuresis is not a presenting symptom.", None),
   ("Hypertension", "Vasodilation and capillary leak cause hypotension.", "reverses the anaphylaxis vital signs")],
  "Severe anaphylaxis causes hypotension from vasodilation and capillary leak, with tachycardia as a compensatory response to hypoxic tissues; pulses may be hard to feel as blood shunts to vital organs. (slide practice question)", kw="severe", lp=True)

Q("a3", "mc",
  "A patient experiences anaphylaxis 10 minutes after starting a new IV penicillin infusion. What is the nurse's FIRST action?",
  ["*Stop the infusion and hang normal saline with new tubing to keep the IV patent",
   ("Slow the infusion rate", "The offending agent is stopped, not slowed.", None),
   ("Give diphenhydramine through the same line while the penicillin runs", "Stop the drug first; the line is changed.", None),
   ("Call the pharmacy to report the reaction", "Reporting comes after stopping the drug and treating the client.", None)],
  "The #1 action is to identify and discontinue the offending agent as soon as possible. If it is an IV infusion, stop it, change the IV tubing and hang normal saline to keep the IV patent. Then the nurse stays with the client, raises the HOB as able, gives oxygen and anticipates epinephrine. (Jeopardy review)", kw="FIRST", lp=True)

Q("a3", "mc",
  "A client is in anaphylaxis. Which medication is the number one priority, and how is it given?",
  ["*Epinephrine IM, repeated every 5-15 minutes, then IV if the client does not respond",
   ("Diphenhydramine by mouth", "Diphenhydramine is given IV as an add-on, after epinephrine.", "puts antihistamine before epinephrine"),
   ("Methylprednisolone IV as the first drug", "Steroids reduce inflammation but are not first.", "puts steroid before epinephrine"),
   ("Albuterol nebulizer only", "Albuterol eases wheezing but does not replace epinephrine.", None)],
  "Epinephrine (adrenaline) is the #1 priority in anaphylaxis: IM (an EpiPen at home) every 5-15 minutes, then IV if unresponsive to IM doses. Oxygen, IV diphenhydramine, IV methylprednisolone and inhaled albuterol follow, with intubation if the airway is lost. (Jeopardy review)", kw="number one priority", lp=True)

Q("a3", "mc",
  "The nurse understands which action of epinephrine helps alleviate symptoms of anaphylaxis?",
  ["*Dilates bronchioles, constricts blood vessels, improves cardiac contraction",
   ("Dilates blood vessels, constricts bronchioles, and slows cardiac conduction", "This reverses every effect.", "reverses epinephrine's actions"),
   ("Blocks histamine and decreases inflammation", "That describes antihistamines and steroids.", None),
   ("Inhibits mast cells and decreases inflammation", "That describes mast cell stabilizers.", None)],
  "Epinephrine dilates the bronchioles to improve breathing (beta-2 effect), constricts blood vessels to raise BP, and improves cardiac contraction and rate, which reverses the vasodilation, capillary leak and bronchospasm of anaphylaxis. (slide practice question)", lp=True)

Q("a3", "mc",
  "A patient experiencing anaphylaxis to peanuts is administered epinephrine and oxygen. Which medications might also be administered IV, and why?",
  ["*Diphenhydramine to stop the histamine response, and methylprednisolone to reduce inflammation",
   ("Levothyroxine to increase metabolism", "Thyroid hormone does not treat anaphylaxis.", None),
   ("Lactulose to remove toxins", "Lactulose lowers ammonia in liver disease.", None),
   ("Furosemide to remove fluid", "Anaphylaxis causes hypotension; diuretics would worsen it.", None)],
  "After epinephrine and oxygen, IV diphenhydramine blocks the histamine released in type I hypersensitivity, and IV methylprednisolone (a corticosteroid) reduces inflammation. An inhaled SABA (albuterol) eases bronchoconstriction, and vasopressors may be needed for shock. (Jeopardy review)", lp=True)

Q("a3", "mc",
  "A client in anaphylaxis is given an albuterol nebulizer. Which assessment shows the expected outcome?",
  ["*Decreased wheezing on auscultation",
   ("Increased heart rate", "Tachycardia is a side effect, not the goal.", None),
   ("Higher blood glucose", "Glucose is not the outcome measured.", None),
   ("Absent bowel sounds", "Bowel sounds are not the outcome.", None)],
  "Albuterol, a short-acting beta-adrenergic agonist (SABA), is given by inhalation to relax bronchial smooth muscle. After the nebulizer the nurse auscultates the lungs: decreased wheezing shows it worked. (Jeopardy review)", kw="expected outcome", lp=True)

Q("a3", "mc",
  "The nurse understands information related to which of the following is a priority in the teaching plan about the management of anaphylactic response to a bee sting?",
  ["*The use of an EpiPen",
   ("Avoid allergens", "It is impossible to avoid the outdoors, where bees are.", None),
   ("Wear a medic alert bracelet", "Important, but not as important as the life-saving EpiPen.", None),
   ("Immunotherapy through allergy shots", "Immunotherapy reduces sensitivity over years; it is not the priority teaching.", None)],
  "For a client with anaphylaxis to bee stings, the priority teaching is the EpiPen, which can inject a dose of epinephrine right after exposure. Avoiding bees completely is impossible, and a Medic Alert bracelet matters but is not life saving in the moment. (slide practice question)", kw="priority", lp=True)

Q("a3", "mc",
  "A client in anaphylaxis takes a beta blocker at home and remains hypotensive despite epinephrine. Which medication should the nurse anticipate?",
  ["*Glucagon",
   ("Metoprolol", "Metoprolol is a beta blocker and would worsen the problem.", None),
   ("Diphenhydramine alone", "Diphenhydramine does not reverse the beta blockade.", None),
   ("Lactulose", "Lactulose lowers ammonia.", None)],
  "Clients on beta blockers may not respond to epinephrine. Glucagon is the reversal for beta blockers, or atropine, if the client taking a beta blocker is hypotensive with anaphylaxis. (Hypersensitivity slides)", kw="beta blocker")

Q("a3", "tf",
  "A client is in anaphylaxis. Epinephrine is given IM first and then IV if the client does not respond to IM doses.",
  (True, "Epinephrine IM every 5-15 minutes, then IV if unresponsive.", None),
  "Epinephrine is the drug of choice for anaphylaxis, given IM (EpiPen at home) every 5-15 minutes, then IV if the client does not respond to IM doses. (Hypersensitivity slides)")

Q("a3", "tf",
  "A client with anaphylaxis has hives and GI upset only. Hives and GI upset are more urgent than dyspnea and stridor.",
  (False, "Stridor and hoarseness mean the airway is being lost: an emergency. Hives and GI upset are less urgent.", None),
  "In anaphylaxis, hives and GI upset are not as urgent; dyspnea, anxiety and angioedema are urgent changes; bronchospasm, hoarseness and stridor mean the airway is being lost, an emergency. True version: stridor is more urgent than hives. (Hypersensitivity slides)", kw="more urgent")

# ---- a4 Types II-V and latex allergy ----
Q("a4", "cloze",
  "A nurse is reviewing hypersensitivity reactions. Match each type to its example.",
  [("Type II (cytotoxic)", "Hemolytic transfusion reaction"), ("Type III (immune complex)", "Systemic lupus erythematosus"),
   ("Type IV (delayed)", "Positive Mantoux TB test"), ("Type V (stimulated)", "Graves' disease")],
  "Type II (cytotoxic, complement and antibody) includes hemolytic transfusion reactions, Rh incompatibility, Goodpasture's and myasthenia gravis. Type III (immune complex) includes SLE, rheumatoid arthritis and serum sickness. Type IV (delayed, T-cell, 24-72 hours) includes poison ivy, the Mantoux test, latex allergy and transplant rejection. Type V is antibody stimulation of a receptor, as in Graves' disease. (Hypersensitivity slides)",
  extras=[("Type I (immediate)", "Type I is immediate allergy (hay fever, anaphylaxis), not one of these four examples.", "mixes up hypersensitivity types")],
  rows={"Type IV (delayed)": "A client has a raised, red reaction 48 hours after a Mantoux skin test. Which hypersensitivity type is this?"})

Q("a4", "mc",
  "A nurse with a latex allergy asks why latex reactions can be so severe. Which response is accurate?",
  ["*“Latex is a type IV delayed reaction, but some people have a mixed type I and IV response that can cause anaphylaxis.”",
   ("“Latex never causes more than a rash.”", "Latex can range from contact dermatitis to anaphylactic shock.", None),
   ("“Latex is a type III immune-complex disease.”", "Latex allergy is type IV (delayed).", "mixes up hypersensitivity types"),
   ("“Latex reactions are caused by low calcium.”", "Low calcium causes tetany.", None)],
  "Latex allergy is a type IV (delayed, T-cell) hypersensitivity, common in spina bifida, healthcare workers and atopic people. Some people have a mixed type I and IV response, which explains why some latex reactions progress to anaphylaxis. Manifestations range from contact dermatitis, rhinitis and conjunctivitis to pharyngeal edema and anaphylactic shock. (Hypersensitivity slides)")

Q("a4", "sata",
  "A healthcare worker has a type IV latex allergy. Which teaching should the nurse include? Select all that apply.",
  ["*Avoid latex exposure",
   "*Use antihistamines if an exposure occurs",
   "*Use steroid skin creams for skin reactions",
   "*Wear a Medic Alert bracelet",
   ("Use latex gloves to build tolerance", "Prevention (avoidance) is the treatment.", None)],
  "Type IV reactions are treated with prevention (avoidance), antihistamines if exposure occurs, and steroid skin creams; if anaphylaxis occurs it is treated as before (epinephrine, oxygen, albuterol), and a Medic Alert bracelet alerts others. (Hypersensitivity slides)")

Q("a4", "tf",
  "A nurse reads a TB skin test. A type IV hypersensitivity reaction appears 24-72 hours after exposure to the antigen.",
  (True, "Type IV is delayed, T-cell regulated, 24-72 hours after exposure.", None),
  "Type IV hypersensitivity is delayed and regulated by T lymphocytes, appearing 24-72 hours after exposure. A positive TB test is a local wheal and flare: a raised, fluid-filled area with a red flare. (Hypersensitivity slides)")

Q("a4", "tf",
  "A client asks about allergic reactions. Latex allergy is a type I immediate hypersensitivity.",
  (False, "Latex allergy is type IV (delayed); some people also have a type I component, which is why some reactions become anaphylaxis.", "mixes up hypersensitivity types"),
  "Latex is a type IV delayed hypersensitivity, but it commonly has a type I component too, which explains anaphylaxis in some people. True version: latex allergy is type IV, sometimes mixed with type I. (Jeopardy review)", kw="type I immediate", lp=True)

Q("a2", "tf",
  "A client takes diphenhydramine for allergies. Diphenhydramine commonly causes drowsiness.",
  (True, "Diphenhydramine is the sedating antihistamine; fexofenadine, loratadine and cetirizine are less drowsy.", "picks a sedating antihistamine"),
  "Oral antihistamines include diphenhydramine, which causes drowsiness, and the less-drowsy second-generation options fexofenadine, loratadine and cetirizine. Clients who drive or operate machinery need that difference. (Hypersensitivity slides)")


# ==== NGN-style additions (order, drop-down cloze, matrix). Append new questions BELOW this line only. ====
Q("a3", "order",
  "Ten minutes into a new IV penicillin infusion, a client develops hives, wheezing and hoarseness. Place the nurse's actions in priority order.",
  ["Stop the infusion, change the tubing and hang normal saline", "Give IM epinephrine as ordered", "Give oxygen and raise the head of the bed as BP allows", "Give IV diphenhydramine and IV methylprednisolone as ordered", "Teach about the allergy and a Medic Alert bracelet"],
  "The #1 action is to stop the offending agent (new tubing, normal saline to keep the IV open). Epinephrine is the #1 drug, then oxygen with careful HOB elevation, then the add-on medications (diphenhydramine for histamine, methylprednisolone for inflammation, albuterol for wheezing). Teaching about avoidance and a Medic Alert bracelet comes once the client is stable. (Jeopardy review)", lp=True)

Q("t3", "order",
  "A client is admitted with thyroid storm. Place the interventions in priority order.",
  ["Manage the airway and breathing", "Start fluid resuscitation", "Apply a cooling blanket and give acetaminophen", "Provide a calm, quiet room with seizure precautions"],
  "Thyroid storm treatment: #1 airway and breathing (tachypnea, respiratory failure, seizure risk), #2 fluid resuscitation, then cooling (blanket, acetaminophen), plus antithyroid drugs, iodine, beta blockers and glucocorticoids, in a calm environment with seizure precautions. (Jeopardy review)", lp=True)

Q("v2", "order",
  "A nurse sustains a needlestick from a client whose HIV status is unknown. Place the actions in order.",
  ["Wash the site under running water without squeezing", "Report immediately to the nursing supervisor", "Request permission to test the client", "Document the exposure in a quality assurance report", "Follow up with post-exposure prophylaxis based on the risk and the client's status"],
  "After a needlestick: wash visible blood or fluid under running water (never squeeze), report immediately to the supervisor, get permission to test a client of unknown status, and fill out the quality assurance report. PEP is chosen by the risk and the source's status; if positive, 2-3 drugs for 28 days started within 72 hours. (HIV slides)")

Q("c2", "cloze",
  "A client is 1 hour post-paracentesis. For each finding, indicate whether it is expected or requires follow-up.",
  [("Abdominal girth smaller than baseline", "Expected"), ("Blood in the urine", "Requires follow-up"),
   ("Vital signs close to baseline", "Expected"), ("Severe abdominal pain with fever", "Requires follow-up")],
  "After paracentesis, VS are checked every 15 minutes for 1-2 hours and girth is compared with baseline (it should decrease). Hematuria suggests a punctured bladder, and severe abdominal pain, fever or changed bowel sounds suggest peritonitis. (Jeopardy review)",
  rows={"Blood in the urine": "A client 1 hour after paracentesis has blood in the urine. Is this expected, or does it require follow-up?"})

Q("x1", "cloze",
  "A client with AIDS reports several changes at a clinic visit. For each finding, indicate whether it requires immediate provider attention or is not urgent.",
  [("New night sweats", "Requires immediate attention"), ("New blurring of vision", "Requires immediate attention"),
   ("Taking ART on time every day", "Not urgent"), ("Weight stable for 3 months", "Not urgent")],
  "Signs of deterioration that need immediate provider attention include new cough, dyspnea on exertion, increased fatigue, temperature under 97 °F or over 102 °F, night sweats (mycobacteria), severe headache, visual blurring (CMV retinitis), mental status change, new skin lesions, new diarrhea and weight loss over 10%. Adherence and a stable weight are reassuring. (HIV slides)",
  rows={"New blurring of vision": "A client with AIDS reports new blurring of vision. Does this require immediate attention or is it not urgent?"})

Q("p1", "blanks",
  "Six hours after a total thyroidectomy, a client reports tingling around the mouth and has a positive Trousseau's sign. The nurse suspects {0} from damage to the {1} glands and prepares {2}.",
  [["*hypocalcemia", ("hypercalcemia", "Tingling and a positive Trousseau's sign mean LOW calcium.", "reverses hypo and hyper parathyroid")],
   ["*parathyroid", ("adrenal", "The parathyroids sit on the thyroid and can be damaged during thyroidectomy.", None)],
   ["*calcium gluconate", ("calcitonin", "Calcitonin LOWERS calcium; calcium gluconate raises it.", "gives calcitonin for hypocalcemia")]],
  "The parathyroids rest on the thyroid and can be damaged or removed during thyroidectomy, causing hypoparathyroidism. Low PTH means hypocalcemia: circumoral tingling, carpopedal spasm, positive Chvostek and Trousseau signs, tetany and laryngospasm. Treatment is IV calcium gluconate given slowly. (Jeopardy review)", kw="thyroidectomy", lp=True)

Q("c4", "blanks",
  "A client with cirrhosis is confused with asterixis. The nurse recognizes elevated {0} and gives {1}, expecting {2} stools a day.",
  [["*ammonia", ("bilirubin", "Bilirubin causes jaundice; ammonia causes encephalopathy.", None)],
   ["*lactulose", ("spironolactone", "Spironolactone treats ascites.", None)],
   ["*2-3", ("8-10", "8-10 stools would be excessive diarrhea; the goal is 2-3.", "misreads the lactulose goal")]],
  "The failing liver cannot convert ammonia to urea, so ammonia rises and causes hepatic encephalopathy (confusion, asterixis). Lactulose removes ammonia in stool, with a goal of 2-3 stools a day and improved mentation; neomycin and moderate protein also help. (Jeopardy review)", kw="asterixis", lp=True)

Q("y1", "blanks",
  "A client's labs show a low T4. If the problem is in the thyroid itself, the TSH will be {0}; if the problem is in the pituitary, the TSH will be {1}.",
  [["*high", ("low", "In primary hypothyroidism the pituitary keeps pushing out TSH, so it is HIGH.", "mixes up primary and secondary")],
   ["*low", ("high", "In secondary hypothyroidism the pituitary makes too little TSH, so it is LOW.", "mixes up primary and secondary")]],
  "Primary hypothyroidism (the thyroid cannot make T3 and T4) gives a high TSH as the pituitary tries to drive the gland. Secondary (pituitary not releasing enough TSH) and tertiary (hypothalamus not releasing enough TRH) give a low TSH. (Jeopardy review)", kw="thyroid itself", lp=True)
