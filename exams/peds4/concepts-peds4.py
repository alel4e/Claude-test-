# Concept cards for Fix my misses, in teaching (blueprint) order. Each card's points must appear in its
# linked study-guide section (guide-links-peds4.py); the builder refuses to build otherwise.
import os, runpy
_CMAP = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "items-peds4.py"))["CMAP"]
M, O, E, B, D = "Musculoskeletal", "Hematologic & oncologic", "Endocrine, metabolic & genetic", "Child abuse & neglect", "Care of the dying child"

_C = [
 ("m1", M, "Pediatric musculoskeletal differences and assessment", "MSK slides", [
   "Long bones are porous and less dense; their ends are cartilaginous.",
   "Ligaments and tendons are stronger than bone.",
   "Fontanels are fibrous membranes; calcium intake is important.",
   "Assess muscles, joints (smooth, full ROM), limb length and limp, crepitus, and mobility."]),
 ("m2", M, "Clubfoot (talipes equinovarus)", "MSK slides", [
   "Equino: midfoot directed downward. Varus: hindfoot turned inward.",
   "Forefoot curls toward the heel and turns upward; Achilles tendon often short.",
   "Seen on ultrasound at 16-20 weeks.",
   "Treatment order: serial casting, then splints or corrective shoes, surgery only if needed.",
   "New cast: frequent neurovascular checks; cool, pale toes need immediate follow-up."]),
 ("m3", M, "Developmental hip dysplasia: recognizing it", "MSK slides", [
   "Femoral head and acetabulum misaligned; one or both hips.",
   "Signs: limited abduction, uneven gluteal and thigh folds, positive Ortolani-Barlow, positive Allis or Galeazzi.",
   "An older untreated child limps."]),
 ("m4", M, "Hip dysplasia treatment: Pavlik harness, traction, spica cast", "MSK slides", [
   "Pavlik harness: worn 23 hours a day, off only for skin check and bath; thin clothing under it; feed upright.",
   "Traction: may release up to 1 hour a day if permitted; check skin and neurovascular status.",
   "Spica cast: tuck diaper edges, plastic lining, change position, never lift by the bar."]),
 ("m5", M, "Scoliosis", "MSK slides", [
   "Lateral S or C curve; most common in girls during growth spurts.",
   "Signs: uneven shoulders and hips, rib hump, no pain initially.",
   "Mild: rehab. Moderate: TLSO brace 23 hours a day. Severe: spinal fusion. Unstable: halo traction.",
   "Goal: limit or stop progression of the curve.",
   "Brace: increase wearing time slowly, thin wrinkle-free liner, no powders or lotions."]),
 ("m6", M, "Cast, brace and post-op care", "MSK slides", [
   "New cast: 24-48 hours to dry, petal edges, keep clean and dry, frequent neurovascular checks.",
   "Post-op spinal fusion: more frequent neurovascular checks, ice, pain control, respiratory assessment.",
   "New numbness or weakness needs immediate follow-up; controlled pain is expected.",
   "Immobilized children need diversion, position changes, hydration and nutrition."]),
 ("o1", O, "Pediatric hematology differences and labs", "Heme/Onc slides", [
   "Newborn Hct 45-65% is normal; RBC and Hgb fall until 2-3 months.",
   "Fetal hemoglobin slowly decreases after birth.",
   "Blood volume is 80-100 mL/kg.",
   "Newborn clotting factors are low, so vitamin K is given.",
   "Platelets 150,000-350,000; PTT 35-52 seconds; WBC 5,000-10,000."]),
 ("o2", O, "Sickle cell anemia: crises", "Heme/Onc slides", [
   "Vaso-occlusive: most common, pain from tissue hypoxia.",
   "Splenic sequestration: less common, life threatening; blood pools in the spleen.",
   "Aplastic: caused by infection; reticulocytes absent.",
   "Triggers: fever and infection, hypoxia, dehydration, cold, strenuous exercise, stress, low oxygen.",
   "Symptoms start about 6 months: fever, anemia, swollen hands and feet."]),
 ("o3", O, "Sickle cell anemia: management and teaching", "Heme/Onc slides", [
   "Treatment: pain management, hydration, oxygen if hypoxic, treat infection, transfusions.",
   "Complications: infection, stroke, acute chest syndrome, renal failure, priapism.",
   "Teach: avoid triggers, no cold, treat fever immediately, immunizations, tell every provider."]),
 ("o4", O, "Hemophilia", "Heme/Onc slides", [
   "Hemophilia A is factor VIII (most common); hemophilia B (Christmas disease) is factor IX.",
   "X-linked recessive: affected males, carrier females.",
   "Signs: hemarthrosis, epistaxis, bruising, hematuria; often found after circumcision or when mobile.",
   "Labs: prolonged PTT, low factor levels. Treat by replacing the missing factor (factor VIII, DDAVP).",
   "Long term: joint deformities and contractures."]),
 ("o5", O, "Leukemia: signs, chemotherapy and prognosis", "Heme/Onc slides", [
   "Signs: pallor, fatigue, bleeding gums, nosebleeds, bruising, petechiae, big liver and spleen, fever, bone pain.",
   "Diagnosed by bone marrow test.",
   "Chemotherapy phases: induction, consolidation, delayed intensification, maintenance. Goal: complete remission.",
   "Better prognosis: age 2-10, WBC under 50,000, Hgb over 10, confined to marrow.",
   "Epoetin raises RBCs, Neupogen neutrophils, Neumega platelets."]),
 ("o6", O, "Neutropenia: ANC and infection precautions", "Heme/Onc slides", [
   "ANC = WBC x (% neutrophils + % bands) / 100.",
   "Mild 1,000-1,500; moderate 500-1,000; severe under 500.",
   "Neutropenic precautions: private room, strict handwashing, no sick visitors, meticulous IV care, Neupogen."]),
 ("o7", O, "Bleeding and nutrition during chemotherapy", "Heme/Onc slides", [
   "Bleeding precautions: no skin punctures, no aspirin, soft toothbrush, electric razor, no rectal temps, no nose blowing.",
   "Give the antiemetic before chemotherapy; small, frequent, soft, favorite foods."]),
 ("o8", O, "Wilms' tumor", "Heme/Onc slides", [
   "Kidney tumor; abdominal lump at 3-4 years, pain, high BP, fever.",
   "Do not palpate the abdomen; handle and bathe gently.",
   "Surgery removes it; chemotherapy may start before surgery."]),
 ("o9", O, "Ewing's sarcoma and osteosarcoma", "Heme/Onc slides", [
   "Ewing's: pelvis, chest wall, middle of long bones; chemotherapy first, then surgery.",
   "Osteosarcoma: ends of fast-growing bones around the knee, mostly teens; caused by gene mutations.",
   "Osteosarcoma surgery aims to remove all cancer while saving the limb."]),
 ("e1", E, "Growth hormone deficiency", "Endocrine slides", [
   "Normal birth size; below the 3rd percentile by 1 year.",
   "Infant: hypoglycemic seizures, hyponatremia, jaundice, micropenis, undescended testicles.",
   "Child: short, abdominal fat, cherubic face, high voice.",
   "Labs: low IGF-1, decreased bone age, GH stimulation test.",
   "GH is SQ daily or every other day until acceptable height, growth under 1 inch a year, or bone age 14 (girls) or 16 (boys)."]),
 ("e2", E, "Growth hormone excess", "Endocrine slides", [
   "Rare in children; often a benign pituitary adenoma.",
   "Accelerated growth, acromegaly, protruding brow and jaw, joint pain; high IGF-1 and bone age.",
   "After hypophysectomy, lifelong replacement may be needed."]),
 ("e3", E, "Precocious puberty", "Endocrine slides", [
   "Any secondary sex characteristic before age 8 in girls or 9 in boys.",
   "Tall at first, then eventual short stature.",
   "Lupron SQ daily or monthly; Synarel intranasal twice a day."]),
 ("e4", E, "Constitutional delay of puberty", "Endocrine slides", [
   "Most often hereditary; family history is very important.",
   "Girls: no breasts by 13 or no pubic hair by 14. Boys: no testicular enlargement by 14 or no pubic hair by 15.",
   "Usually no treatment; emotional support. Extreme delay: testosterone (boys), estradiol and medroxyprogesterone (girls)."]),
 ("e5", E, "Trisomy 21 (Down syndrome)", "Endocrine slides", [
   "Extra chromosome 21; most often with advanced maternal age.",
   "Signs: up-slanting eyes, protruding tongue, small low-set ears, single palmar crease, heart murmur.",
   "Congenital heart defects are a key complication.",
   "No cure; treat complications; teaching and support."]),
 ("e6", E, "Turner and Klinefelter syndromes", "Endocrine slides", [
   "Turner 45,X: lymphedema, webbed neck, short stature, no breast development; GH at 1-2 years, estrogen in the preteen years.",
   "Klinefelter 47,XXY: tall, thin, small testes, gynecomastia; found with delayed puberty or poor school performance.",
   "Klinefelter testosterone IM every 3-4 weeks from 11-12 years does not restore fertility."]),
 ("e7", E, "Newborn screening and PKU", "Endocrine slides", [
   "Newborn screen at 24-48 hours, after feeding has started.",
   "PKU: cannot convert phenylalanine to tyrosine; musty odor.",
   "Low-phenylalanine diet for life: no meat, fish, eggs, milk, cheese, nuts, beans or aspartame."]),
 ("e8", E, "Galactosemia and MSUD", "Endocrine slides", [
   "Galactosemia: galactose-free formula (Nutramigen) for life; untreated may die within 1 month; complications can still occur.",
   "MSUD: maple syrup odor, starts at 5-7 days; no leucine, isoleucine or valine.",
   "MSUD: illness can cause ketoacidosis; check urine ketones daily; liver transplant cures."]),
 ("e9", E, "Type 1 diabetes", "Endocrine slides", [
   "Beta cells destroyed; exogenous insulin is required.",
   "Signs: polyuria, polydipsia, polyphagia, weight loss, enuresis; candida in teen girls.",
   "Diagnosis: glucose over 200, HbA1c over 7."]),
 ("e10", E, "Nursing management of endocrine, metabolic and genetic disorders", "Endocrine slides", [
   "Treat the child by chronological age.",
   "Concerns: body image, self-esteem, social interaction, anxiety, knowledge deficit, caregiver strain."]),
 ("b1", B, "Types of abuse and risk factors", "Abuse slides", [
   "Physical abuse risks: age under 3, prematurity, unrelated male caretaker, substance abuse, disability, isolation, young parents.",
   "Sexual abuse risks: stepfather, being female, mother working outside the home, poor parent relationship."]),
 ("b2", B, "Recognizing and evaluating abuse and neglect", "Abuse slides", [
   "Abuse: injuries in various stages of healing, demarcated burns, instrument marks, behavior change.",
   "Neglect: undernourished, unclean, wrong clothes for the season, untreated dental problems.",
   "Interview the child and parent alone and together; compare the story with the injury and development; consider culture."]),
 ("b3", B, "Munchausen by proxy and reporting", "Abuse slides", [
   "Munchausen by proxy: child under 6, mother 90%, symptoms disappear when the parent is absent.",
   "Nurses must report suspected abuse; proof is not required.",
   "Document with photos, diagrams, own words and chain of custody; video surveillance for Munchausen."]),
 ("d1", D, "Children's concepts of death", "Dying child slides", [
   "Infant: no concept. Toddler: cannot tell separation from death.",
   "Preschooler: death is temporary; magical thinking can cause guilt.",
   "School-age: by 8-10, death is permanent; death anxiety.",
   "Adolescent: feels invincible; body image and isolation from friends; may show anger."]),
 ("d2", D, "Supporting the dying child and family", "Dying child slides", [
   "Open communication; don't take anger personally.",
   "Encourage vigil, support cultural practices, offer keepsakes; it's okay to cry with the family.",
   "Comfort and routine care with the parents involved."]),
 ("d3", D, "Postmortem care and bereavement", "Dying child slides", [
   "Allow time with the body, save all personal items, follow the family's wishes, offer the chaplain.",
   "Families grieve differently; include siblings.",
   "Bereavement support continues after the death."]),
]

CONCEPTS = [{"id": cid, "unit": unit, "title": title, "source": src, "points": pts, "items": _CMAP[cid]}
            for cid, unit, title, src, pts in _C]
