# Concept cards for Fix my misses, in outline order. Each card's points must appear in its linked guide section.
import os, runpy
_CMAP = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "items-mb4.py"))["CMAP"]
MM, IP, CO, IN, SX, SP, AD, LO, PR, PP, MN, ST, WH, RC = (
    "Medication math", "IPV & trauma-informed care", "Contraception & abortion care", "Infertility & genetics",
    "Sexuality, anatomy & communication", "Inclusive & special populations", "Adolescent pregnancy",
    "Pregnancy loss & bereavement", "Prenatal & antepartum assessment", "Postpartum care & education",
    "Perimenopause & menopause", "STI screening & teaching", "Women's health screening", "Reproductive health conditions")
_C = [
 ("m1", MM, "IV medication math (mL/hr)", "Intrapartum notes; High Risk OB Part 2 notes", [
   "Set up the units first: find the concentration, then divide the hourly dose by it.",
   "Oxytocin 30 units in 500 mL is 60 milliunits/mL, so milliunits/min equals mL/hr.",
   "Magnesium is ordered in g/hr: divide by g per mL.",
   "Magnesium 40 g in 1,000 mL: 25 mL per gram; loading 4-6 g, then 1-2 g/hr."]),
 ("i1", IP, "IPV: screening and safety", "practice quiz; Women's Health slides", [
   "Screen in private, away from a controlling partner.",
   "Assess immediate safety, give shelter information and make a safety plan together.",
   "No police report or confrontation without the client's consent: it can raise her risk.",
   "IPV can be physical, sexual or psychological."]),
 ("k1", CO, "How contraception works; effectiveness", "practice quiz; Family Planning slides", [
   "Correct and consistent use by the client is the biggest factor in effectiveness.",
   "Combined hormonal methods suppress LH and FSH, which stops ovulation.",
   "Only condoms protect against STIs."]),
 ("k2", CO, "Hormonal methods", "practice quiz; Family Planning slides", [
   "No estrogen methods for women over 35 who smoke: MI, stroke and clots.",
   "Progestin-only pills suit breastfeeding.",
   "Depo-Provera: injection every 3 months. Nexplanon: implant up to 5 years. Patch: on an outer extremity.",
   "Combination pills prevent functional ovarian cysts."]),
 ("k3", CO, "Barrier, natural and emergency methods", "practice quiz; Family Planning slides", [
   "Copper IUD and ulipristal (Ella) work up to 5 days; Plan B loses effect after 72 hours.",
   "Leave the diaphragm in at least 6 hours after intercourse.",
   "Symptothermal method combines temperature, cervical mucus and calendar signs."]),
 ("k4", CO, "Abortion care", "practice quiz; Family Planning slides", [
   "Ectopic pregnancy is a contraindication to medical abortion.",
   "Give non-judgmental, unbiased information and connect to counseling.",
   "Abortion types: medical, surgical, therapeutic, elective."]),
 ("f1", IN, "Infertility: definition and determinants", "practice quiz; Special Needs slides; slide practice question", [
   "Infertility: no conception after 12 months of unprotected intercourse (6 months if over 35), or 3 consecutive losses.",
   "Primary: never pregnant. Secondary: pregnant before, now unable.",
   "Female age over 35 lowers fertility; fertility peaks at 24-25.",
   "Avoid douching when trying to conceive."]),
 ("f2", IN, "Infertility evaluation", "practice quiz; Special Needs slides", [
   "Order: history of both partners, semen analysis, ovulation and HSG, then ART.",
   "Male tested first: semen analysis normal 40-300 million; under 10 million is subfertile.",
   "HSG shows whether the fallopian tubes are open.",
   "Male factors about 20%, female about 40%; strenuous exercise causes amenorrhea."]),
 ("f3", IN, "Fertility drugs and ART", "practice quiz; Special Needs slides; slide practice question", [
   "Clomid raises FSH to stimulate ovulation; watch for multiple births.",
   "Fertility drug contraindications: ovarian failure, thyroid or adrenal dysfunction, ovarian cysts, pregnancy.",
   "IVF: fertilized in a lab dish. GIFT: gametes in the tube, fertilization in the body. ZIFT: zygote in the tube.",
   "Discuss other options: cryopreservation, surrogacy, adoption, remaining childless."]),
 ("f4", IN, "Genetic counseling and confidentiality", "practice quiz; 4.14 worksheet", [
   "Counseling starts with a complete history and physical of both partners.",
   "Unknown family history (adoption) is a reason for counseling.",
   "Keep the client's history confidential.",
   "Teratogens: drugs, infections, environment; most dangerous early in pregnancy."]),
 ("s1", SX, "Sexuality, anatomy and communication", "practice quiz; 4.15 worksheet", [
   "Genital touching at age 3 is normal; redirect to private spaces.",
   "Correct anatomical terms build professionalism and clear communication.",
   "Male: vas deferens, scrotum, ejaculatory duct, Cowper's glands. Female: Bartholin's glands, lactiferous ducts.",
   "Kegels strengthen the pelvic floor for incontinence and prolapse.",
   "Antidepressants and anticonvulsants lower libido; calcium channel blockers cause fewer sexual problems."]),
 ("n1", SP, "LGBTQIA+ health", "practice quiz; Women's Health slides; slide practice question", [
   "Stigma causes health disparities: less screening, more tobacco, alcohol and substance use.",
   "Lesbian clients still need cancer screening and IPV assessment and are at equal STI risk.",
   "Many LGBTQIA+ couples use ART, donor gametes or surrogacy.",
   "Ask how parents want to be addressed; never assume skills based on gender."]),
 ("n2", SP, "Disability in pregnancy", "practice quiz; Special Needs slides", [
   "Disabled does not mean unable: never assume the help needed, always ask.",
   "Teach adaptations such as bassinet height for a wheelchair user.",
   "For developmental disability: adapt teaching to cognitive level, ensure safety, teach caregivers."]),
 ("a1", AD, "Adolescent pregnancy", "practice quiz; Antepartum notes", [
   "Relationship conflict or distress in a pregnant teen is the priority: assess safety and IPV.",
   "Teen risks: late prenatal care, anemia, preeclampsia, low birth weight, lack of support."]),
 ("l1", LO, "Perinatal loss and bereavement", "practice quiz; Special Needs slides", [
   "Private room away from other mothers; keep the family together.",
   "Encourage seeing and holding the baby; offer keepsakes.",
   "Don't trivialize, diminish, explain or impose beliefs; reassure with your caring presence.",
   "Ask about spiritual preferences; follow up with phone calls and support groups.",
   "Next pregnancy: fear and anxiety; clear updates and more frequent visits."]),
 ("p1", PR, "Prenatal risk and labor complications", "practice quiz; Women's Health slides; 4.14 worksheet", [
   "SAB risk: uncontrolled diabetes, thyroid, celiac or autoimmune disease; advanced maternal age.",
   "PID scars the tubes: infertility and ectopic pregnancy.",
   "BV in pregnancy raises the risk of preterm labor and endometritis.",
   "Shoulder dystocia: turtle sign, McRoberts with suprapubic pressure. Tachysystole: more than 5 in 10 minutes.",
   "Cord prolapse needs emergency cesarean; Triple I is fever with fetal tachycardia."]),
 ("o1", PP, "Postpartum sexuality", "practice quiz", [
   "Wait until 6 weeks or provider clearance to resume intercourse.",
   "Readiness varies: healing, fatigue, hormones and emotions.",
   "Low estrogen during breastfeeding causes vaginal dryness.",
   "Breastfeeding mothers still need contraception teaching."]),
 ("z1", MN, "Perimenopause and menopause", "practice quiz; Women's Health slides; slide practice question", [
   "Perimenopause: irregular cycles and hot flashes while menses continue.",
   "Menopause: 12 consecutive months without menses.",
   "Night sweats, sexual dysfunction and weight gain can all occur.",
   "Treatment: lifestyle changes, alternative medicine, hormone replacement therapy."]),
 ("x1", ST, "STIs and vaginitis", "practice quiz; Women's Health slides; 4.13 worksheet", [
   "Chlamydia: most common bacterial STI, mostly asymptomatic, leading cause of preventable infertility.",
   "Trichomoniasis: frothy yellow-green discharge; sexually spread, not from toilet seats; treat the partner.",
   "Gonorrhea: often asymptomatic; postcoital bleeding, discharge; treat the partner.",
   "Candida: cheesy discharge; 3 of 4 women.",
   "Abnormal discharge needs a provider: symptoms overlap.",
   "HPV: most common STI virus, main cause of cervical cancer, preventable by vaccine."]),
 ("w1", WH, "Osteoporosis and screening", "Women's Health slides; 4.13 worksheet; Test 4 blueprint", [
   "Osteoporosis priority: risk for falls.",
   "Teach fall prevention, calcium and vitamin D, weight-bearing exercise.",
   "Drugs: bisphosphonates and estrogen receptor modulators.",
   "Breast cancer risks: obesity, smoking, heavy drinking, BRCA1 in the family.",
   "Pap smear screens for cervical cancer; UTI in the elderly can cause confusion."]),
 ("r1", RC, "PCOS, endometriosis and benign conditions", "4.13 worksheet; Women's Health slides; slide practice question", [
   "PCOS: irregular menses, hirsutism, alopecia; check for metabolic syndrome.",
   "Endometriosis: menstrual pain unlike usual cramps, pelvic pressure, low back pain.",
   "Chronic pelvic pain is hard to treat.",
   "Leiomyoma (fibroid): benign; blood loss can cause anemia.",
   "Most functional ovarian cysts go away on their own."]),
]
CONCEPTS = [{"id": cid, "unit": unit, "title": title, "source": src, "points": pts, "items": _CMAP[cid]} for cid, unit, title, src, pts in _C]
