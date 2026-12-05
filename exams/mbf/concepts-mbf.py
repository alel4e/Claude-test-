# Concept cards for Fix my misses, in lecture order. Each card's points must appear in its linked guide section.
# Unit 3 (mn3) and Unit 4 (mb4) cards are reused with their ids prefixed 3/4 and topics mapped to the final's topics.
import os, runpy
_H = os.path.dirname(os.path.abspath(__file__))
_CMAP = runpy.run_path(os.path.join(_H, "items-mbf.py"))["CMAP"]
CM, NB, PP, NU, BF, PG, FD, EF, FP, WH = ("Contemporary MN nursing", "Newborn care", "Postpartum care", "Maternal & newborn nutrition", "Breastfeeding",
    "Pregnancy changes", "Fetal development", "Fetal monitoring", "Feto-pelvic relationships", "Women's health")
_C = [
 ("c1", CM, "OB terms, GTPAL and due dates", "Contemporary MN slides; practice quiz", [
   "Gravida counts every pregnancy, including the current one.",
   "Para counts births at 20 weeks or more; abortion is a loss before 20 weeks.",
   "GTPAL: term, preterm, abortions, living children.",
   "Naegele's rule: LMP minus 3 months, plus 7 days, plus 1 year.",
   "McDonald's method: fundal height in cm equals weeks of gestation, plus or minus 2."]),
 ("c2", CM, "Standards, culture and vulnerable populations", "Contemporary MN slides", [
   "Meeting AWHONN standards of practice is the best defense against negligence.",
   "Culturally sensitive care adapts to who decides, gender roles, taboos and religious practices.",
   "Vulnerable populations carry risks that build on each other."]),
 ("n1", NB, "Gestational age, size and preterm or post-term risks", "Care of the Newborn slides; practice quiz", [
   "Gestational age predicts maturity better than weight.",
   "AGA is the 10th-90th percentile; SGA is under the 10th; LGA is over the 90th.",
   "LGA risks: birth trauma, hypoglycemia, polycythemia. SGA risks: heat loss, meconium aspiration, hypoglycemia.",
   "Post-term infants have dry, peeling skin, little vernix and meconium aspiration risk."]),
 ("n2", NB, "Routine newborn care and teaching", "Care of the Newborn slides; practice quiz", [
   "Cord care: don't clean it, assess it; it falls off in 7-14 days.",
   "After circumcision: check frequently, petroleum jelly unless Plastibell, watch for the first void, no alcohol.",
   "Don't retract an uncircumcised foreskin.",
   "Delay the first bath at least 12 hours."]),
 ("n3", NB, "Transition: reactivity, warmth and glucose", "Care of the Newborn slides; practice quiz", [
   "The first 30 minutes are the alert golden hour for skin-to-skin and the first feed.",
   "Brown fat makes heat without shivering.",
   "Heat loss: conduction, convection, evaporation, radiation.",
   "Cold stress causes acrocyanosis, more oxygen use, hypoglycemia and metabolic acidosis.",
   "Newborn glucose: 40-60 mg/dL on day 1, 50-90 after."]),
 ("n4", NB, "Bilirubin, kidneys and stools", "Care of the Newborn slides; practice quiz", [
   "Jaundice in the first 24 hours is pathologic; after 24 hours it is physiologic.",
   "Rh or ABO incompatibility raises hyperbilirubinemia risk.",
   "Void within 12-24 hours; brick-red uric acid crystals can appear early.",
   "Stools go from black meconium to green transitional to yellow seedy (breastfed)."]),
 ("n5", NB, "Newborn medications and pain", "Care of the Newborn slides; practice quiz", [
   "Erythromycin eye ointment within 1 hour prevents gonorrhea and chlamydia eye infection.",
   "Vitamin K IM in the left vastus lateralis prevents hemorrhagic disease.",
   "Hepatitis B vaccine in the right thigh; add HBIG if the mother is HBsAg positive or unknown.",
   "A NIPS score of 3 or more needs immediate intervention."]),
 ("n6", NB, "Newborn physical findings and reflexes", "Practice quiz", [
   "Caput succedaneum crosses suture lines; cephalhematoma does not and raises jaundice risk.",
   "Milia are white papules on the nose; erythema toxicum is a harmless flea-bite rash.",
   "Mongolian spots are normal blue-gray marks, not bruises.",
   "An asymmetric Moro reflex suggests a clavicle fracture or brachial plexus injury."]),
 ("o1", PP, "Involution, lochia and perineal care", "Postpartum Care slides; practice quiz", [
   "The fundus is firm and midline at or below the umbilicus, descending about 1 cm a day.",
   "Breastfeeding and early ambulation help involution; a full bladder and retained fragments slow it.",
   "Afterpains come from oxytocin contracting the uterus.",
   "Ice the perineum the first 24 hours, heat after."]),
 ("o2", PP, "Postpartum hemorrhage, QBL and the bladder", "Postpartum Care slides; practice quiz", [
   "Uterine atony is the most common cause of early PPH: massage a boggy fundus.",
   "A firm fundus with bright red bleeding points to a laceration or hematoma.",
   "QBL: weigh items, 1 g = 1 mL; a 10% hematocrit drop is hemorrhage.",
   "A full bladder pushes the fundus up and aside: empty it first."]),
 ("o3", PP, "Postpartum infection and clots", "Postpartum Care slides; practice quiz", [
   "Endometritis: fever, chills, tachycardia, foul lochia, uterine tenderness.",
   "DVT: leg pain and swelling; PE: sudden shortness of breath, chest pain, tachycardia.",
   "Some WBC rise is normal right after birth."]),
 ("o4", PP, "Psychological adaptation and mood", "Postpartum Care slides; practice quiz", [
   "Rubin's phases: taking-in, taking-hold, letting-go.",
   "Baby blues start around day 3 and last a few days; they are normal.",
   "Postpartum depression lasts beyond 2 weeks and can occur anytime in the first year.",
   "Malattachment: not looking at, touching or naming the infant."]),
 ("o5", PP, "Postpartum medications and discharge teaching", "Postpartum Care slides; practice quiz", [
   "RhoGAM within 72 hours if the mother is Rh negative and the baby Rh positive.",
   "Rubella vaccine is teratogenic: avoid pregnancy for 1 month; it is safe with breastfeeding.",
   "Depo-Provera every 3 months; long use risks bone loss.",
   "Report fever over 100.4 F, heavy bleeding, a painful red leg, or thoughts of harm."]),
 ("t1", NU, "Maternal nutrition", "Maternal Nutrition slides; practice quiz", [
   "Normal-BMI weight gain is 25-35 lb; obese 11-20 lb.",
   "Second and third trimesters need 340-452 extra calories a day.",
   "Folic acid prevents neural tube defects; iron prevents anemia.",
   "Pica risks anemia and lead poisoning: assess without judgment.",
   "Lactation needs 500-1,000 extra calories (slides)."]),
 ("t2", NU, "Newborn nutrition and weight", "Newborn Nutrition slides; practice quiz", [
   "Up to 10% weight loss is normal; regained by 2 weeks.",
   "Percent loss = (birth weight - current weight) / birth weight x 100.",
   "Feed on demand 8-12 times a day; 5-8 voids a day by the end of week 1.",
   "Glucose under 40: feed and recheck in 30 minutes.",
   "No cow's milk or honey in the first year."]),
 ("b1", BF, "Lactation physiology and benefits", "Breastfeeding slides", [
   "Prolactin makes milk; oxytocin lets it down.",
   "Breastfeeding helps involution and lowers ovarian and breast cancer risk.",
   "AAP: exclusive breastfeeding for 6 months."]),
 ("b2", BF, "Latch, positions and safe start", "Breastfeeding slides", [
   "Bring the baby to the breast, chin to breast, mouth wide, tongue down.",
   "Feed every 2-3 hours, at least 8 times a day.",
   "Avoid bottles and pacifiers the first 4 weeks.",
   "Football hold after a cesarean; check ID bands first."]),
 ("b3", BF, "Breastfeeding problems and cautions", "Breastfeeding slides; practice quiz", [
   "Engorgement: frequent feeds, hand express to soften, don't pump to empty.",
   "Non-breastfeeding engorgement: supportive bra, ice, no stimulation.",
   "Mastitis: antibiotics, warm compresses and keep breastfeeding.",
   "Bottle feed with untreated active TB or HIV with a high viral load."]),
 ("g1", PG, "Childbirth education and family adjustment", "Pregnancy Responses slides", [
   "Prepared childbirth supports informed choices and coping; it is not pain-free.",
   "Couvade is a father's response to the transition to fatherhood.",
   "Sibling reactions depend on age."]),
 ("g2", PG, "Body changes in pregnancy", "Pregnancy Responses slides; practice quiz", [
   "Blood volume rises 40-45% and heart rate 15-20 bpm.",
   "A hematocrit under 35% is anemia in pregnancy.",
   "Supine hypotension: turn her to the left side.",
   "Proteinuria is abnormal; glycosuria may occur.",
   "Cholestasis: itchy hands and feet; delivery at 37 weeks."]),
 ("g3", PG, "Pregnancy hormones and signs", "Pregnancy Responses slides; practice quiz", [
   "hCG keeps the corpus luteum active; hPL raises glucose for the fetus.",
   "Progesterone maintains the lining and calms the uterus.",
   "Chadwick's is bluish cervix; Goodell's is softening; Hegar's is lower segment softening.",
   "Positive signs: fetal heartbeat, fetal outline on ultrasound, movement felt by the examiner."]),
 ("d1", FD, "Conception, implantation and twins", "Fetal Development slides", [
   "Fertilization occurs in the outer third of the fallopian tube.",
   "Implantation occurs between days 5 and 10.",
   "Ectoderm forms skin and nerves; mesoderm muscle and blood; endoderm linings.",
   "Identical twins are always the same sex."]),
 ("d2", FD, "Placenta, cord and amniotic fluid", "Fetal Development slides; practice quiz", [
   "The placenta usually forms in the upper posterior uterus.",
   "The cord has 1 vein (oxygen) and 2 arteries.",
   "The placenta exchanges gases, nutrients and wastes and makes hormones."]),
 ("d3", FD, "Fetal milestones, teratogens and circulation", "Fetal Development slides; practice quiz", [
   "The embryonic period (organogenesis) is the most sensitive to teratogens.",
   "Viability is about 24 weeks or 500 g.",
   "The fundus is at the umbilicus at 20 weeks.",
   "Ductus venosus bypasses the liver; foramen ovale and ductus arteriosus bypass the lungs."]),
 ("e1", EF, "Monitoring methods, contractions and baseline", "Fetal Monitoring slides; practice quiz", [
   "Internal monitoring needs 2 cm dilation, ruptured membranes and a known presenting part.",
   "Variability: absent 0, minimal 5 or less, moderate 6-25, marked over 25.",
   "Intermittent auscultation suits low-risk labor."]),
 ("e2", EF, "Accelerations, decelerations and categories", "Fetal Monitoring slides; practice quiz", [
   "Reactive NST: 15 x 15 accelerations after 32 weeks.",
   "VEAL CHOP: variable-cord, early-head, accels-okay, late-placenta.",
   "Category III needs prompt action and possibly delivery."]),
 ("f1", FP, "Five P's, lie, presentation, station and position", "Feto-Pelvic slides; practice quiz", [
   "The five P's: passenger, passageway, powers, position, psyche.",
   "Station is measured from the ischial spines (0); minus is above, plus is below.",
   "A shoulder (scapula) presentation means a transverse lie."]),
 ("f2", FP, "Pelvis, powers, cardinal movements and positions", "Feto-Pelvic slides; practice quiz", [
   "Cardinal movements: engagement, descent, flexion, internal rotation, extension, external rotation, expulsion.",
   "The upper uterine segment thickens; the lower segment thins.",
   "Upright positions and frequent changes help labor."]),
 ("y1", WH, "Hysterectomy care", "Practice quiz", [
   "Hysterectomy is for symptomatic fibroids, prolapse, severe endometriosis or cancer.",
   "Before surgery: consent, NPO, baseline vitals, type and crossmatch.",
   "Report heavy bleeding or bloody urine after surgery.",
   "Early ambulation and SCDs prevent DVT; no heavy lifting or intercourse for 6-8 weeks."]),
]
_T3 = {"Antepartum care": "Antepartum care", "Intrapartum care": "Intrapartum care", "High-risk OB": "High-risk OB"}
_T4 = runpy.run_path(os.path.join(_H, "items-mbf.py"))["_T4"]
_mn3 = runpy.run_path(os.path.join(_H, "..", "mn3", "concepts-mn3.py"))["CONCEPTS"]
_mb4 = runpy.run_path(os.path.join(_H, "..", "mb4", "concepts-mb4.py"))["CONCEPTS"]
CONCEPTS = [{"id": cid, "unit": unit, "title": title, "source": src, "points": pts, "items": _CMAP[cid]} for cid, unit, title, src, pts in _C]
CONCEPTS += [{**c, "id": "3" + c["id"], "unit": _T3[c["unit"]], "items": _CMAP.get("3" + c["id"], [])} for c in _mn3]
CONCEPTS += [{**c, "id": "4" + c["id"], "unit": _T4[c["unit"]], "items": _CMAP.get("4" + c["id"], [])} for c in _mb4]
