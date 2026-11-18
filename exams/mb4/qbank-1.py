# MEDICATION MATH, IPV, CONTRACEPTION & ABORTION, INFERTILITY & GENETICS
# Sources: practice quiz, worksheets, Family Planning / Special Needs / Women's Health slides; Unit 3 notes for the math.

# ---- m1 Medication math (setups from the Unit 3 Intrapartum and High Risk OB notes) ----
Q("m1", "mc",
  "An induction is ordered for a 30-year-old client: oxytocin 30 units in 500 mL LR, start at 2 milliunits/min. At what rate in mL/hr should the nurse set the pump?",
  ["*2 mL/hr", ("120 mL/hr", "120 is milliunits per hour; it was never divided by the 60 milliunits/mL concentration.", None),
   ("20 mL/hr", "20 mL/hr would deliver 20 milliunits/min, the maximum dose.", None), ("0.03 mL/hr", "This divides 2 by 60 without converting minutes to hours.", None)],
  "Set up the units first: 30 units = 30,000 milliunits in 500 mL = 60 milliunits/mL. The dose is 2 milliunits/min x 60 = 120 milliunits/hr, and 120 / 60 = 2 mL/hr. With this standard bag, milliunits/min equals mL/hr. (Intrapartum notes)",
  num={"answer": 2, "unit": "mL/hr", "setup": "30,000 milliunits / 500 mL = 60 milliunits/mL. 2 milliunits/min x 60 = 120 milliunits/hr. 120 / 60 = 2 mL/hr.",
       "accept": {"2.0": "Right number, but write 2: a trailing zero can be misread as 20."},
       "wrong": {"120": "120 is milliunits per hour; divide by 60 milliunits/mL.", "0.033": "You did not convert minutes to hours (x 60).", "20": "20 mL/hr would give 20 milliunits/min."}})

Q("m1", "mc",
  "An oxytocin infusion (30 units in 500 mL) started at 2 milliunits/min is increased by 2 milliunits/min every 30 minutes. After 2 hours of increases, at what rate in mL/hr is the pump running?",
  ["*10 mL/hr", ("8 mL/hr", "8 counts only 3 increases; 2 hours at every 30 minutes is 4.", None),
   ("6 mL/hr", "6 counts only 2 increases.", None), ("20 mL/hr", "20 is the maximum dose, not reached here.", None)],
  "Two hours at one increase every 30 minutes is 4 increases: 2 + (4 x 2) = 10 milliunits/min. At 60 milliunits/mL, 10 milliunits/min x 60 = 600 milliunits/hr, and 600 / 60 = 10 mL/hr. The maximum is 20 milliunits/min before consulting the MD. (Intrapartum notes)",
  num={"answer": 10, "unit": "mL/hr", "setup": "4 increases in 2 hours. 2 + 4 x 2 = 10 milliunits/min. 10 x 60 = 600 milliunits/hr; 600 / 60 = 10 mL/hr.",
       "wrong": {"8": "8 counts only 3 increases.", "6": "6 counts only 2 increases.", "600": "600 is milliunits per hour; divide by 60."}})

Q("m1", "mc",
  "Magnesium sulfate 40 g in 1,000 mL is ordered at 2 g/hr after the loading dose. At what rate in mL/hr should the nurse set the pump?",
  ["*50 mL/hr", ("25 mL/hr", "25 mL/hr delivers only 1 g/hr.", None),
   ("80 mL/hr", "80 mL/hr delivers 3.2 g/hr.", None), ("20 mL/hr", "This divides 40 by 2 instead of finding mL per gram.", None)],
  "Find the concentration: 40 g / 1,000 mL = 0.04 g/mL (25 mL per gram). Then 2 g/hr / 0.04 g/mL = 50 mL/hr. Maintenance magnesium runs at 1-2 g/hr after a 4-6 g loading dose. (High Risk OB Part 2 notes)",
  num={"answer": 50, "unit": "mL/hr", "setup": "40 g / 1,000 mL = 0.04 g/mL. 2 / 0.04 = 50 mL/hr.",
       "wrong": {"25": "25 mL/hr gives only 1 g/hr.", "20": "You divided 40 by 2.", "80": "80 mL/hr gives 3.2 g/hr."}})

Q("m1", "mc",
  "A magnesium sulfate loading dose of 4 g is ordered from a bag of 40 g in 1,000 mL. How many mL contain the loading dose?",
  ["*100 mL", ("10 mL", "10 mL holds only 0.4 g.", None), ("160 mL", "160 mL holds 6.4 g.", None), ("40 mL", "40 mL holds only 1.6 g.", None)],
  "The bag holds 40 g in 1,000 mL, so each gram is in 25 mL. A 4 g loading dose is 4 x 25 = 100 mL. The loading dose is 4-6 g IV, then 1-2 g/hr. (High Risk OB Part 2 notes)",
  num={"answer": 100, "unit": "mL", "setup": "1,000 mL / 40 g = 25 mL per g. 4 g x 25 mL/g = 100 mL.",
       "wrong": {"10": "10 mL is only 0.4 g; 1 g is in 25 mL.", "160": "160 mL would be 6.4 g.", "40": "40 mL would be 1.6 g."}})

# ---- i1 Intimate partner violence and trauma-informed care ----
Q("i1", "sata",
  "A 28-year-old female patient during a well-woman examination discloses to the clinic nurse that her partner has physically abused her on multiple occasions. Which nursing actions are most appropriate? Select all that apply.",
  ["*Assess the patient's immediate safety and emergency shelter needs.",
   "*Provide information regarding confidential community domestic violence resources.",
   "*Assist the patient in developing a personal safety and escape plan.",
   ("Advise the patient to immediately confront her partner and leave the household.", "Advising an immediate confrontation can increase the risk of severe harm or homicide.", "pushes the client to confront or leave"),
   ("Contact local law enforcement to file a mandatory police report without patient consent.", "Filing a report without the client's consent can increase her risk of harm.", "reports IPV without consent")],
  "Nursing care for intimate partner violence focuses on assessing immediate safety needs, offering safe shelter and confidential resource information, and collaborative safety planning. Advising immediate confrontation or filing a police report without the client's consent can increase her risk of severe harm or homicide. The client leads decisions about her own safety. (practice quiz)", lp=True)

Q("i1", "mc",
  "A nurse in the emergency department is evaluating a female patient presenting with facial contusions and arm bruising. Her partner remains at the bedside, answers all questions for her, and insists she fell down the stairs. What is the highest priority nursing action?",
  ["*Separate the patient from her partner and interview her in private.",
   ("Notify the attending physician to prescribe narcotic analgesics immediately.", "Pain matters, but the priority is a safe, private interview.", None),
   ("Document the physical injuries in detail and notify law enforcement.", "Documentation follows; interviewing her privately comes first, and reporting is her decision.", "reports IPV without consent"),
   ("Demand that the partner leave the hospital facility immediately.", "Confronting the partner can provoke retaliation; separate her calmly for a private assessment.", None)],
  "When IPV is suspected and a controlling partner is present, the priority is to separate the client safely and interview her in private, so she can describe the abuse and her safety without fear of retaliation. A partner who answers every question and gives a story that does not fit the injuries is a red flag. (practice quiz)", kw="highest priority", lp=True)

Q("i1", "mc",
  "A nurse is screening a 32-year-old client for intimate partner violence. Her partner insists on staying in the room. What should the nurse do before asking the screening questions?",
  ["*Find a reason to see the client alone, then screen in private",
   ("Ask the screening questions with the partner present", "Clients cannot answer safely with the abuser listening.", None),
   ("Skip screening because the partner seems caring", "Every client is screened; a controlling partner is a red flag.", None),
   ("Ask the partner whether there is abuse at home", "The abuser is not the source for the client's safety.", None)],
  "IPV can be physical, sexual or psychological. Screening and the safety interview happen in private, because a client cannot disclose abuse with the abuser present. Then the nurse assesses safety, provides confidential resources and helps with a safety plan. (Women's Health slides)", kw="before")

Q("i1", "tf",
  "A client discloses abuse but does not want the police called. The nurse should contact law enforcement without her consent anyway.",
  (False, "Reporting without the client's consent can increase her risk; the nurse assesses safety, gives resources and helps with a safety plan.", "reports IPV without consent"),
  "In IPV care the nurse assesses immediate safety, provides confidential community resources and helps build a safety and escape plan. Filing a police report without consent can increase the risk of severe harm. True version: the nurse supports the client's choices and safety planning. (practice quiz)", kw="without her consent")

Q("i1", "tf",
  "A nurse is caring for a client who discloses partner abuse. Helping the client build a personal safety and escape plan is an appropriate nursing action.",
  (True, "Collaborative safety planning is a core IPV nursing action.", None),
  "Appropriate IPV actions are assessing immediate safety and shelter needs, giving confidential domestic violence resources, and helping the client develop a personal safety and escape plan. (practice quiz)")

# ---- k1 How methods work and what makes them effective ----
Q("k1", "mc",
  "When conducting patient education regarding contraceptive options, which factor should the nurse emphasize as the single most critical determinant of a method's actual effectiveness in preventing pregnancy?",
  ["*The consistency and correctness of use by the individual.",
   ("The monetary cost and accessibility of the contraceptive product.", "Cost affects access, but not how well a method works once used.", None),
   ("The ease of administration and comfort level.", "Ease helps adherence, but correct, consistent use is the determinant.", None),
   ("The biological age and parity of the client.", "Age and parity are not the main effectiveness factor.", None)],
  "Consistent and correct use by the client is the single most significant factor in a contraceptive method's real-world effectiveness. That is why teaching covers how to use each method correctly and what the user needs to know for maximum effectiveness. (practice quiz)", kw="single most critical", lp=True)

Q("k1", "mc",
  "What is the primary physiological mechanism by which combination hormonal contraceptives prevent pregnancy?",
  ["*Suppressing ovulation through negative feedback on gonadotropin secretion.",
   ("Creating an acidic vaginal environment that destroys spermatozoa upon contact.", "That is not how hormonal methods work.", None),
   ("Thickening the endometrial lining to prevent blastocyst attachment.", "Combined methods THIN the uterine lining, not thicken it.", "reverses the effect on the lining"),
   ("Altering tubal motility to speed up oocyte transport.", "This is not the mechanism.", None)],
  "Combination hormonal contraceptives act on the hypothalamus and anterior pituitary, inhibiting LH and FSH release, which suppresses ovulation. The slides add that the combined pill also thickens cervical mucus and thins the uterine lining, taken once daily at the same time. (practice quiz)", kw="primary", lp=True)

Q("k1", "sata",
  "A client starting a combination oral contraceptive asks how it prevents pregnancy. Which mechanisms should the nurse include? Select all that apply.",
  ["*Preventing ovulation", "*Thickening the cervical mucus", "*Thinning the uterine lining",
   ("Killing sperm on contact", "That describes spermicides, a barrier method.", None),
   ("Protecting against sexually transmitted infections", "Only condoms protect against STIs.", "thinks hormonal methods prevent STIs")],
  "Combination oral contraceptives prevent pregnancy by preventing ovulation, thickening cervical mucus and thinning the uterine lining, with one pill taken at the same time daily. They do not protect against STIs; male and female condoms are the only methods that do. (Family Planning slides)")

Q("k1", "tf",
  "A client asks which birth control also protects against STIs. Male and female condoms are the only methods that protect against both STIs and pregnancy.",
  (True, "Condoms are the only form of birth control that protects against STIs and pregnancy.", None),
  "Female and male condoms are the only form of birth control that protects against STIs as well as pregnancy, so clients using hormonal methods still need condoms for STI protection. (Family Planning slides)")

Q("k1", "tf",
  "A client using the birth control pill asks about STIs. Combination oral contraceptives also protect against sexually transmitted infections.",
  (False, "Only condoms protect against STIs.", "thinks hormonal methods prevent STIs"),
  "Combination pills prevent pregnancy (no ovulation, thick cervical mucus, thin lining) but give no STI protection; condoms are the only method that protects against both. True version: the pill does not protect against STIs. (Family Planning slides)", kw="also protect")

# ---- k2 Hormonal methods: choosing and contraindications ----
Q("k2", "mc",
  "A 38-year-old female client who smokes one pack of cigarettes daily requests a prescription for birth control pills. Which explanation should the nurse provide regarding why combined oral contraceptives (COCs) are contraindicated for her?",
  ["*Synthetic estrogen significantly increases the risk of severe thromboembolic and cardiovascular complications in smokers over 35.",
   ("COCs accelerate the onset of early menopause in women over 35.", "COCs do not cause early menopause.", None),
   ("Nicotine neutralizes the hormonal efficacy of oral progestins.", "The concern is clotting and cardiovascular risk, not efficacy.", None),
   ("Oral contraceptives increase the frequency of benign ovarian cyst formation.", "COCs actually PREVENT functional ovarian cysts.", None)],
  "Combination pills contain estrogen, which in women over 35 who smoke dramatically raises the risk of myocardial infarction, stroke and thromboembolism. That is why COCs are contraindicated for her, and a non-estrogen method is considered. (practice quiz)", kw="smokes", lp=True)

Q("k2", "mc",
  "A breastfeeding client 6 weeks postpartum wants a birth control pill. Which pill is preferred?",
  ["*The progestin-only pill",
   ("A combination estrogen-progestin pill", "The progestin-only pill is preferred for lactating mothers.", None),
   ("Emergency contraception taken daily", "Emergency contraception is not a daily method.", None),
   ("No method is needed while breastfeeding", "Contraception is still needed while breastfeeding.", "thinks breastfeeding is reliable contraception")],
  "The progestin-only pill works like the combination pill and is preferred for lactating mothers. Contraception is still discussed postpartum even while breastfeeding. (Family Planning slides)", kw="breastfeeding")

Q("k2", "cloze",
  "A nurse is reviewing hormonal and long-acting methods. Match each method to its description.",
  [("Depo-Provera", "Progestin-only injection every 3 months"), ("Nexplanon", "Progestin implant lasting up to 5 years"),
   ("Contraceptive patch", "Placed on an outer extremity"), ("NuvaRing", "Small flexible ring placed in the vagina")],
  "Depo-Provera is medroxyprogesterone acetate, a progestin-only injection every 3 months. Nexplanon is an implant that continuously releases low-dose progestin for up to 5 years. The patch (Twirla, Xulane) is placed on an outer extremity, and the NuvaRing is a small flexible ring placed in the vagina. (Family Planning slides)",
  extras=[("Taken once daily at the same time", "That describes the birth control pill.", None)],
  rows={"Depo-Provera": "A client chooses Depo-Provera. How often will she receive it?"})

Q("k2", "mc",
  "A 26-year-old female with a history of recurrent functional ovarian cysts asks the nurse which contraceptive method would help prevent cyst recurrence. Which recommendation is most appropriate?",
  ["*Combination oral contraceptives",
   ("Barrier methods such as male condoms", "Barrier methods do not affect ovulation or cyst formation.", None),
   ("Copper intrauterine device (IUD)", "A copper IUD does not suppress the follicles that form cysts.", None),
   ("Vaginal spermicidal jelly", "Spermicides do not affect the ovaries.", None)],
  "Combination oral contraceptives suppress the pituitary gonadotropins, halting follicular development and ovulation, which prevents functional ovarian cysts from recurring. Follicular and corpus luteum cysts usually disappear on their own; rupture may need surgery. (practice quiz)", kw="prevent cyst recurrence", lp=True)

Q("k2", "tf",
  "A client using the contraceptive patch asks where to apply it. The patch is placed on an outer extremity.",
  (True, "The patch is placed on an outer extremity.", None),
  "The contraceptive patch (Twirla, ethinyl estradiol-levonorgestrel; Xulane, ethinyl estradiol-norelgestromin) is placed on an outer extremity. (Family Planning slides)")

Q("k2", "tf",
  "A client asks about Nexplanon. The implant must be replaced every 3 months.",
  (False, "Nexplanon lasts up to 5 years; the every-3-months method is Depo-Provera.", None),
  "Nexplanon is a long-acting reversible implant that releases low-dose progestin continuously for up to 5 years. Depo-Provera is the injection given every 3 months. True version: Nexplanon lasts up to 5 years. (Family Planning slides)", kw="every 3 months")

# ---- k3 Emergency contraception, barrier and natural methods ----
Q("k3", "sata",
  "A patient contacts the clinic stating she had unprotected sexual intercourse 4 days (96 hours) ago and strongly desires to prevent an unintended pregnancy. Which emergency postcoital contraceptive methods should the nurse discuss as effective options at this timeframe? Select all that apply.",
  ["*Copper intrauterine device (IUD) insertion",
   "*Ulipristal acetate (Ella) emergency contraceptive pill",
   ("Over-the-counter levonorgestrel (Plan B One-Step)", "Plan B loses efficacy significantly after 72 hours.", "uses Plan B past 72 hours"),
   ("Transdermal contraceptive patch application", "The patch is not emergency contraception.", None),
   ("Vaginal contraceptive sponge with spermicide", "A sponge only works when in place during intercourse.", None)],
  "At 4 days after unprotected sex, the copper IUD (effective up to 5 days) and ulipristal acetate (Ella, effective up to 5 days, 120 hours) remain highly effective. Plan B (levonorgestrel) loses efficacy significantly after 72 hours. (practice quiz)", kw="4 days (96 hours)", lp=True)

Q("k3", "mc",
  "The nurse is instructing a client on the proper use of a contraceptive diaphragm. Which instruction is vital to ensure maximum contraceptive efficacy?",
  ["*Leave the diaphragm in place for at least 6 hours after sexual intercourse.",
   ("Remove the diaphragm immediately following ejaculation to prevent toxic shock syndrome.", "Early removal lets sperm survive; it must stay in 6 hours.", "removes the diaphragm too soon"),
   ("Douching immediately after removing the diaphragm enhances spermicidal activity.", "Douching right away severely compromises effectiveness.", None),
   ("The diaphragm can be safely reused for up to 5 years without refitting.", "This is not the vital efficacy instruction.", None)],
  "A diaphragm must stay in place for at least 6 hours after intercourse so the spermicide can immobilize all remaining sperm. Early removal or immediate douching severely compromises its effectiveness. (practice quiz)", kw="maximum contraceptive efficacy", lp=True)

Q("k3", "order",
  "A client is learning the symptothermal method. Place the daily steps in order.",
  ["Take the basal body temperature every morning", "Record the temperature", "Check the cervical mucus", "Identify the fertile window"],
  "The symptothermal method combines basal body temperature taken every morning and recorded, with daily cervical mucus checks (and optional cervical position), to identify the fertile window. Fertility awareness methods rely on consistent, accurate tracking. (Family Planning slides)")

Q("k3", "mc",
  "A client asks about the calendar (rhythm) method. Which statement by the nurse is accurate?",
  ["*“It tracks your menstrual cycle to estimate ovulation, so it works best with regular cycles and careful tracking.”",
   ("“It protects you from STIs.”", "Only condoms protect against STIs.", "thinks hormonal methods prevent STIs"),
   ("“It can only be used to prevent pregnancy, not achieve it.”", "The calendar method can be used to prevent OR achieve pregnancy.", None),
   ("“It works the same no matter how irregular your cycles are.”", "It relies on cycle regularity.", None)],
  "The calendar (rhythm, standard days) method is one of the earliest fertility awareness-based methods. It uses menstrual cycle tracking to estimate ovulation and fertile days, can be used to prevent or help achieve pregnancy, and relies on consistency, cycle regularity and accurate tracking. (Family Planning slides)")

Q("k3", "tf",
  "A client had unprotected intercourse 96 hours ago. Levonorgestrel (Plan B) is as effective now as it would have been in the first 24 hours.",
  (False, "Plan B loses efficacy significantly after 72 hours; the copper IUD and Ella stay effective up to 5 days.", "uses Plan B past 72 hours"),
  "Plan B (levonorgestrel) loses efficacy significantly after 72 hours. At 96 hours the copper IUD and ulipristal (Ella), both effective up to 5 days, are the better options. True version: Plan B is much less effective after 72 hours. (practice quiz)", kw="as effective", lp=True)

Q("k3", "tf",
  "A client is taught the withdrawal method. Coitus interruptus means ejaculating outside the vagina to keep sperm from reaching the ovum.",
  (True, "Withdrawal is pulling the penis out and ejaculating outside the vagina.", None),
  "Coitus interruptus, the withdrawal method, involves pulling the penis out of the vagina and ejaculating outside it, to keep sperm from reaching the ovum. It is listed with the natural family planning methods. (Family Planning slides)")

# ---- k4 Abortion care ----
Q("k4", "mc",
  "A nurse is providing education on medical abortion protocols using mifepristone and misoprostol. Which clinical finding represents an absolute contraindication to medical abortion?",
  ["*Confirmed or suspected ectopic pregnancy",
   ("First trimester gestational age under 9 weeks", "Early gestation is when medical abortion is used.", None),
   ("Maternal history of one prior spontaneous abortion", "A prior SAB is not a contraindication.", None),
   ("Patient age greater than 35 years", "Age is not a contraindication.", None)],
  "Confirmed or suspected ectopic pregnancy is an absolute contraindication to medical abortion with mifepristone and misoprostol, because the regimen does not work for an extrauterine pregnancy and risks tubal rupture. Other contraindications on the slides are an IUD in place, long-term systemic corticosteroids, chronic adrenal failure, coagulopathy, anticoagulant therapy, inherited porphyria and drug allergy. (practice quiz)", kw="absolute contraindication", lp=True)

Q("k4", "mc",
  "A pregnant client expresses uncertainty regarding continuing her pregnancy and asks the nurse about abortion care options. Which response by the nurse demonstrates therapeutic communication?",
  ["*“There are comprehensive resources and unbiased counseling available, and I can assist you in connecting with them.”",
   ("“You should consider the moral reasons not to terminate a pregnancy before deciding.”", "This imposes the nurse's values.", "imposes the nurse's values"),
   ("“Adoption is always a better option than pregnancy termination.”", "This is judgmental advice, not unbiased information.", "imposes the nurse's values"),
   ("“I recommend waiting until the second trimester when testing is more definitive.”", "Delaying increases risk and is not the nurse's recommendation to make.", None)],
  "Nurses give nonjudgmental, unbiased information and connect clients considering termination with accredited counseling and healthcare resources. The best choice is personal and depends on the client's own circumstances; the nurse addresses their own beliefs so they do not impose them. (practice quiz)", kw="therapeutic communication", lp=True)

Q("k4", "sata",
  "A client asks about medical abortion with mifepristone and misoprostol. Which conditions are contraindications? Select all that apply.",
  ["*An IUD in place", "*Anticoagulant therapy", "*A known coagulopathy", "*Long-term systemic corticosteroid therapy",
   ("A first pregnancy", "A first pregnancy is not a contraindication.", None),
   ("Age 25", "Age is not a contraindication.", None)],
  "Contraindications to medical abortion: ectopic pregnancy, IUDs, long-term systemic corticosteroid therapy, chronic adrenal failure, known coagulopathy, anticoagulant therapy, inherited porphyria, and intolerance or allergy to mifepristone or misoprostol. Medical abortion has about a 92% success rate and may take days to work. (Family Planning slides)")

Q("k4", "cloze",
  "A nurse is comparing abortion approaches. Match each statement to the approach.",
  [("Oral medication; less likely to affect future fertility", "Medical abortion"), ("More effective, but with increased risks such as infection and cervical damage", "Surgical abortion"),
   ("Terminating a pregnancy for a medical reason that threatens the mother or for serious fetal anomalies", "Therapeutic abortion"), ("Terminating a pregnancy for a reason other than medical", "Elective abortion")],
  "Medical abortion (mifepristone, misoprostol) is non-surgical and oral, less likely to affect future fertility, with an 8% failure rate and possibly days to work. Surgical abortion (D&C or vacuum in the first trimester, D&E in the second) is more effective but carries infection, incomplete abortion, hemorrhage and cervical or uterine damage. Therapeutic abortion is for medical reasons; elective is for anything else. (Family Planning slides)",
  extras=[("Spontaneous abortion", "A spontaneous abortion is a miscarriage, not an induced abortion.", None)],
  rows={"More effective, but with increased risks such as infection and cervical damage": "Compared with medical abortion, which approach is more effective but carries increased risks such as infection and cervical damage?"})

Q("k4", "tf",
  "A client is considering medical abortion. Medical abortion has about a 92% success rate and may take days to work.",
  (True, "Medical abortion has a 92% success rate (8% failure) and may take days.", None),
  "Medical abortion with misoprostol and mifepristone carries minimal risk, induces contractions to expel the products of conception, has a 92% success rate (8% failure), and may take days to work. The psychological impact is considered short and long term. (Family Planning slides)")

Q("k4", "tf",
  "A nurse is reviewing abortion types. Ending a pregnancy because of a serious fetal anomaly is classified as elective abortion.",
  (False, "Terminating for serious fetal anomalies or a medical threat to the mother is therapeutic.", None),
  "Therapeutic abortion terminates a pregnancy for a medical reason or condition that would harm or threaten the mother's life, or for serious fetal anomalies; elective abortion is for anything other than a medical reason. True version: termination for serious fetal anomalies is therapeutic. (Family Planning slides)", kw="elective")

# ---- f1 Infertility definition, determinants and assessment ----
Q("f1", "mc",
  "A couple in their mid-20s visits the clinic seeking a referral for an infertility evaluation. Which initial question should the nurse ask to assess whether a clinical evaluation is indicated?",
  ["*“How long have you been actively trying to conceive without using contraception?”",
   ("“How frequently do you engage in sexual intercourse each week?”", "Frequency matters, but the first question is how long they have been trying.", None),
   ("“Do both of you maintain a monogamous relationship?”", "This does not determine whether an evaluation is indicated.", None),
   ("“Have you considered adoption before pursuing medical treatments?”", "Adoption is discussed later as an alternative, not as the first question.", None)],
  "Infertility is the inability to conceive after adequate exposure without contraception for 12 months (or 3 consecutive unsuccessful pregnancies). The quiz rationale adds 6 months for women over 35. Asking how long the couple has been trying is the essential first step. (practice quiz)", kw="initial", lp=True)

Q("f1", "mc",
  "A couple is seeking infertility counseling. The practitioner has identified the factors listed below in the woman's health history. Which of these findings may contribute to the couple's infertility?",
  ["*The patient is 36 years old.",
   ("The patient was 13 years old when she started to menstruate.", "Menarche at 13 is not a listed infertility factor.", None),
   ("The patient works as a dental hygienist three days a week.", "This occupation is not a listed factor.", None),
   ("The patient jogs two miles every day.", "STRENUOUS exercise can cause amenorrhea; moderate daily jogging is not listed as a factor.", None)],
  "Determinants of infertility include the age of the man and woman, frequency of coitus, contraceptive history and length of exposure. Fertility peaks at 24-25 years, and the trend toward later childbearing raises infertility, so age 36 may contribute. (slide practice question)", kw="may contribute", lp=True)

Q("f1", "sata",
  "A nurse is taking an infertility history. Which factors are determinants of infertility? Select all that apply.",
  ["*Age of the man and woman", "*Frequency of coitus", "*Contraceptive history", "*Length of time trying to conceive",
   ("Blood type", "Blood type is not a listed determinant.", None)],
  "Determinants of infertility are the age of the man and woman, frequency of coitus, contraceptive history (it can take 2-7 months to ovulate after hormonal contraceptives), and length of exposure. Fertility peaks at 24-25. (Special Needs slides)")

Q("f1", "cloze",
  "A nurse is reviewing infertility definitions. Match each term to its definition.",
  [("Infertility", "Unable to conceive after 12 months without contraception, or 3 consecutive unsuccessful pregnancies"),
   ("Primary infertility", "Has never achieved a pregnancy"), ("Secondary infertility", "History of 1 or more pregnancies but now unable to conceive")],
  "Infertility is the inability to conceive or carry a pregnancy to term after adequate exposure without contraception (12 months), or 3 consecutive unsuccessful pregnancies. Primary infertility means never having achieved a pregnancy; secondary means one or more prior pregnancies but now unable to conceive. (Special Needs slides)",
  extras=[("Subfertile sperm count", "A count under 10 million is subfertile; that is a semen result, not a definition of infertility.", None)],
  rows={"Secondary infertility": "A client has a 4-year-old child but has not conceived after 14 months of trying. Which term fits?"})

Q("f1", "mc",
  "A couple is seeking advice regarding actions that they can take to increase their potential success in getting pregnant. Which of the following recommendations should the nurse give the couple?",
  ["*The woman should refrain from douching.",
   ("The couple should use vaginal lubricants during intercourse.", "Lubricants are not recommended to improve fertility.", None),
   ("The couple should delay having intercourse until the day of ovulation.", "Delaying intercourse to one day narrows the chance; this is not the recommendation.", None),
   ("The man should be on top during intercourse.", "Position is not the recommendation.", None)],
  "Infections affect vaginal pH and kill sperm, and douching changes the vaginal environment, so the woman should refrain from douching. Other management includes treating concurrent medical problems, nutrition, stopping smoking and mental health support. (slide practice question)", kw="increase", lp=True)

Q("f1", "tf",
  "A couple asks when fertility is highest. Fertility peaks at 24-25 years of age.",
  (True, "Fertility peaks at 24-25 years.", None),
  "Fertility peaks at 24-25 years, and the trend toward later childbearing is one reason infertility is rising. Age of both partners is a determinant of infertility. (Special Needs slides)")

Q("f1", "tf",
  "A client stopped her birth control pills last month. She should expect to ovulate within a few days.",
  (False, "After hormonal contraceptives it may take 2-7 months to ovulate.", None),
  "A history of hormonal contraceptives is a female infertility factor because it may take 2-7 months to ovulate after stopping. True version: ovulation may take 2-7 months to return. (Special Needs slides)", kw="within a few days")
