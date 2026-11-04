# HEMATOLOGIC & ONCOLOGIC  (source: Heme/Onc slides)

# ---- o1 Pediatric differences and labs ----
Q("o1", "mc",
  "A nurse reviews the labs of a healthy 1-day-old newborn. The hematocrit is 58%. How should the nurse interpret this result?",
  ["*It is an expected value for a newborn",
   ("It indicates anemia", "Anemia is a LOW hematocrit; 58% is within the newborn range of 45-65%.", "applies adult ranges to a newborn"),
   ("It indicates dehydration needing IV fluids", "A newborn hematocrit of 45-65% is normal; nothing here points to dehydration.", "applies adult ranges to a newborn"),
   ("It indicates leukemia", "Leukemia is diagnosed by bone marrow test and CBC with manual differential, not a normal newborn hematocrit.", None)],
  "Newborns have a higher hematocrit and hemoglobin (Hct 45-65%), and RBC and Hgb fall until 2-3 months of age as fetal hemoglobin slowly decreases. Applying the older-child range (Hct 35-49%) to a newborn would wrongly flag a normal value. (Heme/Onc slides)", kw="newborn")

Q("o1", "tf",
  "A newborn is given an injection of vitamin K after birth. Newborns need vitamin K because their clotting factors are low.",
  (True, "Clotting factors are low in the newborn, so vitamin K is given.", None),
  "Pediatric hematologic differences: newborns have a higher Hct and Hgb, RBC and Hgb fall until 2-3 months, fetal hemoglobin slowly decreases, blood volume is 80-100 mL/kg, and clotting factors are low in the newborn, so vitamin K is needed. (Heme/Onc slides)")

Q("o1", "mc",
  "A 12-kg toddler is admitted after a large blood loss. Using 80 mL/kg, what is the toddler's estimated total blood volume in mL?",
  ["*960 mL",
   ("1,200 mL", "1,200 mL uses 100 mL/kg, the top of the range, not the 80 mL/kg asked for.", None),
   ("96 mL", "96 mL drops a zero: 12 x 80 = 960.", None),
   ("80 mL", "80 is the mL per kg, not the total.", None)],
  "Pediatric blood volume is 80-100 mL/kg. Multiply weight by the mL per kg: 12 kg x 80 mL/kg = 960 mL. A small child's total volume is small, so a loss that looks modest can be a large share of it. (Heme/Onc slides)",
  num={"answer": 960, "unit": "mL", "setup": "12 kg x 80 mL/kg = 960 mL.",
       "wrong": {"1200": "1,200 uses 100 mL/kg; the question asks for 80 mL/kg.", "96": "You dropped a zero: 12 x 80 = 960.", "80": "80 is mL per kg; multiply by the weight.", "6.67": "Multiply weight by mL/kg; do not divide."}})

Q("o1", "tf",
  "A parent asks about her 2-month-old's blood counts. Fetal hemoglobin rises steadily during the first months of life.",
  (False, "Fetal hemoglobin slowly DECREASES after birth.", None),
  "After birth fetal hemoglobin slowly decreases, and RBC and Hgb fall until 2-3 months of age. This is also why sickle cell symptoms do not show until about 6 months. True version: fetal hemoglobin slowly decreases after birth. (Heme/Onc slides)", kw="rises")

Q("o1", "mc",
  "A nurse reviews the labs of a 7-year-old receiving chemotherapy. Which result should the nurse report?",
  ["*Platelet count 60,000 cells/uL",
   ("Hemoglobin 13 g/dL", "This is within 12.0-17.5 g/dL.", None),
   ("WBC 8,000 cells/uL", "This is within 5,000-10,000 cells/uL.", None),
   ("PTT 40 seconds", "This is within 35-52 seconds.", None)],
  "Lab values on the slides: Hgb 12.0-17.5 g/dL, Hct 35-49%, WBC 5,000-10,000 cells/uL (the slide prints “5,00”, a typo), PT 12-23 sec, PTT 35-52 sec, platelets 150,000-350,000 cells/uL. A platelet count of 60,000 is well below normal and raises bleeding risk. (Heme/Onc slides)", kw="report")

# ---- o2 Sickle cell anemia: pathophysiology and crises ----
Q("o2", "mc",
  "A 10-year-old with sickle cell anemia is admitted in crisis. Which type of crisis is MOST common?",
  ["*Vaso-occlusive (pain) crisis",
   ("Splenic sequestration", "Splenic sequestration is less common and life threatening.", "mixes up most common and most dangerous"),
   ("Aplastic crisis", "Aplastic crisis is caused by infection and is not the most common.", None),
   ("Hemarthrosis", "Hemarthrosis is bleeding into a joint in hemophilia, not a sickle cell crisis.", "mixes sickle cell with hemophilia")],
  "Vaso-occlusive crisis is the most common type, a pain crisis caused by tissue hypoxia and necrosis when sickled cells block blood flow. Splenic sequestration is less common but life threatening, and aplastic crisis is caused by infection. (Heme/Onc slides)", kw="MOST common")

Q("o2", "cloze",
  "A nurse is teaching a student about sickle cell crises. Match each crisis to its description.",
  [("Vaso-occlusive", "Pain from tissue hypoxia and necrosis; most common"),
   ("Splenic sequestration", "Blood pools in the spleen; can cause cardiac collapse"),
   ("Aplastic", "Caused by infection; reticulocytes are absent")],
  "Vaso-occlusive crisis is the most common (pain from tissue hypoxia and necrosis). Splenic sequestration is less common and life threatening: blood pools in the spleen and can cause cardiac collapse. Aplastic crisis is caused by infection, with an absence of reticulocytes. (Heme/Onc slides)",
  extras=[("Bleeding into joints from a missing clotting factor", "Joint bleeding (hemarthrosis) is hemophilia, not a sickle cell crisis.", "mixes sickle cell with hemophilia")],
  rows={"Splenic sequestration": "A child with sickle cell anemia has blood pooling in the spleen that can lead to cardiac collapse. Which crisis is this?"})

Q("o2", "mc",
  "A 4-year-old with sickle cell anemia becomes pale and lethargic. The spleen is enlarging, the heart rate is rising and the BP is falling. Which crisis should the nurse suspect?",
  ["*Splenic sequestration",
   ("Vaso-occlusive crisis", "Vaso-occlusive crisis presents mainly as pain, not falling BP from blood pooling.", "mixes up most common and most dangerous"),
   ("Aplastic crisis", "Aplastic crisis follows infection with absent reticulocytes.", None),
   ("Acute chest syndrome", "Acute chest syndrome is a complication involving the chest, not an enlarging spleen.", None)],
  "In splenic sequestration, blood pools in the spleen, so circulating volume falls: pallor, rising heart rate, falling BP and an enlarging spleen, leading to cardiac collapse if untreated. It is less common than a pain crisis but life threatening, so it is the priority. (Heme/Onc slides)", kw="spleen is enlarging", lp=True)

Q("o2", "sata",
  "The parents of a child with sickle cell anemia ask what can trigger a crisis. Which triggers should the nurse include? Select all that apply.",
  ["*Fever and infection",
   "*Dehydration",
   "*A cold environment",
   "*Strenuous physical exercise",
   "*Fatigue or emotional stress",
   "*High altitude or another low-oxygen environment",
   ("Drinking extra fluids", "Extra fluids prevent crises; dehydration is the trigger.", "reverses the hydration teaching")],
  "Causes of sickle cell crisis are fever and infection, hypoxia, dehydration, cold, strenuous exercise, fatigue or emotional stress, and low-oxygen environments. Each one makes the cells sickle or slows blood flow, so the cells clump and block vessels. (Heme/Onc slides)")

Q("o2", "mc",
  "The parent of a 3-month-old just diagnosed with sickle cell anemia asks why the baby has no symptoms. Which response by the nurse is best?",
  ["*“Symptoms usually don't show until about 6 months, as the baby's fetal hemoglobin slowly decreases.”",
   ("“Sickle cell is acquired after 6 months of age.”", "Sickle cell anemia is inherited, not acquired; symptoms are just delayed.", None),
   ("“The newborn screen must have been wrong.”", "The diagnosis is made by lab tests such as hemoglobin electrophoresis; a lack of symptoms at 3 months is expected.", None),
   ("“Symptoms start only once the baby begins solid foods.”", "Feeding does not start the disease; fetal hemoglobin does the protecting.", None)],
  "Sickle cell symptoms don't show until about 6 months of age. Fetal hemoglobin slowly decreases after birth, and as sickle (S) hemoglobin replaces it, the cells begin to sickle. (Heme/Onc slides)", kw="no symptoms")

Q("o2", "mc",
  "A 9-month-old with sickle cell anemia is brought in for the first time with symptoms. Which finding should the nurse expect?",
  ["*Fever with swelling of the hands and feet",
   ("Bleeding into the knee joint", "Hemarthrosis is hemophilia.", "mixes sickle cell with hemophilia"),
   ("A musty body odor", "A musty odor is PKU.", None),
   ("A firm lump in the diaper area", "An abdominal lump is Wilms' tumor.", None)],
  "Early signs of sickle cell anemia are fever, anemia and swelling of the hands and feet, from infarcts in the small bones and soft tissue swelling. Symptoms come from obstructed blood flow and destruction of red cells. (Heme/Onc slides)")

Q("o2", "mc",
  "A provider orders tests to confirm sickle cell anemia in a 7-month-old. Which tests should the nurse expect?",
  ["*Sickle turbidity test (Sickledex) and hemoglobin electrophoresis",
   ("Bone marrow test", "A bone marrow test diagnoses leukemia.", None),
   ("Prolonged PTT and factor levels", "These diagnose hemophilia.", "mixes sickle cell with hemophilia"),
   ("Guthrie heel prick for phenylalanine", "That screens for PKU.", None)],
  "Sickle cell anemia is diagnosed with the sickle turbidity test (Sickledex) and hemoglobin electrophoresis, which shows whether hemoglobin S and A are present. (Heme/Onc slides)")

Q("o2", "tf",
  "A nurse is reviewing sickle cell crises. Splenic sequestration is the most common type of sickle cell crisis.",
  (False, "Vaso-occlusive crisis is the most common; splenic sequestration is less common but life threatening.", "mixes up most common and most dangerous"),
  "Vaso-occlusive (pain) crisis is the most common. Splenic sequestration is less common but life threatening. Watch the key word: “most common” and “most dangerous” have different answers. True version: vaso-occlusive is the most common crisis. (Heme/Onc slides)", kw="most common", lp=True)

# ---- o3 Sickle cell anemia: management and teaching ----
Q("o3", "mc",
  "A 12-year-old with sickle cell anemia is admitted in vaso-occlusive crisis, rating pain 9/10. Which order should the nurse carry out first?",
  ["*Give the prescribed IV analgesic and start IV fluids",
   ("Apply cold packs to the painful joints", "Cold is a trigger for crisis.", "uses cold in sickle cell"),
   ("Restrict fluids to protect the kidneys", "Hydration is a core treatment; dehydration triggers crises.", "reverses the hydration teaching"),
   ("Encourage walking in the hallway", "Strenuous exercise and fatigue trigger crises.", None)],
  "Management of a sickle cell crisis is pain management, adequate hydration, oxygen if hypoxic, preventing and treating infection, blood transfusions, and preventing complications. Hydration dilutes the blood so sickled cells flow, and analgesia treats the ischemic pain. (Heme/Onc slides)", kw="first")

Q("o3", "tf",
  "A child is admitted in sickle cell crisis with an oxygen saturation of 98%. Oxygen is given to every child in crisis, even when the oxygen saturation is normal.",
  (False, "Oxygen is given IF HYPOXIC.", None),
  "The slides list oxygen “if hypoxic,” alongside pain management, hydration, infection prevention and treatment, and transfusions. With a normal saturation the priorities are pain and hydration. True version: oxygen is given when the child is hypoxic. (Heme/Onc slides)", kw="every child", lp=True)

Q("o3", "sata",
  "A nurse is caring for a child with sickle cell anemia. Which complications should the nurse monitor for? Select all that apply.",
  ["*Stroke",
   "*Acute chest syndrome",
   "*Infection",
   "*Renal failure",
   "*Priapism",
   ("Hemarthrosis", "Hemarthrosis is hemophilia.", "mixes sickle cell with hemophilia"),
   ("Hypertension from renin release by a kidney tumor", "That describes Wilms' tumor.", None)],
  "Complications of sickle cell anemia are infection, stroke, acute chest syndrome, renal failure, cardiomegaly with heart failure, pulmonary hypertension and priapism (leading to impotence). They come from sickled cells blocking vessels in each organ. (Heme/Onc slides)")

Q("o3", "mc",
  "The nurse taught the parents of a child with sickle cell anemia about home care. Which statement by a parent indicates a need for further teaching?",
  ["*“When his pain starts, I'll put ice packs on his joints.”",
   ("“I'll make sure he drinks plenty of fluids.”", "This is correct: dehydration triggers crises.", None),
   ("“I'll tell every provider he sees that he has sickle cell.”", "This is correct: inform all health care providers.", None),
   ("“I'll keep his checkups and immunizations up to date.”", "This is correct family teaching.", None)],
  "Family teaching: know the precipitating factors, manage pain at home, avoid infections and treat them immediately, keep checkups and immunizations, give medications, and inform all providers. Cold is a crisis trigger, so ice on painful joints can worsen sickling. (Heme/Onc slides)", kw="further teaching", lp=True)

Q("o3", "mc",
  "The parent of a 3-year-old with sickle cell anemia calls the clinic. The child has a temperature of 102.2 °F (39 °C). Which instruction should the nurse give?",
  ["*“Bring him in to be seen now; fever and infection can start a crisis.”",
   ("“Give a fever reducer and recheck in 4 hours.”", "Waiting delays treatment; infections are treated immediately in sickle cell.", "delays infection care"),
   ("“Keep him home and limit his fluids.”", "Fluids are encouraged; dehydration is a trigger.", "reverses the hydration teaching"),
   ("“Put him in a cool bath to bring the fever down.”", "Cold is a crisis trigger.", "uses cold in sickle cell")],
  "Fever and infection are triggers of sickle cell crisis, and infection is also a complication. Family teaching says to avoid infections and treat them immediately, so a febrile child is seen right away. (Heme/Onc slides)", kw="temperature")

# ---- o4 Hemophilia ----
Q("o4", "mc",
  "A 2-year-old boy is diagnosed with classic hemophilia (hemophilia A). Which clotting factor is deficient?",
  ["*Factor VIII",
   ("Factor IX", "Factor IX deficiency is hemophilia B (Christmas disease).", "swaps hemophilia A and B"),
   ("Factor VII", "Factor VII is listed among clotting factors but is not the hemophilia A deficiency.", None),
   ("Vitamin K", "Vitamin K is given to newborns for low clotting factors in general; it does not treat hemophilia.", None)],
  "Hemophilia is a hereditary bleeding disorder from a deficiency of specific clotting factors. Classic hemophilia A, the most common, is a factor VIII deficiency; hemophilia B (Christmas disease) is factor IX. Both are X-linked recessive. (Heme/Onc slides)")

Q("o4", "cloze",
  "A nurse is teaching a student about hemophilia. Match each item to the correct fact.",
  [("Hemophilia A", "Factor VIII deficiency"),
   ("Hemophilia B (Christmas disease)", "Factor IX deficiency"),
   ("Inheritance", "X-linked recessive"),
   ("Key lab finding", "Prolonged PTT")],
  "Hemophilia A is factor VIII deficiency (most common) and hemophilia B, or Christmas disease, is factor IX. Both are X-linked recessive: affected males and carrier females, plus new mutations. Labs show a prolonged PTT (the intrinsic pathway) and low factor levels. (Heme/Onc slides)",
  extras=[("Prolonged PT only", "PT measures the extrinsic pathway; hemophilia prolongs the PTT.", None)],
  rows={"Hemophilia B (Christmas disease)": "A child is diagnosed with Christmas disease. Which deficiency should the nurse expect?"})

Q("o4", "sata",
  "A nurse is assessing a 3-year-old with hemophilia A. Which findings are consistent with the disorder? Select all that apply.",
  ["*Bleeding into a joint (hemarthrosis)",
   "*Nosebleeds (epistaxis)",
   "*Easy bruising",
   "*Blood in the urine (hematuria)",
   "*Prolonged bleeding after a procedure",
   ("Swelling of the hands and feet with fever", "Hand and foot swelling with fever is an early sign of sickle cell anemia.", "mixes sickle cell with hemophilia")],
  "Signs of hemophilia are spontaneous bleeding, hemarthrosis, deep tissue hemorrhage, epistaxis, easy bruising (ecchymosis), hematuria, and prolonged bleeding after procedures. It is usually noticed after circumcision or once the child becomes mobile and prone to injury. (Heme/Onc slides)")

Q("o4", "mc",
  "Parents ask when hemophilia is usually first noticed. Which response by the nurse is best?",
  ["*“Often after circumcision, or when the child starts moving around and bumping into things.”",
   ("“At about 6 months, with swollen hands and feet.”", "That is the timing and sign of sickle cell anemia.", "mixes sickle cell with hemophilia"),
   ("“At puberty, when hormone levels change.”", "Hemophilia shows early, with circumcision or mobility.", None),
   ("“On the newborn heel-prick screen at 24-48 hours.”", "The heel prick screens for inborn errors of metabolism such as PKU.", None)],
  "Hemophilia is usually noted after circumcision or once the child becomes mobile and active and prone to injury, when small traumas cause prolonged bleeding. (Heme/Onc slides)", kw="first noticed")

Q("o4", "tf",
  "A mother asks why her son, and not her daughter, has hemophilia. Hemophilia is X-linked recessive, so affected children are usually male.",
  (True, "Both hemophilias are X-linked recessive: affected males and carrier females.", None),
  "Hemophilia A and B are X-linked recessive: males are affected and females are usually carriers, although new mutations occur. (Heme/Onc slides)")

Q("o4", "mc",
  "A 5-year-old with hemophilia A has a swollen, painful knee after a fall. Which treatment should the nurse anticipate?",
  ["*Factor VIII replacement (recombinant factor VIII or DDAVP)",
   ("Aspirin for joint pain", "Aspirin is avoided in bleeding disorders.", "gives aspirin with bleeding"),
   ("Vitamin K injection", "Vitamin K is given to newborns; it does not replace factor VIII.", None),
   ("Factor IX concentrate", "Factor IX treats hemophilia B.", "swaps hemophilia A and B")],
  "The goal in hemophilia is to replace the missing clotting factor to control bleeding: factor VIII, DDAVP (desmopressin acetate) or recombinant factor VIII for hemophilia A, and factor IX concentrates for hemophilia B. Nursing also prevents and controls bleeding, limits joint involvement and pain, and gives support and home care teaching. (Heme/Onc slides)")

Q("o4", "mc",
  "A nurse is planning long-term care for a child with hemophilia who has repeated joint bleeds. Which complication is the nurse trying to prevent?",
  ["*Joint deformities and contractures",
   ("Acute chest syndrome", "Acute chest syndrome is a sickle cell complication.", "mixes sickle cell with hemophilia"),
   ("Cataracts", "Cataracts are a late sign of galactosemia.", None),
   ("Precocious puberty", "That is an endocrine disorder.", None)],
  "Complications of hemophilia are joint deformities and contractures from repeated hemarthrosis, internal hemorrhage, transfusion reactions, shock and death. Limiting joint involvement is part of the treatment plan. (Heme/Onc slides)", kw="long-term")

Q("o4", "tf",
  "A child is diagnosed with Christmas disease. Hemophilia B (Christmas disease) is a factor VIII deficiency.",
  (False, "Hemophilia B (Christmas disease) is a factor IX deficiency; factor VIII is hemophilia A.", "swaps hemophilia A and B"),
  "Hemophilia A (classic, most common) is factor VIII; hemophilia B (Christmas disease) is factor IX. True version: Christmas disease is a factor IX deficiency. (Heme/Onc slides)", kw="factor VIII")

# ---- o5 Leukemia: signs, diagnosis, chemotherapy, prognosis ----
Q("o5", "sata",
  "A nurse is assessing a 5-year-old with suspected acute lymphoblastic leukemia. Which findings support this diagnosis? Select all that apply.",
  ["*Pallor and fatigue",
   "*Bleeding gums and nosebleeds",
   "*Bruising and petechiae",
   "*Enlarged liver and spleen",
   "*Bone or joint pain",
   "*Fever",
   ("A rib hump", "A rib hump is scoliosis.", None)],
  "Leukemia is a malignant disease of the bone marrow and lymphatic system. Its signs follow from crowded-out marrow: pallor, anemia and fatigue (low RBCs), nosebleeds, bleeding gums, bruising and petechiae (low platelets), fever (infection), an enlarged liver and spleen, and joint or bone pain. (Heme/Onc slides)")

Q("o5", "order",
  "A child with leukemia is starting chemotherapy. Place the four phases of treatment in order.",
  ["Induction", "Consolidation", "Delayed intensification", "Maintenance of remission"],
  "Leukemia chemotherapy is given in four phases: induction, consolidation, delayed intensification and maintenance of remission. The goal is complete remission. (Heme/Onc slides)")

Q("o5", "mc",
  "A nurse is caring for four children newly diagnosed with ALL. Which child has the BEST prognosis?",
  ["*A 4-year-old with an initial WBC of 20,000 and Hgb of 11",
   ("A 14-year-old with an initial WBC of 80,000", "Age outside 2-10 and an initial WBC over 50,000 both worsen prognosis.", None),
   ("An 11-month-old with disease spread beyond the bone marrow", "Age under 2 and spread beyond the marrow both worsen prognosis.", None),
   ("A 6-year-old with an initial Hgb of 7", "An initial Hgb under 10 worsens prognosis.", None)],
  "Leukemia prognosis improves with age 2-10 at diagnosis, an initial WBC under 50,000, an initial Hgb over 10, disease confined to the bone marrow, and no B- or T-cell antigens. Survival is about 90% for lower-risk patients and 80% overall, but 15-20% may relapse after 1 year. (Heme/Onc slides)", kw="BEST prognosis", lp=True)

Q("o5", "mc",
  "Parents ask what the treatment for their child's leukemia is trying to achieve. Which response by the nurse is correct?",
  ["*“The goal is complete remission.”",
   ("“The goal is to shrink the tumor so it can be removed.”", "That describes solid tumors such as Wilms' or Ewing's sarcoma.", None),
   ("“The goal is to slow the disease, not remove it.”", "Chemotherapy aims for complete remission.", None),
   ("“The goal is to replace the missing clotting factor.”", "That is the goal in hemophilia.", None)],
  "Leukemia chemotherapy is given in four phases (induction, consolidation, delayed intensification, maintenance of remission) with the goal of complete remission. Additional treatments are antibiotics, transfusions, bone marrow or stem cell transplant, and colony-stimulating factors. (Heme/Onc slides)", kw="trying to achieve")

Q("o5", "tf",
  "A parent asks about relapse after leukemia treatment. About 15-20% of children may relapse after 1 year and need repeat treatment.",
  (True, "15-20% may relapse after 1 year and require repeat treatment.", None),
  "Overall leukemia survival is about 80% (90% for lower-risk patients), but 15-20% may relapse after 1 year and need repeat treatment. Honest information helps families plan for follow-up. (Heme/Onc slides)")

Q("o5", "mc",
  "A 6-year-old has a CBC suggesting leukemia. Which test should the nurse prepare the child for to confirm the diagnosis?",
  ["*Bone marrow test",
   ("Hemoglobin electrophoresis", "Electrophoresis diagnoses sickle cell anemia.", None),
   ("Abdominal CT for a kidney mass", "Abdominal CT is used for Wilms' tumor.", None),
   ("GH stimulation test", "That tests for growth hormone deficiency.", None)],
  "Leukemia is diagnosed with a bone marrow test, a CBC with manual differential and a reticulocyte count. The nurse prepares the child and family for the procedure and supports them emotionally. (Heme/Onc slides)")

Q("o5", "cloze",
  "A child receiving chemotherapy is ordered colony-stimulating factors. Match each medication to what it increases.",
  [("Epoetin alfa", "Red blood cells"), ("Neupogen (G-CSF)", "Neutrophils"), ("Neumega", "Platelets")],
  "Colony-stimulating factors stimulate the bone marrow to make specific cells: epoetin alfa raises RBCs, Neupogen raises neutrophils, and Neumega raises platelets. They help prevent or manage anemia, infection and bleeding during chemotherapy. (Heme/Onc slides)",
  extras=[("Factor VIII", "Factor VIII is a clotting factor replaced in hemophilia, not a colony-stimulating factor.", None)],
  rows={"Neupogen (G-CSF)": "A child with an ANC of 400 is started on Neupogen. Which blood cells is it meant to increase?"})

# ---- o6 Neutropenia, ANC and infection prevention ----
Q("o6", "mc",
  "A child receiving chemotherapy has a WBC of 2,000 cells/uL with 20% neutrophils and 5% bands. What is the absolute neutrophil count (ANC) in cells/uL?",
  ["*500",
   ("400", "400 leaves out the bands: you must add % neutrophils AND % bands.", None),
   ("50,000", "50,000 forgets to divide by 100.", None),
   ("100", "100 uses only the bands.", None)],
  "ANC = WBC x (% neutrophils + % bands) / 100. Here 2,000 x (20 + 5) / 100 = 2,000 x 25 / 100 = 500 cells/uL. An ANC of 500 is at the line between moderate (500-1,000) and severe (under 500) neutropenia. (Heme/Onc slides)",
  num={"answer": 500, "unit": "cells/uL", "setup": "ANC = WBC x (% neutrophils + % bands) / 100 = 2,000 x (20 + 5) / 100 = 500.",
       "wrong": {"400": "You left out the bands: add 20% + 5% first.", "50000": "You forgot to divide by 100.", "100": "You used only the bands.", "25": "25 is the percent; multiply by the WBC and divide by 100."}}, lp=True)

Q("o6", "mc",
  "A 9-year-old on chemotherapy has a WBC of 4,200 cells/uL with 30% neutrophils and 10% bands. What is the ANC in cells/uL?",
  ["*1,680",
   ("1,260", "1,260 leaves out the bands.", None),
   ("168,000", "168,000 forgets to divide by 100.", None),
   ("420", "420 uses only the bands.", None)],
  "ANC = WBC x (% neutrophils + % bands) / 100 = 4,200 x (30 + 10) / 100 = 4,200 x 40 / 100 = 1,680 cells/uL. That is above the mild range (1,000-1,500), but the child is still watched closely during chemotherapy. (Heme/Onc slides)",
  num={"answer": 1680, "unit": "cells/uL", "setup": "4,200 x (30 + 10) / 100 = 4,200 x 40 / 100 = 1,680.",
       "wrong": {"1260": "You left out the bands: add 30% + 10% first.", "168000": "You forgot to divide by 100.", "420": "You used only the bands."}})

Q("o6", "mc",
  "A child's ANC is 450 cells/uL. How should the nurse classify this result?",
  ["*Severe neutropenia",
   ("Moderate neutropenia", "Moderate is 500-1,000; 450 is under 500.", "misplaces the ANC cutoffs"),
   ("Mild neutropenia", "Mild is 1,000-1,500.", "misplaces the ANC cutoffs"),
   ("Normal", "A normal ANC is well above 1,500.", None)],
  "ANC levels: mild neutropenia 1,000-1,500, moderate 500-1,000 (common with chemotherapy), severe under 500 cells/uL. The lower the ANC, the higher the infection risk, so severe neutropenia calls for strict neutropenic precautions. (Heme/Onc slides)", kw="450", lp=True)

Q("o6", "sata",
  "A child with leukemia has severe neutropenia. Which neutropenic precautions should the nurse implement? Select all that apply.",
  ["*A private room",
   "*Strict handwashing",
   "*Restrict visitors who have infections",
   "*Meticulous IV and central line care",
   "*Give Neupogen (G-CSF) as ordered",
   ("Allow a sibling with a cold to visit while wearing a mask", "Visitors with infections are restricted.", None),
   ("Take rectal temperatures for accuracy", "Rectal temperatures are avoided; they can cause bleeding and injure the mucosa.", "takes rectal temps on a chemo patient")],
  "Neutropenic precautions: restrict visitors with infections, a private room, strict handwashing, meticulous IV care, use of central lines, protecting the skin, and giving G-CSF (Neupogen). Each one either keeps germs away or helps the marrow make more neutrophils. (Heme/Onc slides)")

Q("o6", "mc",
  "A 7-year-old with leukemia has an ANC of 300 cells/uL. Which action is the priority?",
  ["*Place the child in a private room and enforce strict handwashing",
   ("Take the child to the playroom to play with other children", "Group play exposes a severely neutropenic child to infection.", None),
   ("Give a rectal acetaminophen suppository for comfort", "Rectal routes are avoided; they risk bleeding and mucosal injury.", "takes rectal temps on a chemo patient"),
   ("Let a visiting cousin with a sore throat sit at the bedside", "Visitors with infections are restricted.", None)],
  "An ANC under 500 is severe neutropenia, and infection is the greatest threat. The nurse uses neutropenic precautions: private room, strict handwashing, restricted sick visitors, meticulous IV care, skin protection and Neupogen as ordered. (Heme/Onc slides)", kw="priority")

# ---- o7 Bleeding and nutrition during chemotherapy ----
Q("o7", "mc",
  "A child with leukemia has a platelet count of 20,000 cells/uL. Which action by the nurse requires intervention?",
  ["*Taking a rectal temperature",
   ("Offering a soft toothbrush", "This is a correct bleeding precaution.", None),
   ("Drawing labs from the central line", "Using central lines avoids skin punctures.", None),
   ("Giving an electric razor to the teen", "This is a correct bleeding precaution.", None)],
  "Bleeding precautions with low platelets: avoid skin punctures (use central lines), avoid aspirin, use a soft toothbrush and an electric razor, no rectal temperatures, no nose blowing, and give platelets, FFP, PRBCs and Neumega as ordered. A rectal thermometer can tear fragile mucosa and cause bleeding. (Heme/Onc slides)", kw="requires intervention", lp=True)

Q("o7", "sata",
  "A child receiving chemotherapy has thrombocytopenia. Which bleeding precautions should the nurse teach? Select all that apply.",
  ["*Use a soft toothbrush",
   "*Use an electric razor",
   "*Avoid aspirin",
   "*No rectal temperatures",
   "*Do not blow the nose",
   ("Give ibuprofen or aspirin for fever", "Aspirin is avoided with low platelets.", "gives aspirin with bleeding"),
   ("Give the antiemetic as an IM injection", "Skin punctures are avoided; central lines are used instead.", None)],
  "Interventions to prevent or manage bleeding: avoid skin punctures (central lines), avoid aspirin, soft toothbrush, electric razor, no rectal temps, don't blow the nose, and give platelets, FFP, PRBCs or Neumega. Each one protects skin and mucosa that bleed easily when platelets are low. (Heme/Onc slides)")

Q("o7", "mc",
  "A child is about to receive chemotherapy and is worried about vomiting. Which nursing action is best?",
  ["*Give the antiemetic before the chemotherapy starts",
   ("Give the antiemetic only if the child vomits", "Antiemetics are given BEFORE chemotherapy.", "waits to give antiemetic"),
   ("Serve three large meals to keep up calories", "Small, frequent meals are recommended.", None),
   ("Offer spicy, crunchy snacks", "Soft, smooth foods are recommended, especially with mucositis.", None)],
  "Nutrition interventions during chemotherapy: antiemetics before chemotherapy, small frequent meals, favorite foods, soft and smooth foods, nutritious snacks, and tube feedings as needed. Preventing nausea is easier than stopping it. (Heme/Onc slides)", kw="about to receive")

Q("o7", "tf",
  "A nurse is preparing a child for chemotherapy. Antiemetics should be given before the chemotherapy starts.",
  (True, "Antiemetics are given before chemotherapy.", "waits to give antiemetic"),
  "To improve nutrition during chemotherapy, antiemetics are given before chemotherapy, with small, frequent, soft and favorite foods and nutritious snacks; tube feedings are used as needed. (Heme/Onc slides)")

# ---- o8 Wilms' tumor ----
Q("o8", "mc",
  "A 3-year-old is admitted with suspected Wilms' tumor. Which action by a student nurse requires the nurse to intervene?",
  ["*Palpating the abdomen to measure the size of the mass",
   ("Checking the child's blood pressure", "BP is monitored because it can be elevated.", None),
   ("Bathing the child gently without pressing on the abdomen", "This is correct: avoid manipulating the abdomen.", None),
   ("Posting a “Do not palpate the abdomen” sign", "This is correct and protects the child.", None)],
  "With Wilms' tumor, DO NOT palpate the abdomen, because cancer cells can spread. Care is taken not to manipulate the abdomen during bathing and handling. Surgery removes the tumor, and chemotherapy may begin before surgery. (Heme/Onc slides)", kw="requires the nurse to intervene", lp=True)

Q("o8", "sata",
  "A nurse is assessing a 4-year-old with Wilms' tumor. Which findings should the nurse expect? Select all that apply.",
  ["*A lump in the abdomen near the waistband",
   "*Elevated blood pressure",
   "*Pain at the site",
   "*Fever",
   ("Bone pain and swelling at the distal femur", "That suggests osteosarcoma.", None),
   ("Bleeding into the joints", "Hemarthrosis is hemophilia.", None)],
  "Wilms' tumor is a kidney tumor that originates in fetal development and may affect one or both kidneys. It is usually found at 3-4 years as a lump in the abdomen or waistband area, with pain at the site, possible fever, and elevated BP from the kidney's renin-angiotensin function. (Heme/Onc slides)")

Q("o8", "tf",
  "A child is diagnosed with Wilms' tumor. Chemotherapy may begin before the tumor is surgically removed.",
  (True, "For Wilms' tumor, chemotherapy may begin before surgery.", None),
  "Wilms' tumor requires surgery to remove the tumor, and chemotherapy may begin before surgery. Until then the abdomen is not palpated. (Heme/Onc slides)")

# ---- o9 Ewing's sarcoma and osteosarcoma ----
Q("o9", "cloze",
  "A nurse is comparing childhood cancers. Match each description to the cancer.",
  [("Bone cancer most common in the pelvis, ribs or middle of long bones; chemotherapy comes first", "Ewing's sarcoma"),
   ("Bone cancer at the ends of fast-growing bones near the knee; limb-salvage surgery", "Osteosarcoma"),
   ("Kidney tumor found as an abdominal lump at 3-4 years", "Wilms' tumor"),
   ("Malignant disease of the bone marrow and lymphatic system", "Leukemia")],
  "Ewing's sarcoma starts in bone, most often the pelvis, chest wall or middle of long bones; it is the second most common pediatric bone cancer and is treated with chemotherapy first, then surgery, chemotherapy and radiation. Osteosarcoma develops in fast-growing bone ends around the knee, distal femur or proximal humerus, mostly in teens, and surgery tries to save the limb. Wilms' tumor is a kidney tumor; leukemia is cancer of the marrow and lymphatic system. (Heme/Onc slides)",
  rows={"Bone cancer most common in the pelvis, ribs or middle of long bones; chemotherapy comes first": "A 12-year-old has a painful, warm swelling over a rib, and the plan is chemotherapy first, then surgery. Which cancer does this fit?"})

Q("o9", "mc",
  "A 15-year-old reports bone pain and swelling. Where should the nurse expect an osteosarcoma to MOST often develop?",
  ["*In the bones around the knee, such as the distal femur",
   ("In the middle of the long bones and the pelvis", "Pelvis and mid-long-bone are typical of Ewing's sarcoma.", "swaps Ewing's and osteosarcoma"),
   ("In the kidney", "A kidney tumor is Wilms' tumor.", None),
   ("In the skull", "The skull is not a listed site.", None)],
  "Osteosarcoma is the most common cancer in areas of bone that grow quickly, such as the ends of the leg and arm bones; most develop around the knee, the distal femur, or the proximal humerus, and it is most often seen in teens. Ewing's sarcoma, by contrast, favors the pelvis, chest wall and middle of the long bones. (Heme/Onc slides)", kw="MOST often")

Q("o9", "mc",
  "A 13-year-old is diagnosed with Ewing's sarcoma of the pelvis. Which treatment should the nurse expect FIRST?",
  ["*Chemotherapy",
   ("Surgery to remove the tumor", "Surgery comes several weeks after chemotherapy for Ewing's sarcoma.", "swaps Ewing's and osteosarcoma"),
   ("Radiation alone", "Radiation follows surgery along with continued chemotherapy.", None),
   ("Bone graft for limb salvage", "Limb-salvage surgery is the focus in osteosarcoma.", "swaps Ewing's and osteosarcoma")],
  "For Ewing's sarcoma, chemotherapy is the first treatment, then surgery several weeks later, followed by continued chemotherapy and radiation; it can recur. For osteosarcoma the ideal is biopsy and surgical removal at the same time, with limb salvage. (Heme/Onc slides)", kw="FIRST", lp=True)

Q("o9", "tf",
  "A parent asks what caused her teen's osteosarcoma. Osteosarcoma is caused mainly by environmental exposures.",
  (False, "Osteosarcoma is caused by gene mutations, not environmental causes.", None),
  "Osteosarcoma is caused by gene mutations and not by environmental causes; tumors are graded by their appearance under the microscope. True version: osteosarcoma is caused by gene mutations. (Heme/Onc slides)", kw="environmental")

Q("o9", "mc",
  "A 16-year-old with osteosarcoma of the distal femur asks about surgery. Which statement by the nurse describes the goal?",
  ["*“The goal is to remove all of the cancer while saving the leg if possible.”",
   ("“The leg is always amputated with osteosarcoma.”", "Limb salvage is the goal; a prosthesis is needed only if the limb cannot be spared.", None),
   ("“Surgery is delayed until chemotherapy shrinks the tumor away completely.”", "Ideally biopsy and removal happen together.", None),
   ("“Surgery is only to take a biopsy.”", "Surgery removes the tumor too.", None)],
  "In osteosarcoma, biopsy and surgical removal ideally happen at the same time by an orthopedic surgeon. The goal is to remove all the cancer while salvaging the limb, sparing tendons, nerves and vessels, with bone grafts; a prosthesis is used if the limb cannot be spared. Rehabilitation can be challenging. (Heme/Onc slides)", kw="goal")
