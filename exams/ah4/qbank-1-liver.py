# HEPATITIS and CIRRHOSIS / LIVER FAILURE  (sources: Hepatitis & Cirrhosis slides, Jeopardy review, slide practice questions)

# ---- h1 Hepatitis: causes, transmission, manifestations, labs ----
Q("h1", "mc",
  "In reviewing diagnostic results of a patient with suspected hepatitis, the nurse correlates which result as consistent with hepatitis A?",
  ["*Presence of IgM anti-HAV",
   ("Prolonged prothrombin time (PT)", "A prolonged PT reflects reduced clotting-factor production in liver injury of any cause; it does not identify hepatitis A.", None),
   ("Decreased white blood cell count", "A low WBC count is not the marker that identifies hepatitis A.", None),
   ("Detectable serum HBV DNA", "Detectable HBV DNA (with persistently elevated ALT and AST) diagnoses chronic hepatitis B.", "mixes up hepatitis A and B markers")],
  "The most definitive diagnosis of hepatitis A is a blood test for IgM anti-HAV. The type of hepatitis is identified by a specific serologic profile, while chronic hepatitis B is diagnosed by detectable HBV DNA with persistently elevated ALT and AST. Liver enzymes, bilirubin, ammonia, albumin and coagulation studies show how much the liver is affected, not which virus caused it. (slide practice question)", kw="hepatitis A")

Q("h1", "sata",
  "A 34-year-old client is admitted with acute hepatitis. Which findings should the nurse expect? Select all that apply.",
  ["*Right upper quadrant abdominal pain",
   "*Jaundice of the skin and sclera",
   "*Clay-colored stools",
   "*Dark amber urine",
   "*Pruritus",
   ("Asterixis (flapping tremor)", "Asterixis is hepatic encephalopathy, seen only with severe disease (cirrhosis), not expected in acute hepatitis.", "expects late cirrhosis signs in acute hepatitis"),
   ("Pale, light-yellow urine", "Urine turns DARK amber because conjugated bilirubin is excreted in it.", None)],
  "Hepatitis is inflammation of liver cells. The inflamed liver cannot metabolize and excrete bilirubin, which causes jaundice, clay-colored stools and dark amber urine; bile salts build up and cause itching; and the swollen liver causes RUQ pain and hepatomegaly. Flu-like symptoms (malaise, fever, nausea, vomiting) are common. Encephalopathy and bleeding appear only with severe disease. (Hepatitis & Cirrhosis slides)")

Q("h1", "mc",
  "A food handler is diagnosed with hepatitis A. Which teaching about transmission is MOST important?",
  ["*Wash hands well after using the toilet and before eating, because hepatitis A spreads by the fecal-oral route",
   ("Avoid sharing needles, because hepatitis A spreads mainly through blood", "Blood and body-fluid spread is the route for hepatitis B and C.", "mixes up hepatitis routes"),
   ("Use condoms, because hepatitis A is spread mainly by sexual contact", "Body-fluid spread is the main route for B and C; A and E are fecal-oral.", "mixes up hepatitis routes"),
   ("No precautions are needed once jaundice appears", "Hand hygiene continues; the route of transmission is part of discharge teaching.", None)],
  "Hepatitis A and E spread by the fecal-oral route (contaminated water or food such as shellfish), while B and C spread through blood and body fluids. Teaching includes good hand hygiene before and after meals and after using the bathroom, safe water and sewage, and the hepatitis A vaccine for food handlers, healthcare workers, childcare workers and travelers. (Hepatitis & Cirrhosis slides)", kw="hepatitis A")

Q("h1", "cloze",
  "A nurse is teaching about viral hepatitis. Match each item to the correct fact.",
  [("Hepatitis A and E", "Fecal-oral route"), ("Hepatitis B and C", "Blood and body fluids"),
   ("Most common reason for liver transplant", "Hepatitis C-related cirrhosis"), ("Vaccine recommended for everyone", "Hepatitis B")],
  "Hepatitis A and E spread fecal-orally and B and C through blood and body fluids. Hepatitis C-related cirrhosis is the most common reason for liver transplantation. The hepatitis B vaccine is recommended for all children and for adults at risk, and the hepatitis A vaccine (2 doses, 6-12 months apart) for those at risk. (Hepatitis & Cirrhosis slides)",
  extras=[("Airborne droplets", "Hepatitis is not spread by airborne droplets.", None)],
  rows={"Hepatitis B and C": "A client asks how hepatitis C is spread. Which route should the nurse teach?"})

Q("h1", "mc",
  "A client with chronic hepatitis B becomes confused and drowsy, and new bruises appear without injury. How should the nurse interpret these findings?",
  ["*They are ominous signs that the liver is failing and need immediate follow-up",
   ("They are expected flu-like symptoms of hepatitis", "Fatigue and flu-like symptoms are expected; confusion and non-traumatic bruising are NOT.", "treats ominous signs as expected"),
   ("They are side effects of the hepatitis B vaccine", "These findings point to liver failure, not a vaccine reaction.", None),
   ("They show that antiviral therapy is working", "Working therapy improves symptoms and labs; these are worsening signs.", None)],
  "The #1 cue in hepatitis is that it is worsening into cirrhosis: LOC changes from hepatic encephalopathy (ammonia) and bleeding tendencies such as ecchymosis, petechiae or non-traumatic bruising. Fatigue, fever and some liver tenderness are expected, but altered thinking from high ammonia is NOT expected; it is an ominous sign that the liver is failing. (Hepatitis & Cirrhosis slides)", kw="confused and drowsy", lp=False)

Q("h1", "tf",
  "A client with hepatitis has a markedly elevated ALT and AST. Elevated liver enzymes mean liver cells are injured and the enzymes have entered the bloodstream.",
  (True, "Elevated ALT and AST mean liver injury; the enzymes leak into the blood.", None),
  "Liver enzymes (AST, ALT) rise because injured liver cells release them into the bloodstream; they can also rise with hepatotoxins, so serial measurements track progress. Bilirubin and ammonia rise, albumin falls, PT and PTT are prolonged, and platelets drop as liver function worsens. (Hepatitis & Cirrhosis slides)")

Q("h1", "tf",
  "A nurse is reviewing labs for a client with hepatitis. Serum albumin is expected to be elevated.",
  (False, "Albumin is DECREASED: the liver packages protein, and malnutrition can also lower it.", None),
  "In hepatitis the liver's ability to make proteins and clotting factors is limited, so albumin decreases, PT and PTT are prolonged and platelets fall, while AST, ALT, bilirubin and ammonia rise. True version: serum albumin is decreased. (Hepatitis & Cirrhosis slides)", kw="elevated")

# ---- h2 Hepatitis: treatment, diet, medications, transplant ----
Q("h2", "mc",
  "A client with hepatitis is nauseated and the provider asks which antiemetic the nurse would prefer. Which medication is safest?",
  ["*Metoclopramide",
   ("Prochlorperazine (Compazine)", "Phenothiazines such as prochlorperazine are metabolized by the liver and should not be used.", "gives liver-metabolized phenothiazines"),
   ("Promethazine (Phenergan)", "Promethazine is a phenothiazine metabolized by the liver and should not be used.", "gives liver-metabolized phenothiazines"),
   ("Ondansetron at full high doses", "Ondansetron, if given, is at a lower dose (8 mg/day) because of the liver.", None)],
  "Antiemetics relieve the prolonged nausea of hepatitis, but drugs metabolized by the liver are avoided. The phenothiazines prochlorperazine and promethazine should not be used; metoclopramide is the safest and most commonly used, and ondansetron, if used, is given at a lower dose (8 mg/day). (Hepatitis & Cirrhosis slides)", kw="safest", lp=True)

Q("h2", "mc",
  "The nurse taught a client with hepatitis about self-care at home. Which statement indicates a need for further teaching?",
  ["*“I'll take acetaminophen for my aches since it's gentle on the stomach.”",
   ("“I'll eat small, frequent meals.”", "This is correct: small frequent meals help appetite and glycogen stores.", None),
   ("“I'll choose low-fat foods with lots of fruits, vegetables and whole grains.”", "This is correct: a low-fat diet, because bile is not produced normally.", None),
   ("“I'll balance walking with rest periods.”", "This is correct: rest decreases metabolic demand; activity maintains strength.", None)],
  "Nothing liver-toxic: no alcohol and no acetaminophen, an OTC hepatotoxin. The hepatitis diet is low fat and high in fruits, vegetables and whole grains, with good hydration and small frequent meals; caffeine is avoided (dehydration). Activity is balanced with rest because rest decreases metabolic demands on the liver. (Hepatitis & Cirrhosis slides)", kw="further teaching", lp=True)

Q("h2", "sata",
  "A client is being treated for chronic hepatitis C. Which statements about treatment should the nurse include? Select all that apply.",
  ["*Oral antiviral agents are taken daily for about a year for viral suppression",
   "*Interferon injections, if used, are given weekly for 6-12 months",
   "*Liver function tests are monitored over time to check the response",
   "*Avoid alcohol",
   ("Antiviral therapy cures hepatitis in 1 week", "Oral antivirals are taken daily for about a year.", None),
   ("Strict bedrest is required until labs normalize", "There are no activity restrictions; activity is balanced with rest.", None)],
  "Chronic hepatitis B or C is treated with oral antiviral agents daily for a year (few side effects) or pegylated interferon injections weekly for 6-12 months (flu-like side effects, depression, headache, fatigue, thyroid issues), with serial LFTs to track response. Teaching covers avoiding hepatotoxins such as alcohol and acetaminophen. (Hepatitis & Cirrhosis slides)")

Q("h2", "mc",
  "A client received a liver transplant 6 days ago for hepatitis C cirrhosis. Which finding requires immediate follow-up?",
  ["*Fever, RUQ pain, tachycardia and new jaundice",
   ("Incisional soreness controlled with analgesics", "Controlled incisional pain is expected after surgery.", None),
   ("Taking the prescribed immunosuppressant on time", "This is correct care, not a problem.", None),
   ("Asking about the diet at discharge", "A teaching question is not a warning sign.", None)],
  "Rejection after liver transplant usually occurs between days 4 and 10: fever, RUQ pain, tachycardia, changes in bile and jaundice. Immunosuppressants such as cyclosporine lower rejection risk but raise infection risk, and about 80% of patients develop at least one infection in the first year. (Hepatitis & Cirrhosis slides)", kw="6 days ago")

Q("h2", "tf",
  "A nurse is teaching a client with hepatitis about activity. Clients with hepatitis must stay on strict bedrest.",
  (False, "There are no activity restrictions; activity is balanced with rest periods.", None),
  "There are no activity restrictions in hepatitis, but rest periods help with fatigue and decrease metabolic demand on the liver, while walking maintains strength and prevents complications of immobility. True version: hepatitis clients balance activity with rest. (Hepatitis & Cirrhosis slides)", kw="strict bedrest")

Q("h2", "tf",
  "A client with hepatitis asks about itching. Oatmeal baths, moisturizers and antihistamines can help relieve the itching.",
  (True, "Itching from bile salts and jaundice is eased with oatmeal baths, moisturizers and antihistamines.", None),
  "Pruritus in hepatitis comes from bile salts and toxins building up with jaundice. Oatmeal baths, moisturizers and antihistamines relieve it. (Hepatitis & Cirrhosis slides)")

# ---- c1 Cirrhosis: pathophysiology, risk factors, manifestations ----
Q("c1", "mc",
  "A client asks what cirrhosis does to the liver. Which explanation by the nurse is accurate?",
  ["*“Liver cells are destroyed and replaced by scar tissue, which blocks blood flow through the liver and raises pressure in the portal vein.”",
   ("“The liver becomes inflamed for a few weeks and then fully heals.”", "That describes acute hepatitis; cirrhosis is scarring that does not heal.", "confuses hepatitis and cirrhosis"),
   ("“The liver makes too much albumin.”", "Albumin FALLS in cirrhosis.", None),
   ("“The thyroid stops making hormone.”", "That describes hypothyroidism.", None)],
  "Cirrhosis is cell destruction and fibrosis (scarring) of hepatic tissue; damaged cells regenerate into nodules surrounded by fibrous tissue, which impedes blood supply and causes portal hypertension. Portal hypertension leads to peripheral edema and ascites, shunting of blood around the liver (less filtering, so ammonia rises and vitamin K falls), and esophageal varices, hemorrhoids and abdominal veins. (Jeopardy review)", lp=True)

Q("c1", "sata",
  "A nurse is taking a history from a client newly diagnosed with cirrhosis. Which findings are risk factors? Select all that apply.",
  ["*Hepatitis C infection",
   "*Long-term alcohol use",
   "*Chronic biliary obstruction or cholangitis",
   "*Nonalcoholic fatty liver disease",
   ("Hypothyroidism", "Hypothyroidism is not a listed cirrhosis risk factor.", None),
   ("Seasonal allergic rhinitis", "Hay fever is not a cirrhosis risk factor.", None)],
  "Risk factors for cirrhosis are viruses (hepatitis C most common), alcohol (Laennec's cirrhosis), biliary disease (chronic obstruction and cholangitis), and fat in liver cells (NAFLD, fat without damage; NASH, fat with inflammation and cell damage). (Jeopardy review)", lp=True)

Q("c1", "sata",
  "A nurse is assessing a client with advanced cirrhosis. Which findings are consistent with the disease? Select all that apply.",
  ["*Increased abdominal girth",
   "*Petechiae and ecchymosis",
   "*Spider angiomas and enlarged veins on the abdomen",
   "*Palmar erythema (liver palms)",
   "*Asterixis (flapping tremor)",
   ("Bradycardia with cold intolerance", "Bradycardia and cold intolerance are hypothyroidism.", None),
   ("Pink, rosy skin color", "Cirrhosis causes jaundice (yellow skin), not pink skin.", None)],
  "Cirrhosis manifestations: shortness of breath (ascites, pleural effusion), jaundice with clay stools and amber urine, increased abdominal girth, pain and bloating, an enlarged spleen, petechiae and ecchymosis, vascular spiders and enlarged abdominal veins, liver palms, hemorrhoids, and changes in LOC and motor function with asterixis. (Hepatitis & Cirrhosis slides)")

Q("c1", "mc",
  "A client with cirrhosis has yellow skin and sclera. Which lab value explains this finding?",
  ["*Elevated bilirubin",
   ("Elevated albumin", "Albumin is low in cirrhosis and does not cause jaundice.", None),
   ("Low ammonia", "Ammonia is HIGH in cirrhosis and causes encephalopathy, not jaundice.", None),
   ("Low TSH", "TSH is a thyroid lab.", None)],
  "The skin color change in cirrhosis is jaundice (yellow), caused by elevated bilirubin that the failing liver cannot excrete. The same problem causes clay-colored stools and dark amber urine. (Jeopardy review)", kw="yellow", lp=True)

Q("c1", "tf",
  "A nurse is reviewing cirrhosis risk factors. Hepatitis C is the most common viral cause of cirrhosis.",
  (True, "Viruses, hepatitis C most common, are a leading risk factor.", None),
  "Cirrhosis risk factors are viruses (hepatitis C most common), alcohol (Laennec's), biliary disease and fatty liver (NAFLD, NASH). Hepatitis C-related cirrhosis is also the most common reason for liver transplant. (Hepatitis & Cirrhosis slides)")

Q("c1", "tf",
  "A client with cirrhosis has a low blood pressure. In cirrhosis, blood pressure can only be elevated, never low.",
  (False, "BP may be high from fluid excess OR low from fluid shifting out of the vessels because of low albumin.", None),
  "In cirrhosis, BP may be elevated from fluid volume excess, but it may be low because fluid shifts out of the vascular space when low albumin lowers oncotic pressure. True version: BP can be high or low in cirrhosis. (Hepatitis & Cirrhosis slides)", kw="only be elevated")

# ---- c2 Ascites, diuretics, paracentesis, liver biopsy ----
Q("c2", "mc",
  "A client with cirrhosis has ascites and peripheral edema. To what level should the nurse expect dietary sodium to be restricted?",
  ["*Less than 2 grams per day",
   ("Less than 6 grams per day", "The restriction is under 2 g per day.", None),
   ("No sodium restriction is needed", "Sodium is restricted to limit fluid accumulation.", None),
   ("Less than 10 grams per day", "That is not a restriction; the limit is under 2 g per day.", None)],
  "Sodium is restricted to less than 2 grams a day to decrease ascites and peripheral edema, because sodium holds water. Diuretics (spironolactone and furosemide) and paracentesis are the other ascites interventions. (Jeopardy review)", lp=True)

Q("c2", "mc",
  "A client with cirrhosis has new abdominal distention. What is the MOST likely cause?",
  ["*Ascites from portal hypertension and low albumin",
   ("Constipation from hypothyroidism", "That is a thyroid problem, not the cirrhosis cause.", None),
   ("A full bladder", "A full bladder does not explain the cirrhosis distention.", None),
   ("Excess thyroid hormone", "That is hyperthyroidism.", None)],
  "The most likely cause of abdominal distention in cirrhosis is ascites, the accumulation of protein-rich fluid in the abdominal cavity. Portal hypertension pushes fluid out and low albumin cannot hold it in the vessels; over 500 mL increases girth and causes pain and bloating. (Jeopardy review)", kw="MOST likely", lp=True)

Q("c2", "sata",
  "A client with cirrhosis is scheduled for a paracentesis. Which actions should the nurse take BEFORE the procedure? Select all that apply.",
  ["*Obtain baseline vital signs",
   "*Measure baseline abdominal girth",
   "*Assess baseline bowel sounds",
   "*Ensure a patent IV",
   "*Have the client void",
   ("Fill the bladder with fluids so it is easy to see", "The client VOIDS before the procedure so the bladder is not punctured.", "fills the bladder before paracentesis")],
  "Before paracentesis: baseline VS, weight, abdominal girth and bowel sounds (for comparison afterward), patent IV access, and have the client void to shrink the bladder so it is not punctured. During the procedure, watch for hypovolemia (pallor, diaphoresis, low BP, tachycardia). (Jeopardy review)", kw="BEFORE", lp=True)

Q("c2", "mc",
  "A client is 1 hour post-paracentesis. Which finding requires immediate follow-up?",
  ["*Blood in the urine",
   ("Abdominal girth smaller than baseline", "Decreasing girth is the expected outcome.", None),
   ("Vital signs stable and close to baseline", "Stable VS are expected.", None),
   ("Mild soreness at the puncture site", "Mild soreness is expected.", None)],
  "After paracentesis, monitor VS every 15 minutes for 1-2 hours, compare girth to baseline (it should decrease), and watch for complications: hematuria means a punctured bladder; severe abdominal pain, changed bowel sounds or fever can mean peritonitis; and bleeding from the site. (Jeopardy review)", kw="immediate follow-up", lp=True)

Q("c2", "mc",
  "A client is returning from a liver biopsy. Which position is appropriate immediately after the procedure?",
  ["*Bedrest, lying on the right side or with a sandbag over the biopsy site",
   ("Ambulate in the hallway right away", "Clients stay on bedrest for several hours after biopsy.", None),
   ("Lying on the left side", "The client lies on the RIGHT side, over the biopsy site.", "wrong side after liver biopsy"),
   ("High Fowler's sitting in a chair", "Bedrest with pressure on the site is required.", None)],
  "After a liver biopsy the client stays on bedrest for several hours (as the provider specifies), with a 5- to 10-lb sandbag over the site or positioned on the right side, which presses the liver against the site. The risk of bleeding and hypotension is high, so the nurse monitors closely. (Jeopardy review)", kw="immediately after", lp=True)

Q("c2", "sata",
  "A client had a liver biopsy 30 minutes ago. Which findings indicate bleeding the nurse must report? Select all that apply.",
  ["*Tachycardia",
   "*Hypotension",
   "*Decreased level of consciousness",
   ("Blood pressure at baseline", "A stable BP is reassuring.", None),
   ("Pain of 2/10 at the site", "Mild site pain is expected.", None)],
  "After liver biopsy the nurse monitors for signs of severe bleeding: tachycardia, hypotension and a decreased level of consciousness (any or all). The liver is very vascular, so bleeding can be rapid. (Jeopardy review)", lp=True)

Q("c2", "mc",
  "A client with cirrhosis is started on spironolactone and furosemide. Which outcome shows the medications are working?",
  ["*Decreasing abdominal girth and daily weight",
   ("Rising potassium after starting both drugs", "The goal is fluid removal; electrolytes are monitored for imbalances, not used as the goal.", None),
   ("More episodes of confusion", "Confusion means rising ammonia, not diuretic success.", None),
   ("Increased peripheral edema", "Edema should decrease.", None)],
  "Spironolactone and furosemide are given together for ascites and edema in cirrhosis. Success shows as falling weight and girth. Electrolytes are replaced as needed (potassium can be low from vomiting, diarrhea, diuretics or diet), and the outcomes are stable VS, stable weight and decreased girth. (Hepatitis & Cirrhosis slides)", kw="working")

Q("c2", "tf",
  "A client with cirrhosis and ascites is short of breath. Elevating the head of the bed helps breathing by decreasing pressure on the diaphragm.",
  (True, "Elevating the HOB eases pressure from ascites on the diaphragm.", None),
  "Cirrhosis nursing care includes elevating the head of the bed to ease breathing (ascites pushes on the diaphragm) and elevating the legs while floating the heels to reduce dependent edema without pressure injury. (Hepatitis & Cirrhosis slides)")

# ---- c3 Esophageal varices and bleeding risk ----
Q("c3", "mc",
  "In a patient with cirrhosis, the nursing diagnosis “risk for injury and bleeding related to prolonged clotting factors” is most appropriate related to which disorder?",
  ["*Vitamin K deficiency",
   ("Pruritus", "Itching comes from bile salts, not clotting problems.", None),
   ("Hyponatremia", "Hyponatremia comes from hemodilution and hepatorenal syndrome.", None),
   ("Ascites", "Ascites is fluid in the abdomen, not a clotting problem.", None)],
  "Patients with cirrhosis make fewer bile salts. Vitamin K is fat soluble and needs bile salts to be absorbed, and the liver needs vitamin K to make clotting factors, so cirrhosis causes vitamin K deficiency and prolonged clotting. Shunting of blood around the liver also decreases vitamin K. (slide practice question)", kw="prolonged clotting factors", lp=True)

Q("c3", "sata",
  "A nurse is caring for a client with cirrhosis who is at risk of bleeding. Which assessments and labs should the nurse monitor? Select all that apply.",
  ["*Petechiae and ecchymosis not caused by trauma",
   "*PT and INR",
   "*PTT",
   "*Platelet count",
   ("TSH and free T4", "Thyroid labs do not track bleeding risk.", None),
   ("CD4 count", "CD4 tracks HIV.", None)],
  "Cirrhosis raises bleeding risk because shunted blood decreases filtering and vitamin K, causing coagulopathy. The nurse looks for petechiae and ecchymosis not caused by trauma and monitors PT, INR, PTT and platelets. (Jeopardy review)", lp=True)

Q("c3", "mc",
  "A client with cirrhosis has esophageal varices. Which medication may be ordered to prevent the varices from bleeding?",
  ["*A beta-adrenergic blocker such as metoprolol",
   ("Acetaminophen", "Acetaminophen is hepatotoxic and does not lower portal pressure.", None),
   ("Levothyroxine", "Levothyroxine treats hypothyroidism.", None),
   ("Epinephrine", "Epinephrine is for anaphylaxis.", None)],
  "Esophageal varices are caused by portal hypertension. Beta-adrenergic blockers (-lol drugs such as metoprolol) lower portal pressure to prevent bleeding; if the client actively hemorrhages despite therapy, the beta blocker is held. Endoscopic banding or sclerotherapy treats the varices directly. (Jeopardy review)", lp=True)

Q("c3", "mc",
  "A client with esophageal varices is actively hemorrhaging despite treatment and is receiving a scheduled beta blocker. Which action should the nurse take with the beta blocker?",
  ["*Hold the beta blocker and notify the provider",
   ("Double the next beta-blocker dose", "Increasing it would worsen hypotension during hemorrhage.", None),
   ("Give it as scheduled", "With active hemorrhage the beta blocker is held.", "gives beta blocker during hemorrhage"),
   ("Give it by IV push instead", "The beta blocker is held, not given another way.", None)],
  "Beta-adrenergic blockers are used short term to prevent variceal bleeding by lowering portal pressure, but if the client begins to actively hemorrhage despite therapy, the nurse holds the beta blocker. A bleeding client needs the heart rate to compensate for blood loss. (Jeopardy review)", kw="actively hemorrhaging", lp=True)

Q("c3", "cloze",
  "A nurse is reviewing treatments for bleeding esophageal varices. Match each treatment to its description.",
  [("Banding", "Bands placed around varices during endoscopy"), ("Sclerotherapy", "Solution injected into varices to shrink them"),
   ("Sengstaken-Blakemore tube", "Tube that applies pressure to varices in the esophagus and stomach"), ("Beta blocker", "Lowers portal pressure to prevent bleeding")],
  "During endoscopy, bands can be placed around varices or a solution injected (sclerotherapy) to shrink them and stop bleeding. The Sengstaken-Blakemore (esophagogastric tamponade) tube, inserted through the nose, compresses varices in the esophagus and stomach in uncontrolled bleeding. Beta blockers lower portal pressure to prevent bleeding. (Jeopardy review)",
  extras=[("TIPS", "TIPS is a shunt between the portal and systemic veins that reduces portal pressure and ascites; it is not one of these four.", None)],
  rows={"Sengstaken-Blakemore tube": "A client with uncontrolled variceal bleeding has a tube placed through the nose with balloons that compress the esophagus and stomach. Which device is this?"})

Q("c3", "mc",
  "A client with cirrhosis is being discharged. Which teaching reduces the risk of bleeding?",
  ["*Use a soft toothbrush and an electric razor",
   ("Floss vigorously after every meal", "Flossing is done carefully.", None),
   ("Take rectal temperatures for accuracy", "No rectal temperatures.", None),
   ("Request the largest needle for injections", "Avoid injections, and use the smallest needle possible.", None)],
  "To minimize bleeding risk in cirrhosis: care with hygiene, soft toothbrushes, careful flossing, electric razors, avoiding injections (smallest needle if required) and no rectal temperatures. Vitamin K, fresh frozen plasma and PRBCs (only if Hgb under 7 with symptoms) correct coagulopathy. (Hepatitis & Cirrhosis slides)")

Q("c3", "tf",
  "A client with cirrhosis has esophageal varices. Varices are caused by portal hypertension.",
  (True, "Varices form because portal hypertension backs blood into the esophageal veins.", None),
  "Portal hypertension from the hardened liver backs blood up into collateral veins, causing esophageal varices, hemorrhoids and enlarged abdominal veins. Varices can rupture and hemorrhage, which is a life-threatening complication. (Hepatitis & Cirrhosis slides)")

# ---- c4 Hepatic encephalopathy, hepatorenal syndrome, SBP ----
Q("c4", "mc",
  "Elevated ammonia levels can lead to hepatic encephalopathy. Which provider order best reduces this risk in patients with cirrhosis?",
  ["*Moderate protein intake",
   ("Administer furosemide and spironolactone", "These diuretics treat ascites, not ammonia.", None),
   ("Administer antibiotics", "Antibiotics are for infections such as SBP; the best order here is moderate protein.", None),
   ("Restrict caloric intake", "Adequate calories are needed to prevent malnutrition.", None)],
  "Ammonia is produced when proteins are broken down, and the failing liver cannot package it into urea for excretion, so it builds up and causes encephalopathy. Protein is kept moderate at 1.2-1.5 g/kg/day, with small frequent meals to prevent protein loading. Neomycin and lactulose also lower ammonia. (slide practice question)", kw="best reduces", lp=True)

Q("c4", "mc",
  "A client with hepatic encephalopathy is started on lactulose. Which outcomes show it is working?",
  ["*2-3 soft stools a day, a falling ammonia level and improved mental status",
   ("No bowel movement for 3 days", "Lactulose should cause 2-3 stools a day.", "misreads the lactulose goal"),
   ("8-10 watery stools a day", "That is excessive diarrhea; the goal is 2-3 stools a day.", "misreads the lactulose goal"),
   ("Rising ammonia with new confusion", "Ammonia should fall and mentation improve.", None)],
  "Lactulose promotes excretion of ammonia through the GI tract in stool (oral or rectal enema). The expected outcome is 2 to 3 stools a day with a decreasing ammonia level and neurologic improvement; diarrhea is monitored. (Jeopardy review)", kw="working", lp=True)

Q("c4", "mc",
  "Besides lactulose, which other medication is used to treat hepatic encephalopathy?",
  ["*Neomycin",
   ("Spironolactone", "Spironolactone treats ascites.", None),
   ("Methimazole", "Methimazole treats hyperthyroidism.", None),
   ("Diphenhydramine", "Diphenhydramine is an antihistamine.", None)],
  "Neomycin is an antibiotic that destroys bacteria normally present in the GI tract, decreasing protein breakdown and ammonia production; lactulose pulls ammonia out in stool. Both should lower ammonia and improve neurologic status. (Jeopardy review)", lp=True)

Q("c4", "sata",
  "A client with cirrhosis is assessed every shift. Which findings suggest hepatic encephalopathy? Select all that apply.",
  ["*Asterixis (flapping tremor of the hands)",
   "*New confusion or personality change",
   "*Lethargy",
   ("Increased abdominal girth alone", "Increased girth is ascites, not encephalopathy.", None),
   ("Petechiae", "Petechiae are bleeding signs.", None)],
  "Mental status changes, including anxiety, behavior or personality changes, lethargy, stupor and asterixis, indicate hepatic encephalopathy from elevated ammonia. Altered thought processes are NOT expected; they are an ominous sign the liver is failing. (Hepatitis & Cirrhosis slides)")

Q("c4", "mc",
  "A client with cirrhosis has a rising BUN and creatinine and a sodium of 128 mEq/L. Which complication should the nurse suspect?",
  ["*Hepatorenal syndrome",
   ("Thyroid storm", "Thyroid storm is extreme hypermetabolism from hyperthyroidism.", None),
   ("Allergic rhinitis", "That is a local type I hypersensitivity.", None),
   ("Expected effect of lactulose", "Lactulose lowers ammonia; it does not cause kidney failure.", None)],
  "Hepatorenal syndrome is a rapid deterioration of kidney function from altered blood flow to the kidneys. It is diagnosed by elevated BUN and creatinine (urine output may be normal or low), with hyponatremia from hemodilution. Mortality is high, and the only long-term treatment is liver transplant. (Hepatitis & Cirrhosis slides)", kw="BUN and creatinine")

Q("c4", "mc",
  "A client with chronic cirrhosis and ascites develops fever, abdominal pain and new confusion. Which complication should the nurse suspect?",
  ["*Spontaneous bacterial peritonitis",
   ("Expected side effect of spironolactone", "Fever and abdominal pain are not diuretic effects.", None),
   ("Myxedema coma", "That is a hypothyroid crisis.", None),
   ("Allergic rhinitis", "That is a local allergic reaction.", None)],
  "Spontaneous bacterial peritonitis is peritonitis in a client with chronic cirrhosis: fever, abdominal pain, encephalopathy or acute hemodynamic decompensation. It is confirmed by diagnostic paracentesis and culture of the ascitic fluid and treated with antibiotics. (Hepatitis & Cirrhosis slides)", kw="fever, abdominal pain and new confusion")

Q("c4", "tf",
  "A client with cirrhosis asks about protein. A high-protein diet of 2 g/kg/day is recommended to prevent hepatic encephalopathy.",
  (False, "Protein is MODERATE at 1.2-1.5 g/kg/day; high protein raises ammonia.", "gives high protein in liver failure"),
  "Protein in cirrhosis is moderate (1.2-1.5 g/kg/day) with small frequent meals to prevent protein loading; 1.5-2.0 g/kg/day would be high, like an athlete's needs, and would raise ammonia. True version: moderate protein, 1.2-1.5 g/kg/day. (Hepatitis & Cirrhosis slides)", kw="high-protein")

Q("c2", "tf",
  "A nurse is evaluating a client after a paracentesis. The expected outcome is an increase in abdominal girth.",
  (False, "Girth should DECREASE as the ascitic fluid is removed.", None),
  "After paracentesis the nurse compares abdominal girth with the baseline to make sure it is decreasing, the expected outcome, while monitoring VS every 15 minutes for 1-2 hours and watching for hematuria, peritonitis and bleeding. True version: abdominal girth should decrease. (Jeopardy review)", kw="increase", lp=True)
