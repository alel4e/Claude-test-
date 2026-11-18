# INFERTILITY (cont.), GENETICS, SEXUALITY, INCLUSIVE & SPECIAL POPULATIONS, ADOLESCENT PREGNANCY

# ---- f2 Infertility evaluation: male vs female, sequence, tests ----
Q("f2", "mc",
  "Place the diagnostic and therapeutic steps of an infertility evaluation in the correct chronological order as recommended by clinical guidelines: 1. Non-invasive male semen analysis; 2. Advanced assisted reproductive technology (e.g., IVF); 3. Comprehensive health and sexual history of both partners; 4. Evaluation of ovulation and tubal patency (e.g., HSG).",
  ["*3 → 1 → 4 → 2",
   ("1 → 3 → 2 → 4", "The history of both partners comes first, and ART comes last.", "skips the history first"),
   ("4 → 3 → 1 → 2", "Invasive female testing is not first; history, then the non-invasive semen analysis.", "tests the woman before the man"),
   ("3 → 4 → 1 → 2", "The male semen analysis comes before invasive female testing.", "tests the woman before the man")],
  "Infertility testing follows a logical sequence: a complete health and sexual history of both partners, then the non-invasive male semen analysis, then evaluation of ovulation and tubal patency (HSG), and finally advanced ART such as IVF. The male is tested first because his testing is simpler and non-invasive. (practice quiz)", lp=True)

Q("f2", "order",
  "A couple begins an infertility workup. Place the steps in the order they are usually done.",
  ["Complete health and sexual history of both partners", "Semen analysis", "Ovulation evaluation and HSG for tubal patency", "Assisted reproductive technology such as IVF"],
  "The evaluation starts with a complete history of both partners, then the male semen analysis (non-invasive, so the male is tested first), then female testing of ovulation and tubal patency, and only then advanced treatment such as IVF. The process is time consuming, stressful, embarrassing, painful and expensive, so the nurse supports, counsels and educates. (practice quiz)")

Q("f2", "mc",
  "A female patient is scheduled for a hysterosalpingogram (HSG) as part of an infertility workup. The nurse explains that this diagnostic procedure primarily evaluates which anatomical structure?",
  ["*The patency or presence of obstruction in the fallopian tubes.",
   ("The vascular density of the uterine endometrium.", "Endometrial biopsy evaluates the endometrium.", "confuses HSG with endometrial biopsy"),
   ("Ovarian follicular maturation and egg quality.", "Transvaginal ultrasound assesses follicles.", None),
   ("The cervical incompetence level during early gestation.", "HSG does not evaluate cervical incompetence.", None)],
  "A hysterosalpingogram injects radiopaque contrast through the cervix under fluoroscopy to show the uterine cavity and whether the fallopian tubes are open or obstructed. Endometrial biopsy shows inflammation and evidence of ovulation, and ultrasound assesses follicles and the endometrium. (practice quiz)", kw="primarily", lp=True)

Q("f2", "mc",
  "A patient is to have a hysterosalpingogram. In this procedure, the physician will be able to determine which of the following:",
  ["*Whether or not the fallopian tubes are obstructed.",
   ("Whether or not the ovaries are maturing properly.", "Ovulation is evaluated with BBT, hormone levels and ultrasound.", None),
   ("If the endometrium is fully vascularized.", "Endometrial biopsy and ultrasound assess the endometrium.", "confuses HSG with endometrial biopsy"),
   ("If the cervix is incompetent.", "HSG does not test cervical competence.", None)],
  "The HSG answers the question “can sperm and egg unite?” by showing whether the fallopian tubes are open. Tubal damage from PID or endometriosis is a leading female factor. (slide practice question)", lp=True)

Q("f2", "mc",
  "During an assessment interview for infertility, a male client provides the following health history details. Which finding should alert the nurse as a potential contributing factor to male factor subfertility?",
  ["*He reports a history of a growing palpable mass/lump in his groin area.",
   ("He walks 2 miles daily as part of regular cardiovascular exercise.", "Moderate exercise is not a male factor.", None),
   ("He consumes one glass of wine during social occasions once a month.", "Occasional light drinking is not the concern here.", None),
   ("His extended family has a history of chromosomal trisomy.", "This is a genetic counseling point, not a male subfertility factor.", None)],
  "A groin mass may be a varicocele, hernia or testicular lesion that raises scrotal temperature or blocks sperm transport. Male factors make up about 20% of infertility: testicular defects, sperm abnormalities, ejaculatory or erectile problems, endocrine disorders, childhood infections such as mumps, deformities such as hypospadias or cryptorchidism, teratogens and lifestyle. (practice quiz)", kw="male factor", lp=True)

Q("f2", "mc",
  "A 28-year-old female marathon runner undergoing infertility evaluation reports irregular menses. Which physiological factor should the nurse identify as a likely contributor to her menstrual dysfunction?",
  ["*Strenuous physical training leading to hypothalamic amenorrhea and anovulation.",
   ("High dietary fiber intake suppressing estrogen synthesis.", "This is not the mechanism.", None),
   ("Increased pelvic circulation disrupting endometrial shedding.", "This is not the mechanism.", None),
   ("Premature luteal phase elevation of progesterone.", "This is not the explanation for an athlete's amenorrhea.", None)],
  "Strenuous exercise causes amenorrhea: intense training and low body fat suppress the hypothalamus, leading to anovulation and subfertility. Female factors make up about 40% of infertility, including endocrine problems, chronic disease, strenuous exercise, sperm antibodies and recent hormonal contraceptives. (practice quiz)", kw="marathon runner", lp=True)

Q("f2", "cloze",
  "A nurse is explaining infertility tests to a couple. Match each test to what it evaluates.",
  [("Semen analysis", "Sperm count, motility and morphology"), ("Basal body temperature chart", "Whether ovulation is occurring"),
   ("Hysterosalpingogram", "Whether the fallopian tubes are open"), ("Endometrial biopsy", "Chronic inflammation and evidence of ovulation")],
  "Male testing asks “is there a sperm problem?”: semen analysis of volume, count, motility and morphology (normal 40-300 million; subfertile under 10 million). Female testing asks whether ovulation occurs (BBT, cervical mucus, hormone levels), whether sperm and egg can unite (HSG, laparoscopy), and whether implantation can occur (endometrial biopsy, transvaginal ultrasound). (Special Needs slides)",
  extras=[("Sickle cell status", "No infertility test on this list checks sickle cell.", None)],
  rows={"Semen analysis": "A man is having a semen analysis. What does the test evaluate?"})

Q("f2", "tf",
  "A man's semen analysis shows a sperm count of 8 million. This count is considered subfertile.",
  (True, "Normal is 40-300 million; under 10 million is subfertile.", None),
  "Semen analysis measures volume, count, motility and morphology. The normal range is 40-300 million, and under 10 million is subfertile. (Special Needs slides)")

# ---- f3 Fertility drugs and assisted reproductive technology ----
Q("f3", "mc",
  "A client asks the nurse to explain how Gamete Intrafallopian Transfer (GIFT) differs from standard In Vitro Fertilization (IVF). Which explanation by the nurse is accurate?",
  ["*In GIFT, fertilization occurs inside the female patient's body within the fallopian tube.",
   ("In GIFT, fertilized zygotes are cultured for 5 days before uterine transfer.", "That is closer to IVF with embryo transfer; GIFT places unfertilized gametes.", "confuses GIFT with ZIFT"),
   ("GIFT relies entirely on donor embryos carrying surrogate genetic material.", "GIFT places the couple's eggs and sperm in the tube.", None),
   ("GIFT does not require ovarian stimulation medications.", "Egg retrieval needs ovarian stimulation.", None)],
  "In gamete intrafallopian transfer, unfertilized eggs and washed sperm are placed directly into the fallopian tube by laparoscopy, so fertilization happens inside the woman's body. In ZIFT a zygote is placed in the tube, and in TET an embryo is transferred. In IVF, fertilization happens in a lab dish and embryos are transferred to the uterus. (practice quiz)", lp=True)

Q("f3", "mc",
  "A patient asks the nurse about the gamete intrafallopian transfer (GIFT) procedure. Which of the following responses would be appropriate for the nurse to make?",
  ["*Fertilization takes place in the woman's body.",
   ("Zygotes are placed in the fallopian tube.", "Placing zygotes in the tube is ZIFT.", "confuses GIFT with ZIFT"),
   ("Donor sperm are placed in a medium with donor eggs.", "Combining egg and sperm in a lab medium is IVF.", None),
   ("A surrogate carries the fetus.", "That is surrogacy.", None)],
  "GIFT (gamete intrafallopian transfer) places gametes, eggs and sperm, in the fallopian tube, so fertilization takes place in the woman's body. ZIFT places a zygote, and TET transfers at the embryo stage. (slide practice question)", lp=True)

Q("f3", "cloze",
  "A nurse is explaining assisted reproductive options. Match each option to its description.",
  [("IVF", "Egg and sperm fertilized in a lab dish; embryos transferred to the uterus"), ("GIFT", "Eggs and sperm placed in the fallopian tube"),
   ("ZIFT", "Zygote placed in the fallopian tube"), ("Therapeutic insemination (IUI)", "Sperm from a donor or husband placed in the uterus")],
  "IVF fertilizes harvested eggs and sperm in a lab dish, then transfers several embryos to the uterus; it needs fertility drugs and progesterone (about 3 cycles is a good success rate). GIFT places gametes and ZIFT a zygote in the tube; TET transfers at the embryo stage. Therapeutic insemination (TDI by donor, THI by husband) treats spermal inadequacy and some female factors. (Special Needs slides)",
  extras=[("Cryopreservation", "Cryopreservation is freezing embryos for later implantation.", None)],
  rows={"ZIFT": "A client's fertilized egg will be placed in the fallopian tube. Which procedure is this?"})

Q("f3", "mc",
  "A client starting clomiphene citrate (Clomid) asks about side effects. Which adverse effect should the nurse emphasize?",
  ["*An increased chance of multiple births",
   ("Permanent menopause", "Clomid stimulates ovulation; it does not cause menopause.", None),
   ("Protection against ovarian cysts", "Ovarian cysts are a contraindication; hyperstimulation can enlarge the ovaries.", None),
   ("Lower risk of birth defects", "Fertility drugs carry an INCREASED risk of birth defects.", None)],
  "Clomid raises FSH to stimulate ovulation and spermatogenesis, with an increased rate of multiple births. Fertility drug adverse effects include multiple births and birth defects, ovarian hyperstimulation, headache, fluid retention, nausea, bloating, uterine bleeding, ovarian enlargement and gynecomastia. (Special Needs slides)")

Q("f3", "mc",
  "A client asks whether she can take a fertility drug. Which condition in her history is a contraindication?",
  ["*Ovarian cysts",
   ("Age 29", "Age is not a contraindication.", None),
   ("A history of seasonal allergies", "Allergy to the DRUG is a contraindication; seasonal allergies are not.", None),
   ("Regular exercise", "Exercise is not a contraindication.", None)],
  "Contraindications to fertility drugs are primary ovarian failure, thyroid or adrenal dysfunction, ovarian cysts, pregnancy, idiopathic uterine bleeding and known allergy; use caution with breastfeeding, thromboembolic disease and respiratory disease. (Special Needs slides)", kw="contraindication")

Q("f3", "mc",
  "A nurse working at an infertility clinic should include which of the following in her discussions with the couple?",
  ["*Adoption as an alternative to infertility treatments.",
   ("The legal controversy surrounding intrauterine insemination.", "This is not part of the nurse's discussion.", None),
   ("The need to seek marriage counseling before undergoing infertility treatments.", "Counseling is offered as needed; it is not a requirement.", None),
   ("Statistics regarding the number of couples who never learn why they are infertile.", "This is not the nurse's key teaching point.", None)],
  "The nurse's role in infertility is to support, counsel and educate, including other options: cryopreservation, surrogacy (with its ethical issues), adoption (now more difficult, with long waits and expense) and the choice to remain childless. Support groups such as RESOLVE help couples through treatment that may take years. (slide practice question)", lp=True)

Q("f3", "tf",
  "A client is starting Clomid. Fertility drugs increase the risk of multiple births and birth defects.",
  (True, "Adverse effects include increased risk of multiple births and birth defects.", None),
  "Fertility drug adverse effects include an increased risk of multiple births and birth defects, ovarian hyperstimulation, headache, fluid retention, nausea, bloating, uterine bleeding, ovarian enlargement and gynecomastia. (Special Needs slides)")

Q("f3", "tf",
  "A nurse is reviewing assisted reproductive technology. In IVF, fertilization takes place inside the fallopian tube.",
  (False, "In IVF, fertilization happens in a lab dish; fertilization in the tube is GIFT.", "confuses GIFT with ZIFT"),
  "IVF means fertilization in the lab: harvested eggs and sperm incubate in a dish and several embryos are transferred to the uterus. In GIFT, gametes are placed in the tube so fertilization happens in the body. True version: in IVF, fertilization happens in a lab dish. (Special Needs slides)", kw="inside the fallopian tube")

# ---- f4 Genetics, genetic counseling and confidentiality ----
Q("f4", "mc",
  "A newly married couple requests genetic counseling prior to starting a family because both partners were adopted as infants and have unknown family medical histories. Which initial assessment procedure should the nurse explain will be conducted first?",
  ["*Complete physical examination and comprehensive health history of both partners.",
   ("Immediate amniocentesis for baseline fetal karyotyping.", "There is no pregnancy, and invasive tests are not first.", None),
   ("Endometrial tissue biopsy to evaluate hormone receptors.", "This is an infertility test, not the first genetic step.", None),
   ("Direct chromosomal microarray analysis of buccal cells.", "Lab testing comes after the history and exam.", None)],
  "Genetic counseling and fertility evaluation always begin with a thorough health history and physical assessment of both partners before any invasive or laboratory testing; a karyotype may follow. An unknown family history (adoption) is itself a reason for genetic counseling. (practice quiz)", kw="first", lp=True)

Q("f4", "mc",
  "A woman seeking infertility treatment confides in the nurse that she had a prior pregnancy terminated years ago, which her spouse does not know about. She expresses intense worry that this past event caused her infertility. How should the nurse counsel the client?",
  ["*Inform her that her medical history is strictly confidential and reassure her that both partners will begin routine diagnostic screening.",
   ("Require her to inform her husband immediately before any fertility testing can begin.", "Her history is confidential; disclosure is her choice.", "breaks confidentiality"),
   ("State that prior pregnancy termination is the definitive cause of her current infertility.", "The cause is unknown until testing; this is not true or supportive.", None),
   ("Refuse to provide further nursing counseling without a signed legal release.", "This abandons the client.", None)],
  "A client's health history is strictly confidential. The nurse reassures her about privacy and explains that routine diagnostic screening evaluates both partners without disclosing her private records. (practice quiz)", lp=True)

Q("f4", "mc",
  "A nurse is reviewing risk factors for genetic disorders with a student. Which statement about genetic risk is INCORRECT?",
  ["*Maternal age over 30 is a high risk for genetic disorders",
   ("A family history of genetic disease is a risk factor", "This is correct.", None),
   ("A previous newborn with a genetic abnormality is a risk factor", "This is correct.", None),
   ("Unknown family history (adoption) can be a reason for genetic counseling", "This is correct per the Unit 3 genetic risk list.", None)],
  "The worksheet key marks “maternal age over 30” as the item that does not belong: family history and a previous newborn with a genetic abnormality are high-risk factors. The Unit 3 notes give the genetic risk age as 35 and older. (4.14 worksheet)", kw="INCORRECT", lp=False)

Q("f4", "mc",
  "A student is reviewing teratogens. Which statement about teratogens is INCORRECT?",
  ["*They are most damaging during the fetal stage",
   ("They can include drugs, diseases, viral and bacterial infections, or environmental exposures", "This is correct.", None),
   ("They can cause organ defects, cognitive impairment and fetal demise", "This is correct.", None),
   ("They are a concern for both partners when trying to conceive", "Teratogens such as drugs, alcohol and radiation are listed male infertility factors too.", None)],
  "The worksheet key marks “most damaging during the fetal stage” as the item that does not belong. Teratogens include drugs, diseases, infections and environmental exposures and can cause organ defects, cognitive impairment and fetal demise; the Unit 3 notes say the fetus is in greatest danger at the BEGINNING of pregnancy. (4.14 worksheet)", kw="INCORRECT")

Q("f4", "mc",
  "A nurse is teaching about assisted reproductive technology (ART). Which statement does NOT belong with ART?",
  ["*It is always a laparoscopic procedure",
   ("It raises many ethical concerns", "This is correct: religious, cultural and legal issues.", None),
   ("Counseling should be recommended", "This is correct.", None),
   ("Cost is a major consideration", "This is correct.", None)],
  "The worksheet key marks “laparoscopic procedure” as not belonging with ART: ART carries many ethical concerns and counseling is recommended. The slides add cost considerations and that about 3 cycles is a good success rate. (4.14 worksheet)", kw="NOT belong")

Q("f4", "tf",
  "A couple asks when genetic testing should start. The first step in genetic counseling is a complete history and physical of both partners.",
  (True, "Counseling begins with a thorough history and physical of both partners.", None),
  "Genetic counseling and infertility evaluation begin with a complete health history and physical of both partners; invasive or lab testing such as a karyotype comes later. (practice quiz)")

Q("f4", "tf",
  "A client tells the nurse about a past pregnancy her husband doesn't know about. The nurse must tell the husband before infertility testing.",
  (False, "Her history is confidential; the nurse reassures her and does not disclose it.", "breaks confidentiality"),
  "Patient health history is strictly confidential. The nurse reassures the client and explains that routine screening evaluates both partners without disclosing private records. True version: the nurse keeps her history confidential. (practice quiz)", kw="must tell", lp=True)

# ---- s1 Sexuality, anatomy and therapeutic communication ----
Q("s1", "mc",
  "During a routine pediatric checkup, a mother expresses concern that her 3-year-old son occasionally touches his genitalia in public. What is the nurse's most appropriate response?",
  ["*“Genital touching is a normal part of developmental exploration; gently explain that it is an activity for private spaces.”",
   ("“You should discipline him immediately whenever he touches himself to stop the habit.”", "Punishment is not appropriate for normal exploration.", None),
   ("“Inform your son that touching those areas causes severe infection.”", "This is false and frightening.", None),
   ("“This behavior indicates psychological trauma and requires immediate mental health evaluation.”", "Self-exploration at 3 is a normal milestone.", "pathologizes normal exploration")],
  "Genital self-exploration in toddlers and preschoolers is a normal developmental milestone. Parents are reassured and taught to calmly redirect the child to private spaces. Sexuality is considered across the lifespan, from toddler to older adult. (practice quiz)", kw="most appropriate", lp=True)

Q("s1", "mc",
  "The nurse uses proper anatomical terminology when educating clients about reproductive health. What is the primary benefit of using correct terminology?",
  ["*It establishes clinical professionalism, sets boundaries, and bridges cultural differences.",
   ("It prevents patients from asking personal or difficult clinical questions.", "Correct terms should invite questions, not prevent them.", None),
   ("It ensures that patients do not require written educational materials.", "Written materials are still useful.", None),
   ("It replaces the need for therapeutic communication strategies.", "Terminology supports, but never replaces, therapeutic communication.", None)],
  "Using correct anatomical terminology establishes professionalism, maintains boundaries, reduces embarrassment and bridges cultural or social communication gaps. Nurses also address their own beliefs, cultural influences and life stage, and keep professionalism with patients of the opposite gender. (practice quiz)", kw="primary benefit", lp=True)

Q("s1", "sata",
  "Which structures are components of the male reproductive system? Select all that apply.",
  ["*Vas deferens", "*Scrotum", "*Ejaculatory duct", "*Bulbourethral (Cowper's) glands",
   ("Bartholin's glands", "Bartholin's glands are female structures.", "mixes up male and female anatomy"),
   ("Lactiferous ducts", "Lactiferous ducts are in the female breast.", "mixes up male and female anatomy")],
  "The male reproductive system includes the vas deferens, scrotum, ejaculatory duct and bulbourethral (Cowper's) glands, as well as the penis and glans (circumcised or uncircumcised). Bartholin's glands and lactiferous ducts are female structures. (practice quiz)", lp=True)

Q("s1", "mc",
  "A nurse is teaching a well-woman wellness class on pelvic floor muscle preservation. What is the primary clinical rationale for performing regular pelvic floor (Kegel) exercises?",
  ["*Strengthening pelvic floor support to prevent or manage urinary incontinence and pelvic organ prolapse.",
   ("Preventing the formation of endometrial implants.", "Kegels do not affect endometriosis.", None),
   ("Eliminating the risk of contracting bacterial vaginitis.", "Kegels do not prevent infection.", None),
   ("Stimulating ovarian hormone production during postmenopause.", "Kegels do not change hormones.", None)],
  "Kegel exercises strengthen the pubococcygeus muscles, supporting the pelvic floor to prevent or treat stress urinary incontinence and pelvic organ prolapse (cystocele, rectocele). Kegels are part of sexuality and reproductive health teaching. (practice quiz)", kw="primary clinical rationale", lp=True)

Q("s1", "cloze",
  "A client asks how medications and substances affect sexual function. For each statement, indicate whether it is fact or fiction.",
  [("Alcohol in limited quantities enhances sexual desire and function", "Fact"), ("Chemotherapy causes fatigue and decreased libido", "Fact"),
   ("Long-term use of cocaine or methamphetamine enhances sexual function", "Fiction"), ("Antihistamines increase vaginal lubrication", "Fiction")],
  "Limited alcohol enhances desire and function, but heavy use decreases libido and causes orgasmic and erectile dysfunction. Chemotherapy causes fatigue and decreased libido. Stimulants initially intensify the encounter, but long-term use does NOT enhance function. Antihistamines do NOT increase lubrication. (4.15 worksheet)",
  rows={"Long-term use of cocaine or methamphetamine enhances sexual function": "A client asks whether long-term cocaine or methamphetamine use improves sexual function. Is that fact or fiction?"})

Q("s1", "cloze",
  "A nurse is reviewing medication effects on sexuality. For each statement, indicate whether it is fact or fiction.",
  [("Calcium channel blockers are less likely to cause sexual difficulties than other antihypertensives", "Fact"), ("Anti-anxiety agents are used to increase libido", "Fiction"),
   ("Anticonvulsants decrease libido and can cause prolonged painful erections and difficulty reaching orgasm", "Fact"), ("Opioids increase libido and create prolonged erections", "Fiction")],
  "Calcium channel blockers cause fewer sexual difficulties than other antihypertensives, and anticonvulsants decrease libido and can cause prolonged painful erections and anorgasmia. Anti-anxiety agents are NOT used to raise libido, and opioids do NOT increase libido. Medication is one of the listed factors affecting sexuality. (4.15 worksheet)",
  rows={"Calcium channel blockers are less likely to cause sexual difficulties than other antihypertensives": "A client worried about sexual side effects asks whether calcium channel blockers are less likely than other blood pressure drugs to cause problems. Fact or fiction?"})

Q("s1", "mc",
  "A 45-year-old client starting an antidepressant is worried about sexual side effects. Which response by the nurse is best?",
  ["*“Some antidepressants have fewer sexual side effects than others; let's talk with your provider about that.”",
   ("“Antidepressants never affect sexual function.”", "Antidepressants can decrease libido and make orgasm difficult.", None),
   ("“Stop the medication if you notice any change.”", "Stopping without the provider is unsafe.", None),
   ("“Take an opioid to counteract the effect.”", "Opioids do not increase libido.", None)],
  "Antidepressants can decrease libido and cause difficulty reaching orgasm, but some have fewer sexual side effects than others, so the nurse validates the concern and involves the provider. Medications are a listed factor affecting sexuality. (4.15 worksheet)", kw="best")

Q("s1", "tf",
  "A client asks about erectile dysfunction medication. Medications for impotence have no effect without sexual stimulation.",
  (True, "Impotence medications need sexual stimulation to work.", None),
  "Medications for impotence have no effect without sexual stimulation. (4.15 worksheet)", lp=True)

Q("s1", "tf",
  "A client drinks heavily every night. Heavy alcohol use leads to decreased libido and orgasmic and erectile dysfunction.",
  (True, "Heavy alcohol use decreases libido and causes orgasmic and erectile dysfunction.", None),
  "Limited alcohol may enhance desire, but heavy use leads to decreased libido and orgasmic and erectile dysfunction. (4.15 worksheet)", lp=True)

Q("s1", "tf",
  "A client taking an antidepressant reports a change in sexual function. Antidepressants can decrease libido and make orgasm difficult.",
  (True, "Antidepressants decrease libido and cause difficulty achieving orgasm.", None),
  "Antidepressants can decrease libido and cause difficulty achieving orgasm; some cause fewer sexual side effects than others. (4.15 worksheet)", lp=True)

Q("s1", "tf",
  "A client asks about stimulants. Initially, stimulants cause an increased intensity of the sexual encounter.",
  (True, "Initially stimulants intensify the encounter; long-term use does not enhance function.", None),
  "Stimulants such as cocaine and methamphetamine initially increase the intensity of the sexual encounter, but long-term use does not enhance sexual function. (4.15 worksheet)", lp=True)

Q("s1", "tf",
  "A parent says her 3-year-old touches his genitals. This behavior means the child has experienced trauma.",
  (False, "Genital touching at 3 is normal developmental exploration; redirect to private spaces.", "pathologizes normal exploration"),
  "Genital self-exploration in toddlers and preschoolers is a normal developmental milestone; the nurse reassures the parent and teaches calm redirection to private spaces. True version: it is normal exploration. (practice quiz)", kw="trauma")

Q("s1", "tf",
  "A nurse is teaching anatomy. Bartholin's glands are part of the male reproductive system.",
  (False, "Bartholin's glands are female structures; bulbourethral (Cowper's) glands are male.", "mixes up male and female anatomy"),
  "Male structures include the vas deferens, scrotum, ejaculatory duct and bulbourethral (Cowper's) glands. Bartholin's glands and lactiferous ducts are female. True version: Bartholin's glands are female. (practice quiz)", kw="male")

Q("s1", "tf",
  "A nurse is teaching about Kegel exercises. Kegels prevent the formation of endometrial implants.",
  (False, "Kegels strengthen the pelvic floor for incontinence and prolapse; they do not affect endometriosis.", None),
  "Kegel exercises strengthen pelvic floor support to prevent or manage urinary incontinence and pelvic organ prolapse. They have no effect on endometrial implants. True version: Kegels support the pelvic floor. (practice quiz)", kw="endometrial implants")

Q("s1", "tf",
  "A nurse is using correct anatomical terms with a client. The main purpose is to keep the client from asking difficult questions.",
  (False, "Correct terms establish professionalism, set boundaries and bridge cultural differences.", None),
  "Correct anatomical terminology establishes professionalism, maintains boundaries, reduces embarrassment and bridges cultural differences; it supports therapeutic communication. True version: it builds professional, clear communication. (practice quiz)", kw="keep the client from asking")

# ---- n1 LGBTQIA+ health and reproduction ----
Q("n1", "sata",
  "A nurse is planning health promotion care for a client who identifies as a lesbian. Which healthcare disparities and clinical factors should the nurse integrate into the care plan? Select all that apply.",
  ["*Lesbian women experience health disparities primarily driven by societal stigma and discrimination.",
   "*Lesbian women seek preventive healthcare services less frequently than heterosexual women.",
   "*Lesbian women exhibit higher statistical rates of tobacco, alcohol, and substance use compared to heterosexual peers.",
   ("Cervical and breast cancer screenings are unnecessary for lesbian women.", "Cancer screening remains essential.", "skips screening for lesbian clients"),
   ("Intimate partner violence does not occur in same-sex female relationships.", "IPV occurs in same-sex relationships; assessment remains essential.", None)],
  "Lesbian women experience disparities largely from healthcare stigma, which leads to lower use of screening and higher rates of tobacco, alcohol and substance use, plus risks of cancer, obesity, heart disease and domestic violence. Cancer screening and IPV assessment remain essential, and lesbians are at equal risk for STIs. Care uses cultural humility, health promotion and encouragement to access care. (practice quiz)", lp=True)

Q("n1", "mc",
  "A nurse is discussing family-building options with an LGBTQIA+ couple. Which statement accurately reflects reproductive care options for this population?",
  ["*Many LGBTQIA+ individuals and couples successfully utilize assisted reproductive technology (ART), donor gametes, or surrogacy.",
   ("LGBTQIA+ individuals are legally restricted from using donor gametes.", "This is not true.", None),
   ("Adoption is the only available pathway for same-sex couples seeking children.", "ART, donor insemination and surrogacy are also used.", None),
   ("ART procedures have significantly lower success rates in LGBTQIA+ individuals.", "This is not true.", None)],
  "LGBTQIA+ individuals and couples frequently use assisted reproductive technology, donor insemination and surrogacy to build families. The nurse educates and empowers with cultural humility. (practice quiz)", lp=True)

Q("n1", "mc",
  "A nurse is preparing to care for a lesbian couple on the mother-baby unit following delivery. Which action by the nurse represents an inappropriate clinical assumption?",
  ["*Assuming both partners possess expert newborn care knowledge simply because both are female.",
   ("Asking the couple how they prefer to be addressed as parents.", "This is appropriate and respectful.", None),
   ("Including the non-birthing partner in all newborn care education and feeding instructions.", "This is appropriate, family-centered care.", None),
   ("Engaging in personal reflection regarding one's own beliefs and attitudes toward LGBTQIA+ care.", "This is appropriate self-reflection.", None)],
  "Assuming both partners have expert parenting skills because both are female is a stereotype; both partners need supportive newborn care instruction. Appropriate care asks how the couple wants to be addressed, includes the non-birthing partner, and reflects on the nurse's own beliefs. (practice quiz)", kw="inappropriate", lp=True)

Q("n1", "mc",
  "Which of the following groups of women experiences health disparities due to stigma?",
  ["*Lesbian women",
   ("Teenagers", "Teens have their own risks, but the stigma-driven disparity on the slide is lesbian women.", None),
   ("Geriatric women", "Older women's care focuses on aging and quality of life.", None),
   ("Unmarried heterosexual women", "This group is not the one identified.", None)],
  "LGBTQ health: stigma leads to health disparities and risks (cancer, obesity, heart disease, substance abuse, domestic violence). Education uses cultural humility, health promotion and maintenance, educating and empowering, and encouraging access to care. (slide practice question)", kw="stigma", lp=True)

Q("n1", "tf",
  "A nurse is planning care for a lesbian client. Cervical and breast cancer screenings are not needed.",
  (False, "Cancer screening remains essential for lesbian women.", "skips screening for lesbian clients"),
  "Lesbian women seek preventive care less often because of stigma, but cervical and breast cancer screening and IPV assessment remain essential, and they are at equal risk for STIs. True version: lesbian clients need the same screenings. (practice quiz)", kw="not needed", lp=True)

Q("n1", "tf",
  "A nurse is reviewing STI risk. Lesbian women are at equal risk for sexually transmitted infections.",
  (True, "The slides note lesbians are at equal risk for STIs.", None),
  "STIs are transmitted through intercourse and oral sex, and the slides note lesbians are at equal risk; untreated STIs have complications, so screening and teaching apply to all women. (Women's Health slides)")

# ---- n2 Disability in pregnancy ----
Q("n2", "mc",
  "A postpartum nurse is caring for a new mother who is wheelchair-dependent due to paraplegia. Which nursing adaptation is most essential to support her infant care independence?",
  ["*Provide practical instruction on adjusting bassinet heights and adapting infant care equipment for wheelchair access.",
   ("Instruct the client that she must bottle-feed her newborn instead of breastfeeding.", "Paraplegia does not prevent breastfeeding; never assume.", "assumes a disabled client cannot"),
   ("Perform all newborn hygiene care for the mother without involving her.", "This removes her independence.", "assumes a disabled client cannot"),
   ("Assume the client will be unable to perform perineal self-care without total assistance.", "Never assume the amount of help needed; ask.", "assumes a disabled client cannot")],
  "Nurses promote autonomy by teaching physical adaptations, such as adjustable cribs and bassinets and modified infant care techniques, so a wheelchair-dependent mother can care for her infant. Disabled does not mean unable: determine needs based on the functions involved and support independent function. (practice quiz)", kw="most essential", lp=True)

Q("n2", "mc",
  "What is the initial action a nurse should take when initiating care for a pregnant woman who has a physical or developmental disability?",
  ["*Assess the impact of the disability on her lifestyle and ask her directly what assistance she prefers.",
   ("Immediately arrange for a home birth with specialized equipment.", "Birth setting is not the first action.", None),
   ("Assume she will require total physical support for all maternal activities.", "Never assume the amount of help needed.", "assumes a disabled client cannot"),
   ("Delegate all health history taking to a family member.", "The client is asked directly.", None)],
  "The first action is to assess how the disability affects the woman's daily life and ask her directly what accommodations she wants: disabled does not mean unable, so never assume the amount of help needed, always ask. Assessment and charting include prosthetics, assistive devices and home or infant care adaptations. (practice quiz)", kw="initial action", lp=True)

Q("n2", "sata",
  "A nurse is caring for a pregnant client with a developmental disability. Which actions are appropriate? Select all that apply.",
  ["*Adapt teaching to her cognitive level of functioning", "*Ensure safety", "*Educate her family or caregivers on her needs and the newborn's needs",
   "*Collaborate with the health care team and community services",
   ("Make all decisions for her without involving her", "Always ask; disabled does not mean unable.", "assumes a disabled client cannot")],
  "For mental or developmental disabilities the nurse adapts teaching to the client's cognitive level, ensures safety, educates family and caregivers on her and the newborn's needs, and collaborates with the team and community services. Many disabled clients are well adapted and have the same needs as other new mothers. (Special Needs slides)")

Q("n2", "tf",
  "A deaf client is admitted in labor. The nurse should decide how much help she needs without asking her.",
  (False, "Never assume the amount of help needed; always ask.", "assumes a disabled client cannot"),
  "Disabled does not mean unable. The nurse never assumes the amount of assistance needed and always asks, for physical or mental disabilities, and documents assistive devices and needed adaptations. True version: the nurse asks the client what help she wants. (Special Needs slides)", kw="without asking")

Q("n2", "tf",
  "A nurse is caring for a new mother who uses a wheelchair. Many disabled clients are well adapted and have the same care and teaching needs as other new mothers.",
  (True, "Many disabled clients are well adapted and have the same needs as other new mothers.", None),
  "Many disabled clients are well adapted to their limitations and have the same needs as other new mothers for care and teaching. The nurse determines needs based on the functions involved and supports independent function. (Special Needs slides)")

# ---- a1 Adolescent pregnancy ----
Q("a1", "mc",
  "During a prenatal assessment, a 16-year-old pregnant adolescent makes the following statements. Which comment requires the nurse's immediate priority for further assessment and intervention?",
  ["*“My boyfriend and I fight constantly, and I don't know how we'll manage when the baby arrives.”",
   ("“I noticed yucky pinkish streaks appearing on my abdomen last week.”", "Striae gravidarum are a normal second-trimester discomfort.", None),
   ("“My mother is very excited about becoming a grandmother.”", "Family support is a positive finding.", None),
   ("“I wonder if my baby will look like me or my boyfriend.”", "This is a normal statement of attachment.", None)],
  "Frequent relationship conflict and distress about managing a newborn require immediate assessment of home safety, intimate partner violence and psychosocial support. Teen pregnancy carries risks of late prenatal care, poor nutrition, single motherhood and lack of support. (practice quiz)", kw="immediate priority", lp=True)

Q("a1", "sata",
  "A nurse is planning care for a 15-year-old pregnant client. Which risks should the nurse anticipate? Select all that apply.",
  ["*Late or absent prenatal care", "*Nutritional deficits such as anemia", "*Low-birth-weight baby", "*Lack of support or single motherhood",
   ("Multiple gestation from advanced age", "Multiple gestation is an AMA risk.", None)],
  "Teen pregnancy risks, especially under 15, include denial of pregnancy with late or absent prenatal care, nutritional deficits (anemia), preeclampsia, cesarean birth, low-birth-weight babies, single motherhood and lack of support. Adolescent health also covers mental health, accidents and suicide, eating disorders, STIs and menstrual problems. (Antepartum notes)")

Q("a1", "tf",
  "A pregnant 16-year-old says she has pinkish streaks on her abdomen. This is the finding that needs the nurse's immediate priority.",
  (False, "Striae are a normal discomfort; relationship conflict and distress are the priority.", None),
  "Striae gravidarum are an expected second-trimester discomfort. In the practice question, the teen's constant fighting with her boyfriend and worry about managing the baby is the priority, because it raises safety, IPV and support concerns. True version: striae are expected. (practice quiz)", kw="immediate priority")

Q("a1", "tf",
  "A nurse is reviewing teen pregnancy risks. Pregnant adolescents are at risk for late or absent prenatal care.",
  (True, "Denial of pregnancy leads to late or absent prenatal care.", None),
  "Teen pregnancy risks include denial of pregnancy leading to late or absent prenatal care, anemia, preeclampsia, CPD and LBW babies. (Antepartum notes)")
