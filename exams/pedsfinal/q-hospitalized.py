HO = "Care of the Hospitalized Child"
S = "Care of the Hospitalized Child outline"

Q(HO, "Reactions to hospitalization", "Which age group is most at risk for a stressful hospital experience?",
  ["*Toddlers || The outline: toddlers are most at risk for a stressful experience; separation from parents is a major stressor.",
   "Infants under 6 months || Young infants have no awareness of illness.",
   "School-age children || Usually very cooperative with a better understanding of illness.",
   "Adolescents || They understand illness but worry about body image."],
  "Toddlers are most at risk: they notice routine changes but don't know why, fear separation, see pain as punishment.", S)

Q(HO, "Reactions to hospitalization", "A 3-year-old who was toilet trained starts wetting the bed during a hospital stay. How should the nurse explain this to the parents?",
  ["*Regression and bed-wetting are common responses to hospitalization. || Listed responses: regression, nightmares, bed-wetting; they can continue after discharge.",
   "The child is doing this on purpose to get attention. || Regression is a stress response, not deliberate.",
   "This means the child has a urinary tract infection. || Bed-wetting during hospitalization is an expected stress response.",
   "Behavior changes only happen with long hospital stays. || They can occur even with short stays."],
  "Responses: aggression, irritability, altered sleep, regression, nightmares, bed-wetting; even short stays; may persist after discharge.", S)

Q(HO, "Reactions to hospitalization", "A 2-year-old cries after a blood draw and says \"I was bad.\" What does the nurse understand?",
  ["*Toddlers often view pain as punishment. || The outline: toddlers view pain as punishment.",
   "The child is developing guilt typical of school-age children. || Toddlers are in autonomy vs shame and doubt.",
   "The child understands the cause of the illness. || Toddlers notice routine changes but not why.",
   "This is a sign of abuse. || It is an expected toddler belief."],
  "Toddler: pain = punishment. Tell children they did not cause the pain.", S + "; Concepts of Pediatric Nursing outline")

M(HO, "Strategies to improve the hospital experience", "Select the best nursing strategy for each hospitalized child.",
  ["Assign the same nurse each shift", "Bring a favorite blanket and keep routines", "Encourage schoolwork and knock before entering", "Provide written materials and tell them what to expect"],
  [("A 7-month-old with stranger anxiety", 0, "Infants: same caregiver for consistency; encourage parents to stay."),
   ("A 2-year-old having trouble at bedtime", 1, "Toddlers: toys from home, keep routines, offer choices."),
   ("A 9-year-old admitted for a week", 2, "School-age: projects/schoolwork, participation, privacy."),
   ("A 16-year-old newly diagnosed", 3, "Adolescents: tell what to expect, participation, written materials.")],
  "Infant: same nurse, parents stay. Toddler: routines, home objects. School-age: schoolwork, privacy. Teen: information, participation.", S)

Q(HO, "Strategies to improve the hospital experience", "A 4-year-old's parent must leave the hospital overnight. What should the nurse advise?",
  ["*Tell the child honestly before leaving rather than leaving after the child falls asleep. || The outline: if parents must leave, be honest with child; don't leave after asleep.",
   "Leave quietly after the child is asleep to avoid tears. || This damages trust.",
   "Tell the child you'll be right back even if you won't. || Be honest.",
   "Avoid saying goodbye at all. || Honesty is the guidance."],
  "Preschool: fears are the greatest stressor; keep rituals; if parents leave, be honest and don't leave after the child sleeps.", S)

Q(HO, "Strategies to improve the hospital experience", "A preschooler is scheduled for an IV start. Which actions should the nurse take? Select all that apply.",
  ["*Let the child handle the equipment and offer choices where possible. || Preschool strategies: offer choices, handle equipment.",
   "*Do the procedure in the treatment room, not the child's bed. || Use treatment room keeps the bed a safe place.",
   "*Gather all supplies first and do the procedure quickly. || Listed.",
   "Explain the procedure in detail the day before. || Explain on the child's level; preschoolers view intrusive procedures as threatening.",
   "*Praise and reward the child afterward. || After: comfort, praise, reward."],
  "Procedures: prepare on the child's level, have supplies ready, treatment room, be quick, comfort, then praise and reward.", S)

Q(HO, "Strategies to improve the hospital experience", "A 4-year-old with a new IV says, \"My insides will leak out.\" What is the best response?",
  ["*Reassure the child honestly and place an adhesive bandage over the site. || Young children have many fears; reassure, use adhesive bandages, be honest.",
   "Tell the child to stop being silly. || Dismisses a real fear.",
   "Explain the circulatory system in detail. || Too complex.",
   "Ignore the comment to avoid feeding the fear. || The nurse reassures."],
  "Toddler/preschool fears: insides leak out, tubes are permanent → reassure, bandages, honesty.", S)

Q(HO, "Strategies to improve the hospital experience", "Which statement about play in the hospital is accurate?",
  ["*Play is the work of children, though during the acute phase of illness children usually do not want to play. || Both are stated in the outline.",
   "Play should wait until after discharge. || Build play into care.",
   "Only the child life specialist should provide play. || Nurses build play into care and consult child life.",
   "Children always want to play, even when acutely ill. || Acutely ill children usually do not."],
  "Therapeutic play: security, therapeutic goals, expressing feelings; build it into care; consult child life.", S)

Q(HO, "Strategies to improve the hospital experience", "What are the functions of therapeutic play? Select all that apply.",
  ["*It helps the child feel more secure in a strange environment. || Listed function.",
   "*It provides a way to accomplish therapeutic goals. || Listed function.",
   "*It allows the child to express feelings. || Listed function.",
   "It replaces the need to prepare the child for procedures. || Preparation is still needed.",
   "It keeps the child busy so parents can leave. || Parents are encouraged to stay."],
  "Therapeutic play: security, therapeutic goals, expression of feelings.", S)

Q(HO, "Stressors & safety", "Which are common stressors for hospitalized children of all ages? Select all that apply.",
  ["*Separation from family or peers. || Listed stressor.",
   "*Loss of control, autonomy and privacy. || Listed stressor.",
   "*Painful or invasive procedures. || Listed stressor.",
   "*Fear of bodily injury and disfigurement. || Listed stressor.",
   "Too much time with parents. || Parental presence reduces distress."],
  "Stressors: separation, loss of control/privacy, painful procedures, fear of injury and disfigurement.", S)

Q(HO, "Stressors & safety", "A 15-year-old is anxious about a surgical scar. Which concern is most typical for this age?",
  ["*Body image || Adolescents perceive illness as it affects body image; appearance is very important.",
   "Fear that tubes are permanent || Young children's fear.",
   "Viewing pain as punishment || Toddlers' belief.",
   "Stranger anxiety || Begins around 6 months in infancy."],
  "Adolescents: body image, independence and privacy; be honest, give information, allow peer discussion.", S)

Q(HO, "Stressors & safety", "A code pink is called on the pediatric unit. What should the nurse do?",
  ["*Monitor an exit and stay on the unit until the all clear is announced. || Monitor every exit; do not leave your unit until all clear.",
   "Go to the lobby to help security. || Do not leave the unit.",
   "Continue normal care and ignore the code. || Staff monitor exits or search the unit.",
   "Lock yourself in a patient room. || Staff guard exits and search."],
  "Code pink: lock down, guard exits, search the unit, stay until all clear.", S)

Q(HO, "Stressors & safety", "During a code pink, a visitor carrying a large bag refuses to let the nurse look inside. What should the nurse do?",
  ["*Not force the search, try to stop the person while staying safe, and notify security with a description and direction. || The outline: do not force them, keep yourself safe, notify security immediately with a description.",
   "Grab the bag and search it. || Do not force them.",
   "Let the person leave because they said no. || Make every attempt to stop the person and notify security.",
   "Follow the person out of the building. || Stay on the unit and notify security."],
  "Suspicious person: ask to search; if refused don't force, stay safe, notify security with description and direction.", S)

Q(HO, "Stressors & safety", "Which behaviors fit the profile of a typical infant abductor? Select all that apply.",
  ["*A woman of childbearing age who appears pregnant. || Listed characteristic.",
   "*Someone who asks detailed questions about procedures and the unit layout. || Listed characteristic.",
   "*Someone who impersonates a nurse or other health care worker. || Listed characteristic.",
   "*Someone who says she lost a baby or cannot have one. || Listed characteristic.",
   "An older man who targets one specific infant in advance. || The typical abductor is a woman who seizes any opportunity."],
  "Abductor profile: woman of childbearing age, appears pregnant, impersonates staff, asks about layout, uses fire exits.", S)

Q(HO, "Stressors & safety", "A woman comes to the NICU and says she is the infant's grandmother. What should the nurse check before allowing her in?",
  ["*Her matching ID band and a picture ID. || The mother and one designated person get ID bands; bands and picture ID must be shown.",
   "That she knows the infant's name. || Not sufficient.",
   "That she is wearing scrubs. || Abductors often impersonate staff.",
   "Nothing; family can always visit. || Only band holders may visit."],
  "NICU: locked unit, mother + one designated band holder, check band and photo ID, check the infant's band every assessment.", S)

P(HO, ["Toddlers are most at risk for stress. Responses: aggression, regression, bed-wetting, nightmares (even short stays, can persist).",
       "Infant: same nurse, parents stay; stranger anxiety at 6 mo. Toddler: routines, home objects, choices; pain = punishment.",
       "Preschool: fears are greatest stressor; handle equipment; if parents leave, be honest, never after child is asleep.",
       "School-age: cooperative, schoolwork, knock, privacy. Adolescent: body image, information, written materials.",
       "Procedures: prepare at child's level, all supplies ready, treatment room, quick, comfort, praise/reward.",
       "Play is the work of children; acutely ill children usually don't want to play.",
       "Code pink: guard exits, search unit, stay until all clear. Don't force a bag search; notify security."])
