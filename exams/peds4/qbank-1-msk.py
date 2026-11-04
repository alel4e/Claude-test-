# MUSCULOSKELETAL  (source: MSK slides)

# ---- m1 Pediatric differences and assessment ----
Q("m1", "mc",
  "A 6-year-old fell from the monkey bars and has wrist pain. The parent asks why children are hurt differently than adults. Which statement by the nurse is MOST accurate?",
  ["*“A child's ligaments and tendons are stronger than the bones.”",
   ("“A child's bones are denser than an adult's.”", "Children's long bones are porous and LESS dense than adult bones.", "reverses bone density"),
   ("“The ends of a child's long bones are already solid bone.”", "The ends of a child's long bones are cartilaginous, not fully formed bone.", None),
   ("“A child's fontanels are rigid plates of bone.”", "Fontanels are fibrous membranes, not bone.", None)],
  "Pediatric musculoskeletal differences: fontanels are fibrous membranes, long bones are porous and less dense, the ends of long bones are cartilaginous, and ligaments and tendons are stronger than bone. Because the ligaments hold better than the bone, the bone is the weaker point when force is applied. Calcium intake is important for growing bones. (MSK slides)", kw="MOST accurate")

Q("m1", "tf",
  "A school-age child is being assessed after a fall. A child's long bones are more porous and less dense than an adult's.",
  (True, "Pediatric long bones are porous and less dense.", None),
  "Children's long bones are porous and less dense than adult bones, and their ends are cartilaginous. That is why the nurse assesses bones, joints, muscles and mobility carefully after any injury and why calcium intake matters during growth. (MSK slides)")

Q("m1", "tf",
  "A nurse is teaching parents about their child's growing body. In a child, the ligaments and tendons are weaker than the bones.",
  (False, "In children, ligaments and tendons are STRONGER than bone.", "reverses ligament and bone strength"),
  "In children the ligaments and tendons are stronger than bone, while the bones themselves are porous and less dense. True version: a child's ligaments and tendons are stronger than the bones. (MSK slides)", kw="weaker")

Q("m1", "sata",
  "A nurse is performing a musculoskeletal assessment on a 4-year-old. Which findings should the nurse assess? Select all that apply.",
  ["*Muscle tenderness or weakness",
   "*Smooth joint movement and full range of motion",
   "*Whether the limbs are the same length and whether the child limps",
   "*Crepitus or pain in tendons and ligaments",
   "*Mobility",
   ("Fontanel closure", "Fontanels are fibrous membranes of infancy; checking them is not part of a 4-year-old's musculoskeletal assessment on these slides.", None)],
  "The pediatric musculoskeletal assessment covers muscles (tenderness, weakness), joints (smooth movement, full ROM), bones (limbs the same length, limping), tendons and ligaments (crepitus, pain) and mobility, which the slides stress as important. Comparing both sides finds asymmetry, an early clue in hip dysplasia and scoliosis. (MSK slides)")

# ---- m2 Clubfoot ----
Q("m2", "mc",
  "A nurse is examining a newborn with suspected talipes equinovarus. Which finding is consistent with this diagnosis?",
  ["*The forefoot curls toward the heel and turns upward, with the hindfoot turned inward",
   ("Uneven gluteal and thigh folds", "Uneven folds are a sign of developmental hip dysplasia.", "mixes clubfoot with DDH"),
   ("A rib hump when the infant is held forward", "A rib hump is a sign of scoliosis.", None),
   ("Limited abduction of one hip", "Limited abduction is the hallmark of hip dysplasia.", "mixes clubfoot with DDH")],
  "Clubfoot (talipes equinovarus) is a congenital abnormality of foot position: talipes = foot and ankle, equino = the midfoot directed downward, varus = the hindfoot turned inward, often with a shortened Achilles tendon. The forefoot curls toward the heel (adduction) and turns upward (partial supination). It is found on physical exam, X-ray, or prenatal ultrasound at 16-20 weeks. (MSK slides)")

Q("m2", "blanks",
  "A parent asks what the term talipes equinovarus means. The nurse explains that “equino” means the midfoot is directed {0}, and “varus” means the hindfoot is turned {1}.",
  [["*downward", ("upward", "The midfoot points downward; it is the forefoot that turns upward.", None)],
   ["*inward", ("outward", "Varus means turned inward.", "mixes up varus")]],
  "Talipes refers to the foot and ankle, equino to the midfoot directed downward, and varus to the hindfoot turned inward. The Achilles tendon is often shortened, which holds the foot in position. (MSK slides)")

Q("m2", "mc",
  "The parents of a newborn with clubfoot ask what treatment will happen FIRST. Which response by the nurse is correct?",
  ["*“Serial casting, changed over several weeks, gradually moves the foot into position.”",
   ("“Surgery to lengthen the Achilles tendon is done first.”", "Surgery is used only if casting and splinting do not correct the foot.", "puts surgery first"),
   ("“Corrective shoes are started first, before any cast.”", "Splints or corrective shoes FOLLOW casting.", None),
   ("“A Pavlik harness is applied first.”", "The Pavlik harness treats hip dysplasia.", "mixes clubfoot with DDH")],
  "Clubfoot is treated with serial casting first (over about 4-6 weeks), then splinting or corrective shoes; surgery is done only if needed. The nurse teaches cast care during casting and post-op care if surgery follows. (MSK slides)", kw="FIRST", lp=True)

Q("m2", "order",
  "An infant is being treated for clubfoot. Place the treatment steps in the order they are used.",
  ["Serial casting", "Splinting or corrective shoes", "Surgery, only if still needed"],
  "Treatment of clubfoot is serial casting first, followed by splinting or corrective shoes, with surgery only if the foot is still not corrected. Teaching follows each step: cast care, post-op care, then discharge teaching. (MSK slides)")

Q("m2", "tf",
  "A pregnant client asks when clubfoot can be found. Clubfoot can be seen on ultrasound at 16-20 weeks of gestation.",
  (True, "Prenatal ultrasound at 16-20 weeks can show clubfoot.", None),
  "Clubfoot is diagnosed by physical assessment, X-ray, or ultrasound at 16-20 weeks of gestation. A prenatal diagnosis lets the nurse begin teaching the family before birth. (MSK slides)")

Q("m2", "mc",
  "An infant had a new serial cast applied to the right leg for clubfoot 2 hours ago. Which finding requires immediate follow-up?",
  ["*The toes are cool and pale with slow capillary refill",
   ("The cast edges have been petaled", "Petaling rough edges protects the skin; it is expected care.", None),
   ("The cast is still damp", "A new cast takes 24-48 hours to dry.", None),
   ("The infant is fussy during the diaper change", "Fussiness alone does not signal circulation compromise.", None)],
  "Cast care centers on frequent neurovascular and skin assessment, petaling rough edges, keeping the cast clean and dry, a 24-48 hour drying time, and teaching when to call the provider. Cool, pale toes with slow refill mean the cast may be compressing circulation, which is an emergency. (MSK slides)", kw="immediate follow-up", lp=True)

Q("m2", "tf",
  "The parents of a newborn with clubfoot are told about the treatment plan. Clubfoot is treated first with surgery to lengthen the Achilles tendon.",
  (False, "Serial casting comes first; surgery is only if needed.", "puts surgery first"),
  "Serial casting, then splinting or corrective shoes, is the treatment; surgery is done only if needed. True version: clubfoot is treated first with serial casting. (MSK slides)", kw="first")

# ---- m3 Developmental hip dysplasia: diagnosis ----
Q("m3", "sata",
  "A nurse is assessing a 2-week-old for developmental dysplasia of the hip. Which findings support this diagnosis? Select all that apply.",
  ["*Limited abduction of the affected hip",
   "*Uneven gluteal and thigh fat folds",
   "*A positive Ortolani-Barlow maneuver (hip click)",
   "*One knee lower than the other when the knees are flexed (Allis/Galeazzi sign)",
   ("The forefoot curls toward the heel", "Forefoot adduction is clubfoot.", "mixes clubfoot with DDH"),
   ("A rib hump", "A rib hump is scoliosis.", None)],
  "In DDH the femoral head and acetabulum are improperly aligned, on one or both sides. Signs are limited abduction of the affected hip, asymmetry of the gluteal and thigh folds, a positive Ortolani-Barlow maneuver (hip click), and telescoping of the thighs with a positive Allis or Galeazzi sign. Ultrasound and X-ray confirm it. (MSK slides)")

Q("m3", "mc",
  "A 2-year-old with hip dysplasia that was never treated is seen in the clinic. Which finding should the nurse MOST expect?",
  ["*A limp when the child walks",
   ("The forefoot curling toward the heel", "That is clubfoot.", "mixes clubfoot with DDH"),
   ("An S-shaped curve of the spine", "That is scoliosis.", None),
   ("A musty body odor", "A musty odor is PKU.", None)],
  "Limited abduction is the main sign in an infant, but an older untreated child with DDH presents with a limp, because the femoral head does not sit in the acetabulum when weight is borne. That is why early screening (Ortolani-Barlow, fold symmetry) matters. (MSK slides)", kw="never treated")

Q("m3", "cloze",
  "A nurse is reviewing findings in four children. Match each finding to the condition it suggests.",
  [("One knee lower than the other with the knees flexed", "Developmental hip dysplasia"),
   ("A rib hump and uneven shoulders", "Scoliosis"),
   ("The forefoot curls toward the heel and turns upward", "Clubfoot"),
   ("Bone pain and swelling near the knee in a teen", "Osteosarcoma")],
  "A positive Allis/Galeazzi sign (one knee lower) is DDH. A rib hump, uneven hips and shoulders and a prominent scapula are scoliosis. Forefoot adduction with partial supination is clubfoot. Bone pain and swelling around the knee (distal femur) in a teen points to osteosarcoma. (MSK slides)",
  extras=[("Hemophilia", "Hemophilia causes bleeding into joints (hemarthrosis), not these structural findings.", None)],
  rows={"One knee lower than the other with the knees flexed": "An infant lying supine with hips and knees flexed has one knee lower than the other. Which condition does this suggest?"})

Q("m3", "tf",
  "A nurse is teaching about developmental hip dysplasia. DDH affects only one hip.",
  (False, "DDH can be unilateral or bilateral.", None),
  "In DDH the femoral head and acetabulum are improperly aligned; it can be unilateral or bilateral, and the cause is unknown with a possible genetic component. Bilateral DDH can hide asymmetry, so the nurse uses all the signs. True version: DDH can affect one or both hips. (MSK slides)", kw="only one")

# ---- m4 DDH treatment: Pavlik harness, traction, spica cast ----
Q("m4", "mc",
  "The nurse taught the parents of a 6-week-old about the Pavlik harness. Which statement by a parent indicates a need for further teaching?",
  ["*“I'll take the harness off at night so she can sleep comfortably.”",
   ("“I'll put a thin layer of clothing under the straps.”", "This is correct: a thin layer of clothes protects the skin.", None),
   ("“I'll feed her in an upright position.”", "This is correct: feed the infant upright.", None),
   ("“I'll take it off only to bathe her and check her skin.”", "This is correct: it is worn 23 hours a day, off only for skin assessment and bath.", None)],
  "The Pavlik harness is worn 23 hours a day and removed only for skin assessment and bathing. A thin layer of clothes protects the skin, the infant is fed upright, and toys are kept within reach. Taking it off at night undoes the positioning that holds the femoral head in the acetabulum. (MSK slides)", kw="further teaching", lp=True)

Q("m4", "mc",
  "The nurse taught the parents of a 6-week-old about the Pavlik harness. Which statement by a parent indicates the teaching was effective?",
  ["*“She wears it 23 hours a day, and I take it off only for her bath and to check her skin.”",
   ("“I'll take it off whenever she cries.”", "The harness stays on 23 hours a day; crying is not a reason to remove it.", None),
   ("“I'll put a thick blanket under the straps to protect her skin.”", "A THIN layer of clothes goes under the straps.", None),
   ("“I'll take it off at night so she sleeps better.”", "It is worn at night too: 23 hours a day.", None)],
  "The Pavlik harness is worn 23 hours a day, off only for skin assessment and bathing, with a thin layer of clothes under it. This is the twin of the “needs further teaching” question: the facts are the same, but here you pick the CORRECT statement. Read the key word before the choices. (MSK slides)", kw="effective", lp=True)

Q("m4", "sata",
  "A toddler is going home in a hip spica cast. Which instructions should the nurse include? Select all that apply.",
  ["*Tuck the diaper edges under the cast and change the diaper often",
   "*Use a plastic lining at the perineum to keep the cast dry",
   "*Change the child's position frequently",
   "*Use a car seat and stroller adapted for the cast",
   "*Offer fluids and nutritious food",
   ("Lift the child by the bar between the legs", "Never use the bar to pick the child up.", "uses the abduction bar as a handle")],
  "Hip spica cast care: change positions often; put the diaper over the perineum with the edges tucked under and change it frequently; use plastic lining to keep it dry; assist with toileting (urinal); plan for car seat and stroller safety; never use the bar to lift the child; and support nutrition and hydration. (MSK slides)")

Q("m4", "mc",
  "A nurse is supervising care of a toddler in a hip spica cast. Which action by the assistive personnel requires the nurse to intervene?",
  ["*Lifting the toddler by the bar between the legs of the cast",
   ("Tucking the diaper edges under the cast", "This is correct spica care.", None),
   ("Turning the toddler to a new position", "Frequent position changes are correct.", None),
   ("Placing toys within the toddler's reach", "Diversion with toys in reach is correct.", None)],
  "The abduction bar of a spica cast is not a handle; using it to lift the child can break the cast and shift the hips. Correct care includes tucking diaper edges, frequent repositioning, plastic lining to keep it dry, and diversional activities. (MSK slides)", kw="requires the nurse to intervene", lp=True)

Q("m4", "mc",
  "A 14-month-old with DDH is in Bryant's traction. Which nursing action is appropriate?",
  ["*Keep the traction on, releasing it only for up to 1 hour a day if permitted, and assess skin and neurovascular status",
   ("Remove the traction for 4 hours each afternoon", "Traction may be released only up to 1 hour a day, and only if permitted.", None),
   ("Keep toys away from the crib so the child stays still", "Diversional activities and toys within reach are part of traction care.", None),
   ("Check the skin only when the child cries", "Skin and neurovascular status are assessed routinely, not only with crying.", None)],
  "Traction care: maintain the traction (it may be released for 1 hour a day if permitted), assess skin and neurovascular status, and provide diversional activities. Bryant's (skin) traction is one DDH treatment, along with double diapering, the Pavlik harness, and surgery with a spica cast or braces. (MSK slides)")

Q("m4", "tf",
  "A parent asks how to feed an infant in a Pavlik harness. The infant should be fed in an upright position.",
  (True, "Pavlik harness teaching: feed the patient upright.", None),
  "Pavlik harness teaching includes wearing it 23 hours a day, a thin layer of clothes under the straps, feeding upright, and keeping toys within reach. (MSK slides)")

# ---- m5 Scoliosis ----
Q("m5", "mc",
  "A school nurse screens a 12-year-old girl. Which finding suggests scoliosis?",
  ["*Uneven shoulders and a rib hump",
   ("Severe back pain as the first symptom", "Scoliosis usually causes no pain initially.", "expects pain early in scoliosis"),
   ("Limited abduction of one hip", "That is a sign of hip dysplasia.", None),
   ("Bone pain and swelling at the distal femur", "That suggests osteosarcoma.", None)],
  "Scoliosis is a lateral S- or C-shaped curve of the spine, most common in girls during growth spurts. Signs are trunk asymmetry, uneven hips and shoulders, a rib hump, a prominent scapula and narrowed disc spaces, with no pain initially. Diagnosis is by exam and X-rays (MRI, CT or bone scan if needed). (MSK slides)")

Q("m5", "mc",
  "The parent of a 13-year-old just diagnosed with scoliosis asks whether her daughter will be in pain. Which response by the nurse is best?",
  ["*“Scoliosis usually does not cause pain at first.”",
   ("“Pain is usually the first sign of scoliosis.”", "The slides say there is no pain initially.", "expects pain early in scoliosis"),
   ("“If she has no pain, the curve is not real.”", "The curve exists without pain; absence of pain does not rule it out.", None),
   ("“Pain means she needs surgery right away.”", "Treatment depends on the severity of the curve, not on pain.", None)],
  "Scoliosis has no pain initially, which is why screening (asymmetry, rib hump) finds it rather than complaints. Pain management becomes part of care with bracing and after surgery. (MSK slides)", kw="just diagnosed")

Q("m5", "cloze",
  "A nurse is reviewing scoliosis treatment by severity. Match each situation to its treatment.",
  [("Mild curve", "Physical rehabilitation"),
   ("Moderate curve", "TLSO brace 23 hours a day"),
   ("Severe curve", "Spinal fusion with rods or wires"),
   ("Unstable spine", "Halo traction")],
  "Mild scoliosis is treated with physical rehabilitation, moderate with a TLSO brace 23 hours a day, and severe with spinal fusion using rods or wires; halo traction is used for an unstable spine. The goal of every treatment is to limit or stop progression of the curve. (MSK slides)",
  extras=[("Pavlik harness", "The Pavlik harness treats hip dysplasia in infants.", "mixes scoliosis with DDH")],
  rows={"Moderate curve": "A 13-year-old has a moderate scoliosis curve. Which treatment should the nurse prepare to teach about?"})

Q("m5", "mc",
  "A 14-year-old has worn a TLSO brace for 6 months. Which finding BEST shows the goal of treatment is being met?",
  ["*The curve has not progressed on the latest X-ray",
   ("The spine is now completely straight", "The goal is to limit or stop progression, not necessarily to straighten the spine.", "thinks bracing straightens the spine"),
   ("She wears the brace 12 hours a day", "Moderate scoliosis needs the brace 23 hours a day.", None),
   ("She has no back pain", "Scoliosis often has no pain at all, so pain does not measure success.", None)],
  "The goal of scoliosis treatment is to limit or stop progression of the curvature. A brace worn 23 hours a day holds the spine while the child grows, so a curve that has not progressed means treatment is working. (MSK slides)", kw="goal", lp=True)

Q("m5", "tf",
  "A school nurse plans scoliosis screening. Scoliosis is most common in girls during growth spurts.",
  (True, "Scoliosis is most common in girls during growth spurts.", None),
  "Scoliosis may be idiopathic, compensatory or acquired, and is most common in girls during growth spurts, which is when the school nurse screens. (MSK slides)")

Q("m5", "mc",
  "The nurse taught a 13-year-old how to care for her new scoliosis brace. Which statement indicates a need for further teaching?",
  ["*“I'll put lotion on my skin before I put the brace on so it won't rub.”",
   ("“I'll wear a thin white liner with no wrinkles under it.”", "This is correct brace care.", None),
   ("“I'll build up the time I wear it slowly.”", "This is correct: increase wearing time slowly.", None),
   ("“I'll check my skin for red spots.”", "This is correct: assess skin and circulation.", None)],
  "Brace care: comfort and mobility, increase wearing time slowly, skin and circulation assessment, a thin white liner with NO wrinkles, monitoring the brace for wear, and NO powders or lotions. Lotion under the brace softens skin and traps moisture where the brace presses. (MSK slides)", kw="further teaching", lp=True)

Q("m5", "tf",
  "A teen receives a new TLSO brace. She should wear it the full 23 hours a day starting on the very first day.",
  (False, "Wearing time is increased slowly; 23 hours a day is the goal, not the first day.", None),
  "Moderate scoliosis is treated with a TLSO brace 23 hours a day, but brace care says to increase the wearing time slowly so the skin adjusts. True version: the teen builds up wearing time gradually toward 23 hours a day. (MSK slides)", kw="very first day")

# ---- m6 Casts, braces and post-op care ----
Q("m6", "sata",
  "A child has just had a new cast applied. Which teaching should the nurse include? Select all that apply.",
  ["*The cast takes 24-48 hours to dry",
   "*Rough edges are petaled to protect the skin",
   "*Keep the cast clean and dry",
   "*Report signs that need a call to the provider",
   ("Check circulation once a day", "Neurovascular and skin checks are FREQUENT, not once a day.", None),
   ("Sprinkle powder inside the cast edges for itching", "Powders and lotions are not used under casts or braces.", None)],
  "Cast care: a 24-48 hour drying time, careful positioning and handling, monitoring drainage or bleeding, frequent neurovascular and skin assessment, petaling rough edges, keeping it clean and dry, managing itching, and teaching when to call the MD. (MSK slides)")

Q("m6", "mc",
  "A 14-year-old is 8 hours post-op from spinal fusion. Which finding requires immediate follow-up?",
  ["*New numbness in both feet with trouble moving the toes",
   ("Incisional pain of 4/10 after an analgesic", "Controlled post-op pain is expected.", None),
   ("A small amount of dry drainage on the dressing", "A small amount of drainage is expected; it is monitored.", None),
   ("A request for an ice pack", "Ice packs are part of post-op care.", None)],
  "After spinal fusion, care is the same as routine cast care plus more frequent neurovascular assessments, ice packs, pain management, activity restrictions and respiratory assessment. New numbness or weakness in the legs points to spinal cord or nerve compromise and needs immediate action. (MSK slides)", kw="immediate follow-up", lp=True)

Q("m6", "mc",
  "A 14-year-old is 8 hours post-op from spinal fusion. Which finding is expected?",
  ["*Incisional pain of 4/10 after an analgesic",
   ("New numbness in both feet", "New numbness is a neurovascular change that needs immediate follow-up.", None),
   ("Respiratory rate of 8/min", "A rate of 8 is respiratory depression; respiratory assessment is part of post-op care.", None),
   ("A dressing saturated with bright red blood", "Heavy bleeding is not expected; drainage is monitored.", None)],
  "This is the twin of the “requires immediate follow-up” question. Post-op pain controlled by analgesics is expected; neurovascular changes, slow breathing and heavy bleeding are not. Post-op care adds frequent NV checks, ice, pain management, activity restrictions and respiratory assessment. (MSK slides)", kw="expected", lp=True)

Q("m6", "mc",
  "A 2-year-old has been in a hip spica cast for 3 weeks and is bored and irritable. Which nursing plan best supports growth and development?",
  ["*Provide diversional activities with toys kept within reach",
   ("Keep stimulation low until the cast comes off", "Immobilized children need diversion and developmental support, not less stimulation.", None),
   ("Postpone play until the child can walk again", "Play continues with adaptations; development cannot wait.", None),
   ("Keep the child in one position so the cast is not disturbed", "Position changes are needed to prevent immobility problems.", None)],
  "Other considerations for children with musculoskeletal disorders are immobility concerns, position changes, hydration and nutrition, safety and adaptations, and growth and development. Diversional activities with toys within reach keep a cast or traction child developing while immobile. (MSK slides)")
