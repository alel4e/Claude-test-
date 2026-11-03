# ANTEPARTUM CARE  (sources: Antepartum notes, study guide, High Risk OB quiz, lecture summary)

# ---- a1 Prenatal visits and education ----
Q("a1", "mc",
  "A 24-year-old client at 10 weeks' gestation with an uncomplicated first pregnancy asks how often she will be seen for prenatal care. Which schedule should the nurse teach?",
  ["*Every month until 28 weeks, every 2 weeks until 36 weeks, then every week until delivery",
   ("Every 2 weeks until 28 weeks, then every week until delivery", "Visits every 2 weeks belong to the 28-36 week stretch; before 28 weeks the visits are monthly.", "shifts the visit intervals too early"),
   ("Every month for the whole pregnancy", "Monthly visits stop at 28 weeks; visits become every 2 weeks and then weekly as risks rise near term.", "forgets visits speed up near term"),
   ("Every week from the first visit until delivery", "Weekly visits start only at 36 weeks.", "shifts the visit intervals too early"),
   ("Every month until 36 weeks, then every week until delivery", "This skips the every-2-weeks visits between 28 and 36 weeks.", "skips the biweekly visits")],
  "Prenatal visits are monthly until the 28th week, every 2 weeks until the 36th week, then weekly until delivery. Visits become more frequent because the risks of late pregnancy (preterm labor, preeclampsia, post-term pregnancy) need closer watching. Each visit repeats BP, weight, FHR, urine glucose and protein, fundal height and Leopold's maneuvers. (Antepartum notes)")

Q("a1", "sata",
  "A nurse is completing prenatal education with a client at her first prenatal visit. Which topics should the nurse include in the teaching? Select all that apply.",
  ["*Postpartum care",
   "*The prenatal visit schedule",
   "*When to call the doctor",
   "*Manifestations (signs and symptoms) of pregnancy",
   ("How to interpret her own genetic screening results", "Interpreting results is not prenatal education; the nurse supports the client and reinforces that screening is not diagnostic.", "thinks the nurse interprets genetic results"),
   ("Waiting until the third trimester to learn the danger signs", "Danger signs are taught in every trimester, starting with the first (vaginal bleeding, cramping, severe vomiting).", "delays danger-sign teaching")],
  "Prenatal education starts at the first visit so the client knows what is normal, what is dangerous and when to get help. The teaching includes postpartum care, the prenatal visit schedule, when to call the doctor and the manifestations of pregnancy. Danger signs and trimester discomforts are added in each trimester and earlier teaching is reinforced. (study guide)", lp=True)

Q("a1", "tf",
  "A client at her first prenatal visit reports that an ultrasound showed twins. The nurse should treat this pregnancy as high risk.",
  (True, "A multiple pregnancy is flagged as high risk in the current-pregnancy risk assessment.", "underrates the risk of multiples"),
  "The current-pregnancy risk assessment at the first visit says to treat a multiple pregnancy as high risk, along with substance use and environmental or occupational hazards. Multiples raise the risk of pregnancy loss, anemia, hyperemesis, preeclampsia, GDM, growth restriction and preterm labor. Identifying risks early lets the team plan for a problem delivery. (Antepartum notes)")

Q("a1", "mc",
  "A client at 14 weeks says, “I feel fine, so why do I need so many prenatal visits?” Which response by the nurse is best?",
  ["*“Frequent visits let us find and manage risk factors early, before they turn into complications.”",
   ("“The visits are mainly to confirm your due date; once it's set, you can skip them.”", "Accurate gestational age is only one advantage; risk identification continues through the whole pregnancy.", "thinks visits are only for dating"),
   ("“If you feel fine, visits are optional until labor starts.”", "Many complications (preeclampsia, IUGR, GDM) cause no symptoms early, which is why visits continue on a schedule.", "thinks feeling well means no risk"),
   ("“The hospital requires the visits so you can be pre-registered for delivery.”", "Registration is not a reason for prenatal care; the reasons are early risk identification, timely intervention and education.", None)],
  "Frequent prenatal visits allow early identification and management of risk factors. The advantages of prenatal care include accurate gestational age, identifying risks and IUGR early, timely intervention in a post-term pregnancy, advance planning for problem deliveries, better outcomes such as fewer preterm births, and time to educate the mother. A client who feels well can still have a silent problem, so the schedule continues. (lecture summary)")

Q("a1", "blanks",
  "At a routine 30-week visit, the nurse measures {0} height, performs {1} maneuvers to assess the fetus, and dips the urine for glucose and {2}.",
  [["*fundal", ("crown-rump", "Crown-rump length is a first-trimester ultrasound measurement of the embryo, not a visit measurement.", None), ("biparietal", "Biparietal diameter is a second-trimester ultrasound measurement of the fetal head.", None)],
   ["*Leopold's", ("Bishop", "The Bishop score rates cervical readiness before an induction; it is not a fetal maneuver.", None), ("Apgar", "The Apgar score rates the newborn at 1 and 5 minutes after birth.", None)],
   ["*protein", ("AFP", "AFP is drawn from maternal serum at 15-18 weeks (or from amniotic fluid), not tested on a urine dip.", None), ("hCG", "hCG is the pregnancy test in serum or urine, not a routine visit check.", None)]],
  "Every subsequent prenatal visit checks BP, weight and FHR, a urinalysis for glucose and protein, fundal height and Leopold's maneuvers, plus a pelvic exam if indicated. Urine protein screens for preeclampsia and urine glucose for diabetes, both silent early. Fundal height and Leopold's track growth and fetal position. (Antepartum notes)")

# ---- a2 Prenatal labs and screening timeline ----
Q("a2", "mc",
  "A 26-year-old client at 26 weeks with no risk factors has a 1-hour glucose tolerance test result of 152 mg/dL. Which action should the nurse anticipate?",
  ["*Refer the client for a 100 g glucose tolerance test",
   ("Teach the client to start insulin today", "A 1-hour result is a screen; the 100 g GTT is done first to confirm before any treatment.", "treats a screening result as a diagnosis"),
   ("Tell the client the result is normal", "The cutoff is 140 mg/dL; 152 mg/dL is above it and needs follow-up.", "misremembers the 140 cutoff"),
   ("Repeat the 1-hour test at 36 weeks", "Waiting 10 weeks delays diagnosis; a result over 140 is referred for the 100 g GTT now.", "delays follow-up"),
   ("Diagnose gestational diabetes and begin diet teaching", "The 1-hour test only screens; GDM is not diagnosed until the 100 g GTT.", "treats a screening result as a diagnosis")],
  "Low-risk clients are screened for gestational diabetes with a 1-hour GTT at 24-28 weeks, and high-risk clients are evaluated earlier. A 1-hour result over 140 mg/dL is a positive screen and is referred for the 100 g GTT. A screen sorts out who needs the diagnostic test; it does not make the diagnosis. (Antepartum notes)")

Q("a2", "cloze",
  "The nurse is planning the prenatal lab schedule for a 22-year-old Rh-negative client at her first visit. Match each test to the week it is done.",
  [("Quad screen (MsAFP, hCG, UE, inhibin-A)", "15-20 weeks"),
   ("1-hour glucose tolerance test (low risk)", "24-28 weeks"),
   ("Indirect Coombs' antibody screen", "28 weeks"),
   ("Group B strep vaginal/rectal culture", "35-37 weeks")],
  "The quad screen is done at 15-20 weeks, the low-risk 1-hour GTT at 24-28 weeks, the indirect Coombs' antibody screen at 28 weeks for Rh-negative mothers, and the GBS vaginal/rectal culture at 35-37 weeks. H&H is repeated at 26-28 weeks. Knowing the timeline lets the nurse anticipate orders and teach the client what comes next. (Antepartum notes)",
  extras=[("6 weeks", "Six weeks is when fetal heart activity becomes visible on ultrasound, not a lab time.", None)],
  rows={"Quad screen (MsAFP, hCG, UE, inhibin-A)": "A 22-year-old client asks when her quad screen (MsAFP, hCG, UE, inhibin-A) will be drawn. Which timing should the nurse give?",
        "Group B strep vaginal/rectal culture": "A client asks when she will have the vaginal/rectal culture for group B strep. Which timing should the nurse give?",
        "Indirect Coombs' antibody screen": "An Rh-negative client asks when her antibody screen (indirect Coombs') will be done. Which timing should the nurse give?"})

Q("a2", "tf",
  "A 36-year-old client's quad screen comes back positive. The nurse can tell her that the result confirms the fetus has a chromosomal disorder.",
  (False, "The quad screen identifies risk, not a diagnosis; an abnormal result needs follow-up diagnostic testing such as amniocentesis.", "treats a screening result as a diagnosis"),
  "The quad screen (MsAFP, hCG, UE, inhibin-A) is done at 15-20 weeks and identifies RISKS, not a diagnosis. An abnormal screen means the client needs follow-up diagnostic testing such as amniocentesis. The nurse supports the client and reinforces that screening is not diagnosis. True version: a positive quad screen shows increased risk and needs diagnostic follow-up. (Antepartum notes)")

Q("a2", "sata",
  "A 30-year-old client is at her first prenatal visit at 9 weeks. Which baseline tests should the nurse expect to be ordered today? Select all that apply.",
  ["*CBC with H&H",
   "*Blood type and Rh",
   "*Rubella titer",
   "*HIV",
   "*Cervical smears for gonorrhea and chlamydia",
   ("Group B strep vaginal/rectal culture", "The GBS culture is done at 35-37 weeks, not at the first visit.", "mixes up the lab timeline"),
   ("1-hour glucose tolerance test for a low-risk client", "Low-risk clients are screened at 24-28 weeks; only high-risk clients are evaluated earlier.", "mixes up the lab timeline")],
  "Baseline diagnostics at the first visit include a pregnancy test, blood work (CBC, H&H, type/Rh, rubella titer, sickle cell, HBsAg, RPR/VDRL, HIV, TORCH titer) and cervical smears (Pap, gonorrhea, herpes, chlamydia). A drug screen and urinalysis may be added. Later tests are timed to when they are useful, such as the GTT at 24-28 weeks and the GBS culture at 35-37 weeks. (Antepartum notes)")

Q("a2", "mc",
  "A 27-year-old client whose blood type is O negative is at her 28-week visit. Which test should the nurse expect to be drawn today?",
  ["*Indirect Coombs' antibody screen",
   ("Group B strep culture", "GBS is cultured at 35-37 weeks.", "mixes up the lab timeline"),
   ("Quad screen", "The quad screen is done at 15-20 weeks.", "mixes up the lab timeline"),
   ("Chorionic villus sampling", "CVS is an invasive first-trimester (12-13 6/7 weeks) diagnostic test, not a routine 28-week lab.", None),
   ("L/S ratio", "The L/S ratio measures fetal lung maturity from amniotic fluid; it is not a routine prenatal lab.", None)],
  "Rh-negative mothers have an indirect Coombs' antibody screen at 28 weeks to look for antibodies against fetal Rh-positive cells. H&H is also repeated at 26-28 weeks. Matching each lab to its week lets the nurse spot a missed or mistimed test. (Antepartum notes)")

# ---- a3 Tests of fetal well-being ----
Q("a3", "mc",
  "The nurse reviews a non-stress test for a client at 34 weeks. Twice during the test the fetal heart rate rose 15 beats/min for 15 seconds with fetal movement. How should the nurse document the result?",
  ["*Reactive NST, which is reassuring",
   ("Nonreactive NST, which is non-reassuring", "Nonreactive means no accelerations with fetal movement; this tracing has accelerations.", "reverses reactive and nonreactive"),
   ("Reactive NST, which is non-reassuring", "A reactive NST is reassuring, not non-reassuring.", "reverses reactive and nonreactive"),
   ("Nonreactive NST, which is reassuring", "A nonreactive NST is non-reassuring, and this tracing is reactive.", "reverses reactive and nonreactive")],
  "The NST assesses fetal oxygenation and autonomic function: in a healthy fetus with an intact CNS, about 90% of gross body movements cause FHR accelerations. A reactive NST (accelerations of 15 beats/min lasting 15 seconds with fetal movement) is reassuring. A nonreactive NST has no accelerations with movement and is non-reassuring. The response is blunted by hypoxia or acidosis, drugs, fetal sleep and some anomalies. (Antepartum notes)")

Q("a3", "sata",
  "A client at 32 weeks is scheduled for a biophysical profile. Which components should the nurse tell her will be evaluated? Select all that apply.",
  ["*Fetal breathing movements",
   "*Fetal body movement",
   "*Fetal tone",
   "*Fetal heart rate activity (NST)",
   "*Amniotic fluid index",
   ("Maternal blood glucose", "Maternal glucose can change fetal movement, but it is not one of the five BPP criteria.", None),
   ("Cervical dilation", "Cervical dilation is part of the Bishop score for induction, not the BPP.", None)],
  "The biophysical profile is the “intrauterine Apgar score” and has five criteria after 28 weeks: fetal breathing movements, body movement, tone, FHR activity (the NST) and the amniotic fluid index. The AFI is the indicator of chronic fetal compromise. Like the newborn Apgar, it scores how well the fetus is adapting. (Antepartum notes)")

Q("a3", "fill",
  "A client at 30 weeks is taught the Cardiff count-to-ten method. The nurse tells her to notify her provider if she feels fewer than 10 movements in _____.",
  ["*3 hours",
   ("1 hour", "One hour is the shorter evaluation many providers prefer, but its target is 6 movements, not 10.", "mixes the Cardiff limit with the short-count targets"),
   ("30 minutes", "Thirty minutes is the short evaluation with a target of more than 4 kicks.", "mixes the Cardiff limit with the short-count targets"),
   ("12 hours", "Twelve hours is far past the 3-hour limit; waiting that long delays care for a fetus in trouble.", None)],
  "Kick counts start at 27-28 weeks: daily, about 1 hour after a meal, the client lies on her side and counts movements until 10 are felt, keeping a record. If fewer than 10 are felt in 3 hours, she notifies her provider. Many providers prefer a shorter evaluation: more than 4 kicks in 30 minutes, 6 in one hour, or more than 10 in two hours. Less activity in a previously active fetus may reflect a disturbance of placental function. (Antepartum notes)")

Q("a3", "mc",
  "The nurse has taught a 28-week client how to do daily fetal kick counts. Which statement by the client indicates a need for further teaching?",
  ["*“I'll do my counts first thing in the morning before I eat, lying flat on my back.”",
   ("“I'll do the counts about an hour after a meal.”", "This is correct: counts are done about 1 hour after a meal, when the fetus is usually active.", None),
   ("“I'll lie on my side while I count.”", "This is correct: side-lying is the taught position, and it avoids supine hypotension.", None),
   ("“I'll write down how long it takes to feel 10 movements.”", "This is correct: the client notes how long it takes to reach 10 kicks and keeps a record.", None)],
  "Kick counts are done daily from 27-28 weeks, about 1 hour after a meal, lying on the side, counting until 10 movements are felt and recording the time. Counting fasting and lying flat on the back is wrong twice: maternal glucose affects fetal movement, and the supine position causes supine hypotension. The client reports fewer than 10 movements in 3 hours. (Antepartum notes)")

Q("a3", "order",
  "A client at 33 weeks with a possible early delivery asks how the baby's lungs mature. Place these fetal lung maturity markers in the order they appear, earliest first.",
  ["Surfactant increases significantly (about 34 weeks)",
   "The L/S (lecithin/sphingomyelin) ratio rises significantly (about 35 weeks)",
   "Phosphatidylglycerol (PG) appears (about 36 weeks)"],
  "Surfactant keeps the alveoli from collapsing, and its absence causes respiratory distress syndrome. It increases significantly at about 34 weeks. Its phospholipids show up next: the L/S ratio rises significantly at about 35 weeks, and phosphatidylglycerol (PG) appears at 36 weeks and gives the definitive maturity assessment. Amniocentesis measures them. (Antepartum notes)")

Q("a3", "mc",
  "An amniocentesis is done at 36 weeks to help decide when a client with preeclampsia should deliver. Which result gives the definitive assessment of fetal lung maturity?",
  ["*Phosphatidylglycerol (PG) is present",
   ("Alpha-fetoprotein is elevated", "AFP is a fetal protein that may signal neural tube defects, abdominal wall anomalies, trisomy or fetal demise; it does not measure lung maturity.", "confuses AFP with lung maturity testing"),
   ("The L/S ratio has begun to rise", "The L/S ratio rises at about 35 weeks, but PG is the definitive maturity marker.", "stops at the L/S ratio"),
   ("Inhibin-A is normal", "Inhibin-A is part of the quad screen for chromosomal risk, not a lung test.", None)],
  "Surfactant is made of phospholipids. The lecithin/sphingomyelin ratio increases significantly at about 35 weeks, and phosphatidylglycerol (PG) appears at 36 weeks as the definitive maturity assessment. Amniocentesis is used to assess fetal lung maturity (L/S and PG) when early delivery is being considered, as in preeclampsia. (Antepartum notes)")

Q("a3", "tf",
  "A client at 32 weeks reports that her usually active baby has been moving much less since yesterday. Decreased activity in a previously active fetus may reflect a disturbance in placental function.",
  (True, "A drop in activity in a fetus that used to be active may reflect a placental problem and needs evaluation.", "dismisses decreased fetal movement"),
  "Fetal activity expresses the fetus's condition in utero. Decreased activity in a previously active fetus may reflect a disturbance of placental function, so the nurse treats it as a danger sign rather than reassuring the client. Fetal sleep, maternal glucose, medications and exercise also affect movement, which is why counts follow a set routine. (Antepartum notes)")

Q("a3", "tf",
  "A client at 31 weeks with vaginal bleeding is sent for an ultrasound. Ultrasound cannot tell placenta previa apart from abruptio placentae.",
  (False, "Ultrasound placental evaluation does differentiate placenta previa from abruptio placentae.", "underestimates ultrasound"),
  "Ultrasound evaluates placental location and grading and differentiates placenta previa from abruptio placentae. That matters because a previa means no vaginal exams, while an abruption needs close monitoring for concealed bleeding. True version: ultrasound can distinguish a previa from an abruption. (Antepartum notes)")

# ---- a4 Genetic testing and counseling ----
Q("a4", "mc",
  "A 37-year-old client's genetic screening bloodwork comes back abnormal. She asks the nurse, “Does this mean my baby has Down syndrome?” Which response by the nurse is best?",
  ["*“This blood test is a screening. It shows a higher risk, not a diagnosis; follow-up diagnostic testing can give you more information.”",
   ("“Yes, an abnormal screen confirms a trisomy.”", "A screen identifies risk factors; only diagnostic testing confirms a chromosomal abnormality.", "treats a screening result as a diagnosis"),
   ("“Your result means your baby probably has Down syndrome, so you should consider your options.”", "The nurse does not interpret results or steer decisions; the nurse supports the client and reinforces that screening is not diagnosis.", "thinks the nurse interprets genetic results"),
   ("“Don't worry, these screens are usually wrong.”", "This is false reassurance; an abnormal screen needs diagnostic follow-up.", "gives false reassurance")],
  "Genetic screening bloodwork is a screening, not a diagnostic test: it assesses for risk factors for abnormalities. The nurse's role is to support the client, not to interpret results, and to reinforce that screening is not diagnosis and that follow-up diagnostic testing is needed. Accurate information and caring communication help the client cope. (study guide)", lp=True)

Q("a4", "sata",
  "The nurse reviews histories at a prenatal clinic. Which clients have risk factors for genetic disease that may benefit from prenatal diagnosis? Select all that apply.",
  ["*A 36-year-old client pregnant for the first time",
   "*A client whose partner carries a balanced translocation",
   "*A client with a history of three pregnancy losses",
   "*A client who was adopted and does not know her family history",
   "*A client whose first child has a known genetic disorder",
   ("A 24-year-old client with no personal or family history of genetic disease", "Without age 35+ or a history of genetic disorders, infertility, loss or an unknown family history, this client has none of the listed risk factors.", None),
   ("A client whose only risk is a previous cesarean birth", "A prior cesarean raises the risk of uterine rupture, not genetic disease.", "mixes obstetric risk with genetic risk")],
  "Risk factors for genetic disease that may benefit from prenatal diagnosis are maternal age 35+, a balanced translocation, a history of a genetic disorder, a history of infertility or repeated pregnancy loss, and an unknown family history (an adoptee). A thorough history comes first, then a genogram or pedigree, and possibly a karyotype. The nurse identifies at-risk families and refers them to genetic counseling. (Antepartum notes)")

Q("a4", "cloze",
  "A nurse is preparing teaching on prenatal testing options for a 38-year-old client. Match each description to the test.",
  [("Earliest diagnosis (12-13 6/7 weeks), results within days, but no amniotic fluid for AFP", "Chorionic villus sampling (CVS)"),
   ("Done at 15+ weeks, results take several weeks; can also assess fetal lung maturity", "Amniocentesis"),
   ("Maternal blood drawn at 15-18 weeks that may signal a neural tube defect", "Maternal serum AFP (MsAFP)"),
   ("Non-invasive imaging that also guides other procedures", "Ultrasound")],
  "CVS is done in the first trimester (12-13 6/7 weeks) for the earliest diagnosis with results within days, but no amniotic fluid is drawn so AFP cannot be done, and it carries a greater risk of pregnancy loss than amniocentesis. Amniocentesis is done at 15+ weeks, results take several weeks, and it also assesses lung maturity, amnionitis and Rh sensitization. MsAFP is drawn at 15-18 weeks; an abnormal result needs follow-up. Ultrasound is non-invasive and guides amniocentesis and CVS. (Antepartum notes)",
  rows={"Earliest diagnosis (12-13 6/7 weeks), results within days, but no amniotic fluid for AFP": "A client at 12 weeks wants the earliest possible diagnostic test, with results within days, and understands it cannot measure AFP. Which test should the nurse prepare her for?",
        "Done at 15+ weeks, results take several weeks; can also assess fetal lung maturity": "A client at 16 weeks will have a test that takes several weeks for results and can also be used later to assess fetal lung maturity. Which test is the nurse preparing her for?"})

Q("a4", "mc",
  "A couple who both carry the gene for cystic fibrosis is referred for genetic counseling. Which action by the nurse is within the nurse's role?",
  ["*Assess what the couple understands and what information they want, and coordinate care with the genetics professionals",
   ("Explain what the fetal karyotype result means for their baby", "Interpreting results belongs to the provider and genetics team; the nurse supports and reinforces.", "thinks the nurse interprets genetic results"),
   ("Recommend which testing option they should choose", "Counseling gives accurate information so the couple can decide; the nurse does not choose for them.", None),
   ("Schedule an invasive test before discussing its risks", "Before any procedure the nurse explains and prepares, including the risks of invasive fetal karyotyping.", None)],
  "The nurse's role in genetic counseling is assessment (families at risk, their understanding of the disorder and what information they want), communication and teaching (accurate information about the disorder, genetic concepts and testing procedures), acting as liaison for continuity of care between the family and genetics professionals, and psychosocial care with coping strategies and support-group referral. The nurse explains, prepares, assists, supports and teaches around procedures. (Antepartum notes)")

Q("a4", "tf",
  "A client with a family history of hemophilia asks when genetic testing is best done. The nurse explains that testing before conception is preferred over testing during pregnancy.",
  (True, "Preconceptual testing is best; it gives the family information before a pregnancy begins.", None),
  "Preconceptual testing is preferred over prenatal testing. It starts with a thorough history and assessment, then a genogram or pedigree, and possibly maternal and paternal karyotypes, without the risks of an invasive fetal procedure. Families with known inherited diseases such as CF or hemophilia are referred for genetic counseling. (Antepartum notes)")

Q("a4", "mc",
  "A client at 12 weeks is choosing between chorionic villus sampling and a later amniocentesis. Which disadvantage of CVS should the nurse include in the teaching?",
  ["*It carries a greater risk of pregnancy loss than amniocentesis, and AFP cannot be measured",
   ("Results take several weeks to come back", "Slow results are a disadvantage of amniocentesis; CVS results come back within days.", "swaps CVS and amniocentesis"),
   ("It cannot be done until 15 weeks or later", "The 15+ week timing belongs to amniocentesis; CVS is done at 12-13 6/7 weeks.", "swaps CVS and amniocentesis"),
   ("It gives the latest diagnosis of all the prenatal tests", "CVS gives the earliest diagnosis, not the latest.", "swaps CVS and amniocentesis")],
  "CVS is done in the first trimester (12-13 6/7 weeks) and gives the earliest diagnosis, with results within days. Its disadvantages are that no amniotic fluid is drawn, so AFP cannot be done, and it has a greater risk of pregnancy loss than amniocentesis. Amniocentesis is done later (15+ weeks) and results take several weeks. (Antepartum notes)")

# ---- a5 Diabetes in pregnancy ----
Q("a5", "mc",
  "A woman diagnosed with pregestational diabetes is discussing her diagnosis with the nurse at her first prenatal appointment. What anticipatory guidance would the nurse provide this patient?",
  ["*“Watch for signs and symptoms of preterm labor.”",
   ("“If your fasting blood glucose is under 95, you don't need to check it again.”", "Pregnant diabetics need frequent glucose monitoring throughout pregnancy because insulin needs fluctuate.", "stops glucose monitoring too early"),
   ("“The risk of diabetic ketoacidosis (DKA) is highest in the first trimester.”", "The guidance in your materials centers on fluctuating insulin needs and frequent monitoring; this statement is not part of it and is not the priority teaching.", None),
   ("“Insulin needs will most likely decrease over the course of the pregnancy.”", "Insulin needs fluctuate in pregnancy, which is why close glucose monitoring and perinatal management are needed; they do not simply fall.", "thinks insulin needs steadily drop")],
  "Pregnancy is a diabetogenic state, and pregnant diabetics risk complications related to fluctuating insulin needs, infection, PIH, hydramnios, labor dystocia and possible cesarean. Newborn risks include macrosomia, immaturity or early delivery, operative delivery and hypoglycemia after delivery, so teaching the signs of preterm labor is key anticipatory guidance. These clients need frequent glucose monitoring, antepartum testing of fetal well-being and close perinatal management. (High Risk OB quiz)", lp=True)

Q("a5", "sata",
  "A client with gestational diabetes asks how her diabetes could affect her baby. Which newborn risks should the nurse include? Select all that apply.",
  ["*Macrosomia (a large baby)",
   "*Hypoglycemia after delivery",
   "*Immaturity from early delivery",
   "*Operative delivery",
   ("Hyperglycemia after delivery", "The newborn of a diabetic mother is at risk for HYPOglycemia after delivery, not hyperglycemia.", "confuses hypo- with hyperglycemia"),
   ("Neonatal withdrawal needing methadone", "Withdrawal care belongs to the infant of a drug-dependent mother, not a diabetic mother.", None)],
  "Newborn risks of a diabetic pregnancy are macrosomia, immaturity or early delivery, operative delivery, and hypoglycemia after delivery. The fetus has been making extra insulin in response to maternal glucose; once the cord is cut that supply stops while the extra insulin remains, so the baby's glucose drops. Gestational diabetics are also at risk for developing diabetes later in life. (Antepartum notes)")

Q("a5", "tf",
  "A client whose gestational diabetes was controlled with diet asks about the future. The nurse tells her she has no increased risk of developing diabetes later in life.",
  (False, "Gestational diabetics are at risk for developing diabetes later in life, even when diet-controlled.", "thinks GDM risk ends at delivery"),
  "Gestational diabetes can be diet and exercise controlled or need insulin, but either way the client is at risk for developing diabetes later in life. Delivery typically resolves the gestational diabetes itself, which is why follow-up teaching matters. True version: a client with GDM has an increased risk of diabetes later in life. (Antepartum notes)")

# ---- a6 Teen and AMA pregnancy ----
Q("a6", "sata",
  "A 14-year-old client presents for her first prenatal visit at 24 weeks. Which risks should the nurse anticipate for this client? Select all that apply.",
  ["*Late or absent prenatal care because of denial of pregnancy",
   "*Anemia from nutritional deficits",
   "*Preeclampsia",
   "*Low-birth-weight baby",
   "*Cesarean birth related to cephalopelvic disproportion",
   ("Multiple gestation", "Multiple gestation is a risk of advanced maternal age (35+), not of teen pregnancy.", "swaps teen and AMA risks"),
   ("Trisomy in the fetus", "Trisomies are a risk of advanced maternal age, not of teen pregnancy.", "swaps teen and AMA risks")],
  "Teen pregnancy risks, especially under age 15, include denial of pregnancy leading to late or absent prenatal care, nutritional deficits (anemia), preeclampsia, cesarean birth (CPD risk in very young teens), low-birth-weight babies and fetal or neonatal mortality. Social risks include lack of support, interrupted education and inadequate immunizations. Teens aged 15-19 also have a higher incidence of STIs and drug or alcohol use. (Antepartum notes)")

Q("a6", "cloze",
  "A nurse is screening four prenatal clients for risks. Match each risk profile to the client it best fits.",
  [("Trisomies and multiple gestation", "A 39-year-old client (AMA)"),
   ("Denial of pregnancy with late or absent prenatal care", "A 14-year-old client"),
   ("Low birth weight, SGA and SIDS in the infant", "A client exposed to tobacco smoke"),
   ("Macrosomia and newborn hypoglycemia", "A client with gestational diabetes")],
  "Advanced maternal age (35+) brings infertility, preeclampsia, bleeding problems, cesarean birth, trisomies and multiple gestations. Teens, especially under 15, risk denial of pregnancy with late prenatal care, anemia, preeclampsia, CPD and LBW. Environmental tobacco smoke is linked to LBW, SGA, SIDS and spontaneous abortion. Gestational diabetes brings macrosomia and newborn hypoglycemia. (Antepartum notes)",
  extras=[("A client receiving magnesium sulfate", "Magnesium sulfate is a preeclampsia medication; it is not a risk profile on this list.", None)])

Q("a6", "tf",
  "A 16-year-old client at 20 weeks is at increased risk for delivering a small-for-gestational-age baby.",
  (True, "Teen pregnancies carry a risk of an SGA, low-birth-weight baby, along with malnutrition and less prenatal care.", "underrates teen pregnancy risk"),
  "Teen pregnancies risk malnutrition, an SGA baby, less prenatal care and social isolation. Nutritional deficits and late prenatal care both limit fetal growth, which is why teens are linked to low-birth-weight babies. The nurse plans nutrition teaching and support. (lecture summary)")

Q("a6", "mc",
  "The nurse is teaching a 38-year-old client pregnant for the first time about risks related to her age. Which statement by the client indicates understanding?",
  ["*“I'm at higher risk for preeclampsia and for a baby with a trisomy such as Down syndrome.”",
   ("“My age makes a cesarean birth less likely.”", "Cesarean birth is MORE likely with advanced maternal age.", None),
   ("“Twins are less likely at my age.”", "Multiple gestation is more likely with advanced maternal age.", None),
   ("“My biggest risk is anemia from poor nutrition.”", "Nutritional anemia is a teen-pregnancy risk, not the key AMA risk.", "swaps teen and AMA risks")],
  "Advanced maternal age (35 or older) carries risks of infertility, preeclampsia, bleeding problems, cesarean birth, fetal or neonatal mortality, trisomies and multiple gestations, plus stress and a harder adjustment to parenting. Benefits can include financial stability, emotional maturity and secure relationships. AMA is also a genetic risk factor, so these clients are offered prenatal diagnosis. (Antepartum notes)")

# ---- a7 Substances, medications and HIV ----
Q("a7", "mc",
  "During a first prenatal visit, the nurse needs to take a substance-use history. Which approach by the nurse is best?",
  ["*Ask nonjudgmental questions, starting with over-the-counter drugs, then prescriptions, then recreational or illegal drugs",
   ("Start with illegal drug use because it carries the greatest fetal risk", "Opening with illegal drugs feels accusatory; the order is OTC, then prescribed, then recreational.", None),
   ("Skip the questions unless the client appears intoxicated", "Every client is assessed; substance use is often hidden.", None),
   ("Order a drug screen first and ask questions only if it is positive", "A drug screen may be added, but the assessment comes first with every client.", None)],
  "Substance use in pregnancy is always assessed first with nonjudgmental questions, moving from OTC to prescribed to recreational or illegal drugs. Starting with the least threatening questions builds trust and gets honest answers. Any drug may harm the fetus under certain circumstances, so OTC drugs such as aspirin are asked about too. (lecture summary)")

Q("a7", "sata",
  "A client at 33 weeks arrives with sudden, severely painful contractions. The nurse suspects recent cocaine use. Which findings support this? Select all that apply.",
  ["*Diaphoresis",
   "*Increased blood pressure and temperature",
   "*Dilated pupils",
   "*Fetal tachycardia with excessive fetal activity",
   ("Constricted pupils", "Recent cocaine use causes dilated pupils, not constricted ones.", "reverses the pupil finding"),
   ("Fetal bradycardia", "Cocaine causes fetal tachycardia and excessive activity.", None)],
  "Signs of recent cocaine use are diaphoresis, increased BP and temperature, irregular respirations, dilated pupils, angry or paranoid reactions, and preterm labor with sudden-onset, severely painful contractions (possibly abruption). The fetus shows tachycardia and excessive activity. Cocaine's vasoconstriction is what links it to abruption. (Antepartum notes)")

Q("a7", "mc",
  "The nurse reviews four prenatal records. Which finding should the nurse recognize as a behavior associated with substance abuse?",
  ["*Missed prenatal appointments with inadequate weight gain",
   ("Asking many questions about labor", "Questions show engagement in care, not a substance-use behavior.", None),
   ("Nesting at 38 weeks", "Nesting is a premonitory sign of labor.", None),
   ("Mild ankle swelling at 36 weeks", "Pedal edema is a normal third-trimester discomfort.", None)],
  "Behaviors associated with substance abuse are late prenatal care and failure to keep appointments, inconsistent follow-through, poor grooming, inadequate weight gain, defensive or hostile reactions, and anger or apathy about the pregnancy. Recognizing them lets the nurse assess further and refer. (Antepartum notes)")

Q("a7", "tf",
  "A client at 6 weeks asks whether a medication is safer early or late in pregnancy. The fetus is in greatest danger from drugs at the end of pregnancy.",
  (False, "The fetus is in greatest danger at the BEGINNING of pregnancy, when organs are forming.", "thinks late pregnancy is the riskiest for drugs"),
  "The principles of drug use in pregnancy are that any drug may be detrimental to the fetus under certain circumstances, that the fetus is in greatest danger at the beginning of pregnancy, and that drugs with the lowest molecular weight cross over and produce the greatest damage. That is why the nurse teaches every client to consult the provider before taking any medication, including OTC drugs. True version: the fetus is in greatest danger at the beginning of pregnancy. (Antepartum notes)")

Q("a7", "tf",
  "A pregnant client asks which drugs reach the baby. Drugs with the lowest molecular weight cross the placenta and produce the greatest damage.",
  (True, "Small, low-molecular-weight drugs cross the placenta most readily and cause the most damage.", None),
  "Not all drugs cross the placenta. Those with the lowest molecular weight cross over and produce the greatest damage, and any drug may be harmful under certain circumstances. The nurse teaches the client to consult the provider before taking any medication and teaches about teratogenic effects. (Antepartum notes)")

Q("a7", "mc",
  "A newborn of a drug-dependent mother is admitted to the NICU with tremors and a high-pitched cry. Which nursing action is most appropriate?",
  ["*Swaddle the infant and keep the environment low-stimulation",
   ("Place the infant in a bright, busy area for close observation", "Stimulation worsens withdrawal; care is low stimulation.", None),
   ("Give frequent tactile stimulation to calm the infant", "Extra handling is stimulation; swaddling and quiet calm the infant.", None),
   ("Avoid methadone because it is an opioid", "Methadone and/or phenobarbital or clonidine are given as ordered to manage withdrawal.", None)],
  "The infant of a drug-dependent mother is swaddled, kept in a low-stimulation environment, and treated with methadone and/or phenobarbital or clonidine as ordered in the NICU. The mother is commonly treated with oral methadone. The nurse anticipates this care, refers recreational drug users and teaches about teratogens. (Antepartum notes)")

Q("a7", "cloze",
  "A pregnant client asks what the letter on her medication's pregnancy label means. Match each description to the former FDA pregnancy risk category.",
  [("No risk demonstrated in any trimester", "A"),
   ("No adverse effects in animals; no human studies available", "B"),
   ("Definite fetal risks", "D"),
   ("Absolute fetal abnormalities; contraindicated in pregnancy", "X")],
  "The former (still used) FDA categories are A (no risk in any trimester), B (no adverse effects in animals, no human studies), C (adverse reactions in animals, no human studies; give only after weighing adverse effects), D (definite fetal risks) and X (absolute fetal abnormalities, contraindicated). The current labeling replaces the letters with Pregnancy, Lactation, and Females and Males of Reproductive Potential sections. (Antepartum notes)",
  extras=[("C", "Category C means animal studies show an adverse reaction with no human studies; give only after the adverse effects are considered.", None)])

Q("a7", "tf",
  "A client who drinks alcohol daily asks how it could affect her baby. Fetal alcohol syndrome is limited to low birth weight; the brain and heart are not affected.",
  (False, "FAS includes craniofacial anomalies, growth restriction, brain, spinal and cardiac defects, and behavioral and intellectual disabilities.", "underrates fetal alcohol effects"),
  "Fetal alcohol syndrome includes craniofacial anomalies, growth restriction, brain, spinal and cardiac defects, and behavioral disturbances with developmental and intellectual disabilities. No amount of alcohol has been shown to be safe. True version: FAS affects the face, growth, brain, spine and heart, not only birth weight. (Antepartum notes)")

# ---- a8 Danger signs and trimester teaching ----
Q("a8", "sata",
  "A client at 34 weeks is being taught third-trimester danger signs. Which findings should the nurse tell her to report right away? Select all that apply.",
  ["*Blurred or changed vision",
   "*Headache",
   "*Swelling of the hands and face",
   "*Leaking of fluid from the vagina",
   "*Decreased fetal movement",
   ("Swelling of the feet at the end of the day", "Pedal edema is a normal third-trimester discomfort; hand and facial edema is the danger sign.", "confuses pedal with facial edema"),
   ("Backache and trouble sleeping", "Backache and insomnia are third-trimester discomforts.", "confuses discomforts with danger signs")],
  "Third-trimester danger signs are visual disturbance, headache, hand and facial edema, fever, vaginal bleeding, abdominal pain or contractions, PROM, and decreased or absent fetal movement. Headache, vision change and facial edema point to preeclampsia, and leaking fluid to ROM. Pedal edema, backache and insomnia are expected discomforts. (Antepartum notes)")

Q("a8", "mc",
  "A client at 29 weeks calls the clinic. She reports Braxton-Hicks contractions that have become more frequent and stronger over the last few hours. Which action should the nurse take?",
  ["*Tell her to come in now to be evaluated for preterm labor",
   ("Reassure her that Braxton-Hicks contractions are normal and tell her to rest at home", "Braxton-Hicks that increase in frequency and intensity in the early third trimester may be preterm labor and need urgent evaluation.", "dismisses increasing contractions as normal"),
   ("Tell her to call back if they continue for another 24 hours", "Waiting delays urgent care for possible preterm labor.", "dismisses increasing contractions as normal"),
   ("Advise her to schedule a visit for next week", "Possible preterm labor is urgent, not a routine visit.", "dismisses increasing contractions as normal")],
  "In the early third trimester, Braxton-Hicks contractions that begin to increase in frequency and intensity could be an indicator of preterm labor and require urgent intervention. Uterine contractions are a third-trimester danger sign, and the signs of preterm labor are taught in the second and third trimesters. Bringing the client in allows a cervical check, since cervical change is what separates true from false labor. (study guide)", lp=True)

Q("a8", "mc",
  "A client at 24 weeks becomes dizzy and short of breath while lying flat for a fundal height measurement. Which action should the nurse take first?",
  ["*Turn the client onto her left side",
   ("Place the client in Trendelenburg position", "Head-down with the client still on her back keeps the uterus on the vena cava.", "treats it as plain hypotension"),
   ("Raise the head of the bed while she stays on her back", "She is still supine, so the uterus still compresses the vena cava.", None),
   ("Apply oxygen and keep her supine", "Oxygen does not relieve the compression; the position must change first.", None),
   ("Check her blood glucose", "Glucose is not the cause here; the timing on her back points to supine hypotension.", None)],
  "Supine hypotension is a second-trimester discomfort: lying on her back lets the heavy uterus compress the vena cava, reducing blood return, which causes dizziness and shortness of breath. Positioning the client on her left side relieves it immediately. The same principle protects placental perfusion in labor (left lateral, hip wedge). (lecture summary)")

Q("a8", "tf",
  "A client at 8 weeks reports needing to urinate often. Urinary frequency in the first trimester is a danger sign the nurse should report.",
  (False, "First-trimester urinary frequency is a normal discomfort; first-trimester danger signs are vaginal bleeding, abdominal cramping and severe, prolonged vomiting.", "confuses discomforts with danger signs"),
  "First-trimester discomforts include breast tenderness or tingling, urinary frequency, nausea, vomiting and ptyalism, nasal stuffiness or epistaxis, fatigue and mood swings. First-trimester danger signs are vaginal bleeding, abdominal cramping and severe, prolonged vomiting. Teaching the difference tells the client when to call. True version: first-trimester urinary frequency is an expected discomfort. (Antepartum notes)")

Q("a8", "tf",
  "A client at 22 weeks reports burning when she urinates. Burning or painful urination in the second trimester is a danger sign that should be reported.",
  (True, "Burning or painful urination is on the second-trimester danger-sign list and needs evaluation.", "confuses discomforts with danger signs"),
  "Second-trimester danger signs are vaginal bleeding, burning or painful urination, fever, reduced or absent fetal movement, nausea and vomiting, abdominal pain or cramping, and swelling of the face or fingers, headache, visual disturbances or epigastric pain. Painful urination suggests infection, which needs treatment. Second-trimester teaching also covers the signs of preterm labor. (Antepartum notes)")

Q("a8", "cloze",
  "A nurse is teaching a prenatal class about common discomforts. Match each group of discomforts to the trimester when it is expected.",
  [("Ptyalism, nasal stuffiness and mood swings", "First trimester"),
   ("Striae gravidarum, spider nevi and supine hypotension", "Second trimester"),
   ("Dyspnea, insomnia and Braxton-Hicks contractions", "Third trimester")],
  "First-trimester discomforts are breast tingling, urinary frequency, nausea and vomiting with ptyalism, nasal stuffiness or epistaxis, fatigue and mood swings. Second-trimester discomforts include an enlarged abdomen, headaches, striae gravidarum, spider nevi, food cravings, supine hypotension, constipation, heartburn, leg cramps, groin pain and leukorrhea. Third-trimester discomforts are dyspnea, backache, insomnia, Braxton-Hicks, leg cramps, constipation, indigestion, pedal edema, fatigue, vaginal discharge and urinary frequency. (Antepartum notes)",
  extras=[("Fourth trimester", "The fourth trimester is the postpartum period, discussed in first-trimester teaching about sexual activity; it is not a time of pregnancy discomforts.", None)])

Q("a8", "mc",
  "A client at 20 weeks calls the clinic with abdominal pain. Which set of questions should the nurse use to assess the pain?",
  ["*Onset, location, duration, character, aggravating and relieving factors, timing and severity",
   ("Heart rate, respiratory effort, muscle tone, reflex irritability and color", "These are the five Apgar signs used to score a newborn.", None),
   ("Dilation, effacement, station, cervical consistency and cervical position", "These make up the Bishop score for cervical readiness before induction.", None),
   ("Breathing movements, body movement, tone, FHR reactivity and amniotic fluid", "These are the five biophysical profile criteria for fetal well-being.", None)],
  "Abdominal pain in pregnancy is assessed with the OLDCARTS framework: onset, location, duration, character, aggravating factors, relieving factors, timing and severity. A complete pain history helps separate expected discomforts from danger signs such as abdominal pain and cramping. The other lists score the newborn (Apgar), the cervix (Bishop) and the fetus (BPP). (lecture summary)")

Q("a8", "blanks",
  "A nurse is reviewing general prenatal recommendations. All women of childbearing age should get good nutrition and {0}, and every pregnant client should be screened for {1}.",
  [["*folic acid", ("aspirin", "Aspirin is an OTC drug listed among medications that may be teratogenic, not a universal recommendation.", None), ("caffeine", "Caffeine is grouped with alcohol and tobacco as a substance to ask about, not a recommendation.", None)],
   ["*abuse", ("group B strep at the first visit", "The GBS culture is done at 35-37 weeks, not at the first visit.", "mixes up the lab timeline"), ("gestational diabetes at the first visit (low risk)", "Low-risk clients are screened for GDM at 24-28 weeks.", "mixes up the lab timeline")]],
  "General prenatal recommendations are good nutrition and folic acid for all women of childbearing age, early and regular prenatal care, teaching the signs of preterm labor, modified work conditions, outreach education, and screening all women for abuse. Community programs cover alcohol dangers, Back to Sleep, tobacco smoke, postpartum depression, shaken baby syndrome and car seats. (Antepartum notes)")
