# HIV and AIDS  (sources: HIV slides, immune Jeopardy review, slide practice questions)

# ---- v1 Transmission, pathophysiology, stages ----
Q("v1", "mc",
  "The nurse is reviewing the CD4+ count for several patients who have tested positive for human immunodeficiency virus (HIV). Which patient is classified as HIV, stage 3 (AIDS)?",
  ["*Less than 200 cells/µL",
   ("At least 500 cells/µL", "A CD4 count of 500 or more is stage 1.", "misplaces the CD4 stages"),
   ("300 cells/µL", "200-499 is stage 2.", "misplaces the CD4 stages"),
   ("450 cells/µL", "200-499 is stage 2.", "misplaces the CD4 stages")],
  "Normal CD4 is 500-1,500 cells/µL. HIV stage 1 is a CD4 of 500 or more, stage 2 is 200-499, and stage 3 (AIDS) is under 200. Regardless of the CD4 count, an AIDS-defining condition also means AIDS. (slide practice question)", kw="stage 3", lp=True)

Q("v1", "sata",
  "A client newly diagnosed with HIV asks which body fluids can transmit the virus. Which fluids should the nurse include? Select all that apply.",
  ["*Blood",
   "*Semen",
   "*Vaginal fluid",
   "*Breast milk",
   ("Saliva", "Saliva does not carry HIV.", "thinks casual fluids spread HIV"),
   ("Tears and sweat", "Tears and sweat do not carry HIV.", "thinks casual fluids spread HIV"),
   ("Urine and feces", "Urine and feces do not carry HIV.", "thinks casual fluids spread HIV")],
  "HIV is transmitted by blood, semen, vaginal fluid or breast milk from an HIV-positive person, which must enter the bloodstream directly or through an injury or a mucous membrane (vagina, penis, rectum, mouth). Saliva, tears, sweat, urine and feces do not carry HIV. (Jeopardy review)", lp=True)

Q("v1", "mc",
  "Which of the following statements regarding viral replication is correct?",
  ["*It must use host white blood cells for viral proliferation",
   ("Endotoxin and/or exotoxin is required for viral proliferation", "Toxins are bacterial products; viruses replicate inside host cells.", None),
   ("Pathogenic replication is facilitated by the administration of antivirals", "Antivirals interfere with replication.", None),
   ("It replicates by preventing phagocytosis by white blood cells", "HIV enters and takes over CD4 cells; it does not replicate by blocking phagocytosis.", None)],
  "HIV attaches to receptors on the CD4+ cell, enters it, and uses reverse transcriptase to turn viral RNA into DNA, which integrates into the cell's DNA and takes over its reproduction to make new virus. Because reverse transcription is fast and inaccurate, the virus keeps changing, which makes treatment and vaccines difficult. (slide practice question)", lp=True)

Q("v1", "mc",
  "A client had a high-risk exposure 10 days ago and now has fever, sore throat, swollen lymph nodes, joint pain and a rash. What is the nurse's best understanding of this stage?",
  ["*It is acute HIV infection: the viral load is very high and the client can transmit HIV, even before a test turns positive",
   ("It is AIDS, because the client has symptoms", "AIDS is a CD4 under 200 or an AIDS-defining illness.", None),
   ("The client cannot transmit HIV until antibodies are detectable", "During the window period the viral load is very high and the virus can be transmitted.", "thinks a negative window-period test means no spread"),
   ("These are unrelated cold symptoms that rule out HIV", "Flu-like symptoms are typical of acute HIV infection.", None)],
  "Acute HIV infection begins a couple of weeks to a month after exposure: the viral load is very high and CD4 cells are being killed rapidly, so the person CAN transmit HIV. Symptoms are flu-like (aches, joint pain, headache, fever, fatigue, sore throat, swollen lymph nodes, GI upset, rash). Because of the window period before seroconversion, a test may be negative, so the person should abstain from sex and drug use until confirmation. (Jeopardy review)", kw="10 days ago", lp=True)

Q("v1", "cloze",
  "A nurse is reviewing HIV stages. Match each CD4 count or finding to the stage.",
  [("CD4 500 cells/µL or more", "Stage 1 (chronic asymptomatic)"), ("CD4 200-499 cells/µL", "Stage 2 (chronic symptomatic)"),
   ("CD4 below 200 cells/µL", "Stage 3 (AIDS)"), ("An AIDS-defining infection at any CD4 count", "Stage 3 (AIDS)")],
  "Chronic asymptomatic infection (stage 1) has a CD4 of 500 or more, a viral set point and possibly up to 10 years without symptoms. Chronic symptomatic infection (stage 2, CD4 200-499) brings more frequent infections such as vaginal candidiasis without antibiotics or diabetes, herpes simplex or zoster and oral candidiasis. AIDS (stage 3) is a CD4 under 200 or any AIDS-defining condition. (Jeopardy review)",
  extras=[("Normal immune function", "Normal CD4 is 500-1,500, but a person with HIV is staged by the count, not called normal.", None)],
  rows={"CD4 200-499 cells/µL": "A client with HIV has a CD4 count of 350 cells/µL and recurrent oral candidiasis. Which stage is this?"})

Q("v1", "tf",
  "A client with HIV asks about prognosis. With meticulous antiretroviral treatment, a person with HIV can have a normal life expectancy.",
  (True, "HIV is a chronic disease; life expectancy is normal with treatment.", None),
  "HIV infection is a chronic disease. Untreated, it progresses to death in about 5-12 years, but with meticulous ART the lifespan is normal. There is no vaccine because the virus constantly changes. (HIV slides)")

Q("v1", "tf",
  "A client asks if a vaccine can prevent HIV. An HIV vaccine is available and recommended for high-risk adults.",
  (False, "There is no HIV vaccine because the virus's structure constantly changes.", None),
  "There is no vaccine for HIV, because fast, error-prone reverse transcription keeps changing the virus. Prevention relies on avoiding transmission, PrEP and testing. True version: there is no HIV vaccine. (HIV slides)", kw="vaccine is available")

# ---- v2 Testing, screening, PrEP, exposure ----
Q("v2", "mc",
  "A nurse is caring for a patient in the emergency department. The patient asks for an HIV test. The nurse explains that a screening test can provide quick results and determine whether more testing is necessary. That test is a:",
  ["*Rapid test",
   ("CD4+ count", "CD4 is measured after diagnosis to stage the disease and gauge OI risk.", None),
   ("Complete blood count", "A CBC does not test for HIV.", None),
   ("Viral load", "Viral load measures ART success after diagnosis.", None)],
  "Rapid tests use blood or oral fluid, do not need a lab, and give results in 5-30 minutes. A positive rapid test is confirmed by a lab HIV antibody assay, and a negative one is repeated in 3-6 months to allow for seroconversion. CD4 count and viral load are drawn at diagnosis and every 3 months for 2 years, then yearly. (slide practice question)", kw="quick results", lp=True)

Q("v2", "mc",
  "A patient states she has recently been treated for gonorrhea. Her last HIV test was 18 months ago. When you review the orders, you notice that an HIV test has been ordered. What do you do?",
  ["*Explain that the test has been ordered and she can opt out",
   ("No discussion is necessary; just do the test", "Opt-out screening means the client is told and may decline or delay.", None),
   ("Obtain her written consent for the test", "Separate written consent is not required for opt-out screening.", None),
   ("Provide pretest counseling before getting consent", "Opt-out screening does not require pretest counseling.", None)],
  "The CDC recommends routine opt-out HIV screening for everyone aged 15-65: the client is notified that the test will be done and has the right to decline or delay. People at high risk (such as a recent STI, IV drug use or multiple partners, or living where prevalence is over 1%) are screened yearly. (slide practice question)", kw="HIV test has been ordered", lp=True)

Q("v2", "mc",
  "A 28-year-old with no risk factors has a routine physical. What is the HIV screening recommendation for this client?",
  ["*Offer opt-out HIV screening",
   ("Screen only if the client requests it", "Opt-out screening is offered to everyone aged 15-65.", None),
   ("Screen every 3 months", "Every-3-months testing is for CD4 and viral load after diagnosis.", None),
   ("Screening is not recommended without risk factors", "Everyone 15-65 is offered screening regardless of risk.", None)],
  "Routine opt-out screening is offered to all individuals between 15 and 65 even if they have low risk; yearly screening is for high-risk behaviors or communities with over 1% prevalence. Note: the CDC note on the slide also says 13-64; your course slides and review use 15-65. (Jeopardy review)", kw="no risk factors", lp=True)

Q("v2", "mc",
  "A client whose partner is HIV-positive asks how to lower her risk of infection. Which medication should the nurse discuss?",
  ["*Pre-exposure prophylaxis with Truvada (tenofovir and emtricitabine) taken daily",
   ("Sulfamethoxazole-trimethoprim", "TMP-SMX prevents opportunistic infections in AIDS, not HIV.", "confuses PrEP with OI prophylaxis"),
   ("Levothyroxine", "That is thyroid replacement.", None),
   ("An HIV vaccine", "There is no HIV vaccine.", None)],
  "Pre-exposure prophylaxis (PrEP) is Truvada, a combination of tenofovir and emtricitabine, taken daily to reduce the risk of acquiring HIV, for the HIV-negative partner of an HIV-positive person or anyone with high-risk behaviors. When the positive partner is on ART with an undetectable viral load, the transmission rate is about 3%. (Jeopardy review)", lp=True)

Q("v2", "sata",
  "The nurse sustains a needle stick while recapping a needle from a patient with an unconfirmed HIV status. Which of the following interventions should be performed? Select all that apply.",
  ["*Request permission for testing",
   "*Notify the nursing supervisor",
   "*Document the exposure",
   "*Wash the stick site if there is visible blood",
   ("Start post-exposure prophylaxis immediately", "PEP selection waits until the source's HIV status and the risk are known.", None),
   ("Squeeze, palpate the stick area to expel as much of the contaminate as possible", "Never squeeze the site; it causes inflammation and increases the likelihood of infection.", "squeezes a needlestick")],
  "After an occupational exposure: report immediately to the supervisor, complete a quality assurance report, get permission to test a patient of unknown status, wash visible blood or fluid under running water, and never squeeze the area. The PEP regimen depends on the risk and the patient's HIV status; if the patient is HIV-positive, 2 or 3 drugs are taken for 28 days, started within 72 hours. (slide practice question)", lp=True)

Q("v2", "mc",
  "A client had unprotected sex 5 days ago and tests negative for HIV on a rapid antibody test. Which response by the nurse is best?",
  ["*“A test this soon may not detect HIV yet; you'll need repeat testing, and you should abstain from sex until it's confirmed.”",
   ("“Your negative result means you definitely don't have HIV.”", "The window period means a negative test may miss early infection.", "thinks a negative window-period test means no spread"),
   ("“You can't transmit HIV until you test positive.”", "During acute infection the viral load is very high and HIV can be transmitted.", "thinks a negative window-period test means no spread"),
   ("“You'll need a CD4 count to rule out HIV.”", "CD4 stages known HIV; it does not rule it out.", None)],
  "No test can detect HIV immediately after infection: there is a window period until the immune system makes detectable antibodies (seroconversion). A person can carry the virus, test negative and still transmit it, so repeat testing is needed and the person should abstain from sex and drug use until confirmation. (Jeopardy review)", kw="5 days ago", lp=True)

Q("v2", "tf",
  "A client tests positive on a rapid HIV test at a clinic. A positive rapid test should be confirmed with a laboratory test.",
  (True, "A positive rapid POC test is confirmed by a lab HIV antibody assay.", None),
  "Rapid point-of-care antibody tests give results in 5-30 minutes; a positive result is confirmed by a laboratory HIV antibody assay, and a negative result is repeated in 3-6 months to allow for seroconversion. (HIV slides)")

# ---- v3 ART and nursing management ----
Q("v3", "sata",
  "The nurse is providing medication teaching for a patient who is positive for human immunodeficiency virus and has been prescribed tenofovir, darunavir, and maraviroc. Which of the following are the expected outcomes of this medication combination? Select all that apply.",
  ["*CD4+ count increases",
   "*Viral load decreases",
   ("CD4+ count decreases", "ART should RAISE the CD4 count.", "reverses the ART outcome"),
   ("HIV antibodies are negative", "Antibodies stay positive; ART does not remove them.", None),
   ("Viral load increases", "A rising viral load means treatment failure.", "reverses the ART outcome")],
  "Antiretroviral therapy interferes with HIV's ability to reproduce itself. The expected outcome is a viral load decreasing to undetectable levels and a CD4 count that improves within about 6 weeks. The regimen uses at least 3 medications from 2 classes, and combination pills are available. (slide practice question)", kw="expected outcomes", lp=True)

Q("v3", "mc",
  "A client on ART has a CD4 count that has not improved and a viral load that is rising after 3 months. What is the MOST likely cause?",
  ["*Missed doses or appointments",
   ("The medications are working as expected", "A rising viral load and flat CD4 are treatment failure.", "reverses the ART outcome"),
   ("Too much ART", "Treatment failure is most often from missed doses.", None),
   ("A normal stage of HIV", "With adherence, viral load should become undetectable.", None)],
  "The unexpected outcome of ART is treatment failure: the CD4 does not increase or stabilize and the viral load does not decrease, most often from missing doses or appointments, though the virus may be resistant. Adherence of 95% or more is needed for viral suppression, and a genotype assay guides selection if resistance is suspected. (Jeopardy review)", kw="MOST likely", lp=True)

Q("v3", "mc",
  "A client is started on ART. Which labs should the nurse expect to be monitored because of the medications?",
  ["*Kidney and liver function tests",
   ("Thyroid function tests", "The ART cautions are renal and liver function.", None),
   ("Serum calcium", "Calcium is not the ART caution.", None),
   ("Ammonia level", "Ammonia is monitored in cirrhosis.", None)],
  "ART cautions are hypersensitivity and renal and liver function, because the medications are metabolized by the kidneys and liver. The nurse also monitors CD4 count and viral load to judge response. (Jeopardy review)", lp=True)

Q("v3", "mc",
  "A client asks how many HIV medications he will need to take. Which response is correct?",
  ["*“At least 3 medications from 2 different classes, and combination pills are available.”",
   ("“One medication taken weekly.”", "ART is at least 3 medications from 2 classes.", None),
   ("“Only one class of medication.”", "At least 2 classes are used.", None),
   ("“Medications are needed only when you have symptoms.”", "ART is taken daily on time to keep levels up and prevent resistance.", None)],
  "ART uses a minimum of 3 medications from 2 classes; combination medications can put all 3 in 1 pill. You need to recognize the class names (such as tenofovir, abacavir, etravirine, darunavir) as antiretrovirals, not memorize each mechanism. (Jeopardy review)", lp=True)

Q("v3", "cloze",
  "A nurse is reviewing a client's medication list. Match each medication to its use.",
  [("Tenofovir", "Antiretroviral (ART); also part of PrEP (Truvada)"), ("Darunavir", "Antiretroviral (ART)"),
   ("Sulfamethoxazole-trimethoprim", "Prophylaxis against OIs such as PCP and toxoplasmosis"), ("Metoclopramide", "Safest antiemetic in liver disease")],
  "Tenofovir, darunavir, abacavir and etravirine are antiretrovirals; tenofovir with emtricitabine is Truvada for PrEP. Sulfamethoxazole-trimethoprim prevents opportunistic infections when CD4 is under 200. Metoclopramide is the safest antiemetic for hepatitis. (HIV slides)",
  extras=[("Levothyroxine", "Levothyroxine is thyroid hormone replacement.", None)],
  rows={"Sulfamethoxazole-trimethoprim": "A client with a CD4 count of 150 cells/µL is started on sulfamethoxazole-trimethoprim. What is its purpose?"})

Q("v3", "sata",
  "The nurse is caring for a client newly diagnosed with human immunodeficiency virus who is concerned about the risk of transmitting the virus to others. What information about virus transmission should the nurse include in the teaching session? Select all that apply.",
  ["*Avoid the use of alcohol and drugs that can impair your judgment",
   "*Clean blood spills with bleach solution",
   "*Use condoms with every sexual encounter",
   ("Do not share towels or underclothing", "HIV is not spread by towels or clothing; it needs blood, semen, vaginal fluid or breast milk entering the bloodstream.", "thinks casual fluids spread HIV"),
   ("Avoid kissing or sharing drinks with others", "Saliva does not carry HIV.", "thinks casual fluids spread HIV")],
  "Transmission teaching: use condoms with every sexual encounter, avoid alcohol and drugs that impair judgment, clean blood spills with bleach, and understand how HIV is and is not spread (not by saliva, tears, sweat, urine or feces). Clear teaching also reduces stigma at home. (slide practice question)", lp=True)

Q("v3", "sata",
  "Which statements from a patient diagnosed with human immunodeficiency virus indicate understanding of the virus? Select all that apply.",
  ["*“I should avoid raw or undercooked foods such as sushi or rare meat to decrease the risk for diarrheal illnesses.”",
   "*“My partner will empty our cat's litter box so that I am not exposed to toxoplasmosis.”",
   ("“I don't need to take any extra precautions to clean up blood spills in my own home.”", "Blood spills should be cleaned with a bleach solution.", None),
   ("“Condoms are not necessary if I am in a monogamous relationship and I take my medication.”", "Condoms are still needed even with an undetectable viral load on ART.", None)],
  "Clients with HIV avoid raw or undercooked eggs, meat, poultry and fish to reduce diarrheal illness, and a non-HIV-infected, nonpregnant person handles animal excrement to avoid toxoplasmosis. Blood spills are cleaned with bleach, and condoms remain necessary even with an undetectable viral load. (slide practice question)", kw="indicate understanding", lp=True)

Q("v3", "mc",
  "A patient newly diagnosed with HIV asks about community support groups. What should the nurse do?",
  ["*Provide a list of groups in a neighboring community",
   ("Contact psychiatry for an evaluation for depression", "Asking about support groups is not a sign of depression.", None),
   ("Request a referral to the social work department", "The nurse can give the information directly.", None),
   ("Suggest the family contact the physician", "This deflects the request instead of helping.", None)],
  "Support groups are available in many communities and know the positive and negative attitudes and concerns of HIV-positive people there; emotional support is part of HIV nursing care. Some clients prefer a group outside their own community for privacy. (slide practice question)", lp=True)

Q("v3", "tf",
  "A nurse is teaching about ART. Taking ART at the same time every day helps prevent the virus from becoming resistant.",
  (True, "Maintaining medication levels with on-time doses prevents resistance.", None),
  "ART is given on time because subtherapeutic levels let the virus become resistant; adherence of 95% or more is essential. Clients plan dose times around daily activities and learn each drug's name, purpose, dose and side effects. (HIV slides)")

Q("v3", "tf",
  "A client with HIV has an undetectable viral load. Condoms are no longer needed with a partner.",
  (False, "Condoms continue to be necessary even with an undetectable viral load.", None),
  "Even with ART and an undetectable viral load, transmission is about 3%, and condoms continue to be necessary with every sexual encounter; they also prevent reinfection with a resistant strain. True version: condoms are still needed. (HIV slides)", kw="no longer needed")

# ---- x1 AIDS, opportunistic infections, reportable signs ----
Q("x1", "mc",
  "The nurse is assessing a patient who is positive for human immunodeficiency virus and has been experiencing night sweats. Which is the probable cause of the clinical manifestation?",
  ["*Mycobacterial infection",
   ("Anemia", "Anemia causes fatigue, not night sweats.", None),
   ("Candidiasis", "Candidiasis is not associated with night sweats.", None),
   ("Kaposi's sarcoma", "Kaposi's causes dark purplish lesions.", None)],
  "Night sweats in a client with HIV point to a mycobacterial infection such as tuberculosis or MAC; TB also causes weight loss, coughing and trouble breathing. Night sweats are one of the reportable signs of deterioration needing immediate attention. (slide practice question)", kw="night sweats", lp=True)

Q("x1", "sata",
  "Which of the following is/are correct statement/s about HIV disease? Select all that apply.",
  ["*HIV disease progresses in stages",
   "*A CD4+ count of 200 cells/μL or less increases the chances for opportunistic infections",
   ("A CD4+ count of 600 cells/μL or more indicates HIV, not AIDS", "The answer key marks this wrong: stage 1 is a CD4 of at least 500 cells/μL.", None),
   ("ART is started immediately after diagnosis if the CD4+ count is less than 200 cells/μL", "Prophylaxis against OIs starts when CD4 is under 200; ART is started before the count is that low.", None)],
  "HIV progresses in stages if untreated, and OIs generally occur at a CD4 of 200 or less, which is when OI prophylaxis starts. ART itself is started before the count gets that low. Note: the answer key marks the “600 or more” option wrong because stage 1 is defined as at least 500. (slide practice question)", lp=True)

Q("x1", "sata",
  "A client with a CD4 count of 120 cells/µL is admitted. Which conditions are AIDS-defining opportunistic infections? Select all that apply.",
  ["*Pneumocystis pneumonia (PCP or PJP)",
   "*Candidiasis of the esophagus",
   "*Kaposi's sarcoma",
   "*Cytomegalovirus retinitis",
   "*Wasting syndrome (loss of more than 10% of body weight)",
   ("Oral candidiasis after antibiotics", "Candidiasis outside the mouth is AIDS-defining; oral thrush can happen in chronic symptomatic HIV or after antibiotics.", None),
   ("Seasonal allergic rhinitis", "Hay fever is a type I hypersensitivity, not an OI.", None)],
  "AIDS-defining OIs include PCP (PJP), candidiasis outside the mouth (esophagus, lungs), TB, wasting syndrome (loss over 10% of body weight), herpes simplex bronchitis, pneumonitis or esophagitis, invasive cervical cancer, Kaposi's sarcoma, cryptococcal meningitis, CMV retinitis with vision loss, lymphomas, histoplasmosis, MAC, toxoplasmosis of the brain, HIV encephalopathy and cryptosporidiosis. (Jeopardy review)", lp=True)

Q("x1", "mc",
  "A client with AIDS reports new blurring of vision. Which opportunistic infection should the nurse suspect?",
  ["*Cytomegalovirus (CMV) retinitis",
   ("Kaposi's sarcoma", "Kaposi's causes dark purplish lesions.", None),
   ("Cryptosporidiosis", "Cryptosporidiosis causes diarrhea.", None),
   ("Pneumocystis pneumonia", "PCP causes cough, fever and dyspnea on exertion.", None)],
  "Reportable signs and their likely causes: new cough (pneumonia, TB), dyspnea on exertion (PCP), increased fatigue (anemia, infection), temperature under 97 °F or over 102 °F (infection or sepsis), night sweats (mycobacteria), new severe headache (meningitis), new visual blurring (CMV retinitis), mental status change (HIV encephalopathy), new skin lesions (Kaposi's, herpes), new diarrhea (cryptosporidiosis), and weight loss over 10%. (HIV slides)", kw="blurring of vision")

Q("x1", "cloze",
  "A nurse is assessing several clients with AIDS. Match each new finding to its most likely cause.",
  [("Dyspnea on exertion", "Pneumocystis pneumonia (PCP)"), ("New, severe headache", "Cryptococcal meningitis"),
   ("New diarrhea", "Cryptosporidiosis"), ("Dark purplish lesions in the mouth", "Kaposi's sarcoma")],
  "Each reportable sign points to an OI: dyspnea on exertion (PCP), new severe headache (meningitis, such as cryptococcal), new diarrhea (cryptosporidiosis, a very ominous sign), and dark purplish-brown lesions often in the mouth and throat (Kaposi's sarcoma, abnormal growth of small blood vessels). (HIV slides)",
  extras=[("Oral hairy leukoplakia", "Oral hairy leukoplakia (Epstein-Barr virus) is white, hair-like spots on the side of the tongue that cannot be removed.", None)],
  rows={"New diarrhea": "A client with AIDS develops new, frequent diarrhea. Which opportunistic infection should the nurse suspect?"})

Q("x1", "mc",
  "A client with AIDS has a temperature of 99.5 °F with a new cough. Why should the nurse take this seriously?",
  ["*Clients with low CD4 counts may show only a low-grade fever even with a significant infection",
   ("A temperature this low rules out infection", "A low CD4 blunts the fever response.", None),
   ("A cough is expected in all clients with AIDS", "A new cough is a reportable sign (pneumonia, TB).", None),
   ("Fever only matters above 104 °F", "Over 102 °F or under 97 °F is reportable, and even low-grade fever may mean serious infection.", None)],
  "Fever is often the first indicator of infection, but clients with low CD4 cells cannot release pyrogens normally, so a significant infection may cause only a low-grade fever. A new cough is a reportable sign of pneumonia or TB. (HIV slides)", kw="99.5")

Q("x1", "tf",
  "A client with HIV has a CD4 count of 450 cells/µL but has been diagnosed with Kaposi's sarcoma. This client has AIDS.",
  (True, "Regardless of CD4 count, an AIDS-defining condition means AIDS.", None),
  "AIDS is a CD4 count under 200 OR one or more AIDS-defining illnesses, regardless of the CD4 count. Kaposi's sarcoma is AIDS-defining. (HIV slides)", kw="450", lp=True)

Q("x1", "tf",
  "A client with AIDS has new white, hair-like spots on the side of the tongue that cannot be scraped off. These are oral candidiasis.",
  (False, "White, hair-like spots that cannot be removed are oral hairy leukoplakia, caused by the Epstein-Barr virus.", None),
  "Oral hairy leukoplakia, caused by the Epstein-Barr virus, shows as white, hair-like spots on the side of the tongue that cannot be removed. True version: these are oral hairy leukoplakia. (HIV slides)", kw="cannot be scraped off")

# ---- x2 OI prophylaxis and home care in AIDS ----
Q("x2", "mc",
  "A client with AIDS has a CD4 count of 150 cells/µL. Which medication is given preventatively to prevent opportunistic infections such as toxoplasmosis and PCP?",
  ["*Sulfamethoxazole-trimethoprim",
   ("Truvada", "Truvada is PrEP for HIV-negative people.", "confuses PrEP with OI prophylaxis"),
   ("Levothyroxine", "That is thyroid replacement.", None),
   ("Epinephrine", "Epinephrine treats anaphylaxis.", None)],
  "Sulfamethoxazole-trimethoprim (Bactrim, Septra) is given as prophylaxis when the CD4 is 200 or less to reduce the risk of OIs such as toxoplasmosis and PCP, and is stopped when the CD4 stays over 200 for 3 months. (Jeopardy review)", kw="preventatively", lp=True)

Q("x2", "mc",
  "A client with AIDS started sulfamethoxazole-trimethoprim 10 days ago and now has a new rash. Which action by the nurse is best?",
  ["*Ask about the sulfamethoxazole-trimethoprim and report a possible delayed allergy",
   ("Reassure the client that rashes are never drug related", "Bactrim allergy can be delayed 7-14 days.", None),
   ("Tell the client to double the dose", "That would worsen an allergy.", None),
   ("Stop all ART", "The rash points to the Bactrim, not ART.", None)],
  "An allergy to sulfamethoxazole-trimethoprim can be delayed 7-14 days, so a new rash within weeks of starting it should raise the question of Bactrim. The allergy can also cause hemolytic anemia, so new anemia also points to it. (HIV slides)", kw="10 days ago")

Q("x2", "mc",
  "A client with AIDS is losing weight. Which dietary plan is best?",
  ["*Small, frequent, nutritionally dense meals and snacks, avoiding raw or undercooked meat and eggs",
   ("Three large meals a day only", "Small, frequent meals increase intake when anorexia or nausea is present.", None),
   ("Raw fish and rare meat for extra protein", "Raw or undercooked foods raise the risk of diarrheal illness.", None),
   ("A low-calorie diet", "Calories are increased to prevent HIV wasting.", None)],
  "Anorexia, nausea and vomiting from HIV or medications can cause dehydration, weight loss and electrolyte imbalance. Small, frequent meals and snacks with nuts or supplements raise calories and protein and help prevent HIV wasting; raw or undercooked eggs, meat, poultry and fish are avoided. (HIV slides)")

Q("x2", "mc",
  "A nurse is caring for several clients with AIDS. Which precaution is MOST important to prevent the spread of infection?",
  ["*Hand washing for at least 15-30 seconds",
   ("Wearing a gown for every client contact", "PPE choice depends on the risk of exposure.", None),
   ("Placing every client on airborne precautions", "Airborne precautions are for airborne illnesses such as TB.", None),
   ("Avoiding touching the client", "Standard precautions do not require avoiding touch.", None)],
  "Standard precautions are used consistently, and hand washing for at least 15-30 seconds is the MOST important one; gloves, goggles and gowns are chosen based on the expected exposure to blood, body fluids, nonintact skin or mucous membranes. (HIV slides)", kw="MOST important")

Q("x2", "tf",
  "A client with AIDS asks about immunizations. Routine immunizations and a pneumococcal vaccine every 5 years are recommended.",
  (True, "Routine immunizations and pneumococcal vaccine every 5 years are listed.", None),
  "Clients with HIV receive routine immunizations (MMR, DPT, hepatitis B, flu, zoster) and a pneumococcal vaccine every 5 years, along with OI prophylaxis when the CD4 is under 200. (HIV slides)")

Q("x2", "tf",
  "A client's CD4 count rose above 200 cells/µL last week. Sulfamethoxazole-trimethoprim prophylaxis can be stopped right away.",
  (False, "Prophylaxis is stopped when CD4 stays over 200 for 3 months.", None),
  "OI prophylaxis with sulfamethoxazole-trimethoprim starts when the CD4 is 200 or less and is discontinued when the CD4 has been over 200 for 3 months. True version: wait until CD4 stays over 200 for 3 months. (HIV slides)", kw="right away")

Q("v1", "tf",
  "A family member of a client with HIV asks about sharing a home. HIV can be transmitted through saliva and tears.",
  (False, "HIV is NOT spread by saliva, tears, sweat, urine or feces.", "thinks casual fluids spread HIV"),
  "HIV requires blood, semen, vaginal fluid or breast milk from an infected person to enter the bloodstream directly or through a mucous membrane or injury. Saliva, tears, sweat, urine and feces do not carry HIV. True version: saliva and tears do not transmit HIV. (Jeopardy review)", kw="saliva and tears", lp=True)
