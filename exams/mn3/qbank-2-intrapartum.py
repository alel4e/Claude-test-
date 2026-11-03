# INTRAPARTUM CARE  (sources: Intrapartum notes, Intrapartum practice test, L&D worksheet, study guide, lecture summary)

# ---- i1 Onset of labor, premonitory signs, true vs false labor ----
Q("i1", "mc",
  "A client at 39 weeks reports contractions every 7-10 minutes that are irregular. After 2 hours of observation her cervix is unchanged. Which interpretation by the nurse is most accurate?",
  ["*False labor",
   ("True labor", "True labor brings cervical change; an unchanged cervix after 2 hours points to false labor.", "judges labor by contractions instead of the cervix"),
   ("Second stage of labor", "The second stage begins at full dilation, and this cervix has not changed.", None),
   ("Transition phase", "Transition is 8-10 cm with long, hard contractions; nothing here suggests it.", None)],
  "Cervical change is the key indicator of true labor. False labor is non-progressive, while true labor contractions get longer, harder and closer and change the cervix. Irregular contractions with an unchanged cervix after 2 hours are false labor. (Intrapartum practice test)")

Q("i1", "sata",
  "A client at 38 weeks asks how she will know labor is getting close. Which findings should the nurse describe as premonitory signs of labor? Select all that apply.",
  ["*Braxton-Hicks contractions",
   "*Lightening",
   "*Nesting",
   "*Loss of the mucus plug",
   ("Hyperreflexia with clonus", "Hyperreflexia with clonus is a sign of worsening preeclampsia (CNS irritability), not of approaching labor.", "confuses preeclampsia signs with labor signs"),
   "*Bloody show",
   "*Spontaneous rupture of membranes (SROM)"],
  "Premonitory signs of labor are Braxton-Hicks contractions, lightening, sleep changes, weight loss, nesting, loss of the mucus plug, GI symptoms (nausea, vomiting, diarrhea, indigestion), bloody show and SROM. They signal labor is near but do not prove true labor, which requires cervical change. (Intrapartum practice test)")

Q("i1", "mc",
  "A client at 40 weeks arrives saying, “I think I'm in labor.” Which finding best confirms true labor?",
  ["*Progressive cervical dilation and effacement",
   ("Contractions every 5 minutes", "Regular contractions alone do not prove true labor; the cervix must change.", "judges labor by contractions instead of the cervix"),
   ("Bloody show", "Bloody show is a premonitory sign; it means labor is near, not that it has begun.", "treats premonitory signs as labor"),
   ("Lightening", "Lightening is a premonitory sign that the fetus has dropped, not proof of labor.", "treats premonitory signs as labor")],
  "The key to true labor is cervical change: dilation and effacement, not just contractions. True labor contractions get longer, harder and closer, while false labor is non-progressive. Premonitory signs such as bloody show and lightening mean labor is approaching. (lecture summary)")

Q("i1", "cloze",
  "A client in early labor asks what makes the uterus contract. Match each factor to its effect on the uterus.",
  [("Oxytocin", "Stimulates contractions"),
   ("Progesterone", "Quiets the uterine muscle"),
   ("Prostaglandins", "Stimulates contractions"),
   ("Adrenalin", "Quiets the uterine muscle")],
  "Oxytocin, estrogen and prostaglandins stimulate contractions, while progesterone and adrenalin quiet the uterine muscle. Theories of labor onset are cervical pressure causing prostaglandin release and the placental theory of progesterone withdrawal. Adrenalin from fear and stress can slow labor, which is one reason fear is a nursing diagnosis. (Intrapartum notes)")

Q("i1", "tf",
  "A client asks why labor starts. The placental theory says labor begins when progesterone is withdrawn.",
  (True, "The placental theory is progesterone withdrawal; progesterone quiets the uterus, so its withdrawal allows contractions.", None),
  "Progesterone quiets the uterine muscle, so the placental theory proposes that withdrawal of progesterone lets labor begin. The other theory is that cervical pressure causes prostaglandin release, and prostaglandins stimulate contractions. (Intrapartum notes)")

# ---- i2 Stages and phases of labor ----
Q("i2", "mc",
  "A laboring client's cervical exam is 9 cm. Which phase of labor is the client most likely in?",
  ["*Transition",
   ("Latent", "The latent phase is 0-3 cm.", "mixes up the labor phases"),
   ("Active", "The active phase is 4-7 cm.", "mixes up the labor phases"),
   ("Fourth stage", "The fourth stage is the first 1-2 hours after birth (up to 4).", "mixes up stages and phases")],
  "Stage 1 runs from the first true contraction to 10 cm and 100% effacement, with a latent phase (0-3 cm), an active phase (4-7 cm) and transition (8-10 cm). At 9 cm the client is in transition, when unmedicated clients often say “I can't” and need intense support. Multiparas are set up for delivery now. (Intrapartum practice test)")

Q("i2", "cloze",
  "A nursing student asks the labor nurse to review the stages of labor. Match each stage to its definition.",
  [("Stage 1", "First true contraction to full dilation and 100% effacement"),
   ("Stage 2", "Full dilation to birth of the baby"),
   ("Stage 3", "Birth of the baby to delivery of the placenta"),
   ("Stage 4", "First 1-2 hours postpartum (up to 4)")],
  "Stage 1 is 0-10 cm and 100% effaced; Stage 2 is full dilation to birth; Stage 3 is birth of the baby to delivery of the placenta; Stage 4 is the first 1-2 hours postpartum (up to 4). Each stage has its own nursing diagnoses, from tissue perfusion in Stage 1 to hemorrhage risk in Stage 4. (Intrapartum notes)",
  extras=[("Onset of Braxton-Hicks contractions to lightening", "Braxton-Hicks and lightening are premonitory signs before labor, not a stage of labor.", None)],
  rows={"Stage 3": "A client has just given birth and the nurse is waiting for the placenta to deliver. Which stage of labor is this?",
        "Stage 4": "A client delivered her placenta 40 minutes ago and is in recovery with her newborn skin to skin. Which stage of labor is this?"})

Q("i2", "order",
  "A nulliparous client at term is admitted at 2 cm. Place the phases and stages she will move through in order.",
  ["Latent phase (0-3 cm)", "Active phase (4-7 cm)", "Transition (8-10 cm)", "Second stage: full dilation to birth", "Third stage: birth to delivery of the placenta", "Fourth stage: first 1-2 hours postpartum"],
  "Stage 1 runs from the first true contraction through the latent (0-3 cm), active (4-7 cm) and transition (8-10 cm) phases to full dilation and 100% effacement. Stage 2 is full dilation to birth, Stage 3 is birth to delivery of the placenta, and Stage 4 is the first 1-2 hours (up to 4) postpartum. (Intrapartum notes)")

Q("i2", "mc",
  "A client at 8 cm who planned an unmedicated birth cries, “I can't do this anymore, give me something!” Which nursing action is best?",
  ["*Acknowledge her feelings, breathe with her through the next contraction and keep eye contact to give her a focus",
   ("Leave the room so she can rest quietly between contractions", "Transition needs the nurse's presence and reassurance; she should not be left alone.", None),
   ("Have her start pushing with the next contraction", "She is not fully dilated; pushing starts in the second stage.", None),
   ("Tell her she is too far along for any pain relief", "This is not true and removes her choices; analgesia is offered if indicated and desired.", None)],
  "Transition is the time most clients having an unmedicated birth say “I can't” and ask for medication. Nursing care intensifies: emotional support with presence and reassurance, gentle but firm coaching, eye contact and a focus, breathing with her and squeezing her hand, and comfort measures; she may reject touch. This helps her meet her goal, while analgesia stays available if indicated and desired. (Intrapartum notes)")

Q("i2", "blanks",
  "During labor, gastric emptying time is {0}, so nausea and vomiting are common, and a {1} bladder causes discomfort and can impede labor.",
  [["*prolonged", ("shortened", "Gastric motility and absorption decrease in labor, so emptying is prolonged, not shortened.", None)],
   ["*full", ("empty", "An empty bladder is the goal; a full bladder causes discomfort and impedes labor.", None)]],
  "In labor, GI motility and absorption decrease and gastric emptying time is prolonged, so nausea and vomiting are common. The kidneys concentrate urine less, and a full bladder causes discomfort and impedes labor, so the nurse encourages voiding every 1-2 hours. Pressure of the presenting part on the urethra may require a catheter. (Intrapartum notes)")

Q("i2", "tf",
  "A client has just started pushing. Her contractions in the second stage may be less frequent (every 3-4 minutes, about 60 seconds long) before building again toward delivery.",
  (True, "Second-stage contractions may space out to every 3-4 minutes and then build again to delivery.", None),
  "In the second stage, contractions may be less frequent (every 3-4 minutes, about 60 seconds long), are not as sharp, and pushing “helps,” then they build again to delivery. The forces are contractions, the presenting part and the abdominal muscles bearing down. (Intrapartum notes)")

# ---- i3 Admission and patient advocacy ----
Q("i3", "mc",
  "A term G6P4 mom presents in active labor. Her cervical exam is 7/80/0. She states she wants a natural delivery, no IV placed, and asks that no one else check her cervix. What is the nurse's best response?",
  ["*“Yes ma'am, no problem, we're here for you and your needs. Are there any other requests or a birth plan you'd like us to be aware of?”",
   ("“Every laboring client has to have an IV, so we'll need to start one.”", "This overrides a reasonable request from a stable multipara; the nurse supports her birth plan.", "puts routine over the client's wishes"),
   ("“We need to check your cervix every hour to be safe.”", "SVEs are done only as necessary; routine hourly exams add infection risk.", "puts routine over the client's wishes"),
   ("“If you refuse care, you'll have to sign out against medical advice.”", "This is coercive; her requests are reasonable and can be honored.", None)],
  "A stable multipara has the right to her birth plan, and the nurse's role is to support her needs and ask about any other requests. Cervical exams are performed only as necessary, which also lowers infection risk. Respecting cultural values and the definition of the birth experience is part of intrapartum care. (L&D worksheet)", lp=True)

Q("i3", "mc",
  "A term G1P0 mom presents in active labor. Her exam is 6/60/-2. She states she just wants to lay in the bed and be left alone without moving. What is the nurse's best response?",
  ["*Teach her how walking and changing positions can help labor go faster and help her feel better",
   ("Agree and help her lie flat on her back so she can rest", "Lying supine causes supine hypotension and reduced placental perfusion, and immobility slows labor.", "forgets supine hypotension"),
   ("Tell her she must walk or the doctor will start Pitocin", "This is coercive; the nurse educates and lets her choose.", None),
   ("Insert a urinary catheter so she does not need to get up", "She can void every 1-2 hours; a catheter is only for when the presenting part blocks voiding.", None)],
  "The nurse educates the client on ambulation and movement, which can make labor go faster and help her feel better. Mobility and frequent position changes are part of first-stage care, and the supine position is discouraged because it compromises tissue perfusion. Education respects her choice while giving her the reason. (L&D worksheet)", lp=True)

Q("i3", "mc",
  "A G3P1 mom presents at 21 weeks with confirmed PROM. On speculum exam the OB sees the infant's feet in the vagina and the cervix is about 4 cm. During admission the mom asks what the team will do to save her baby. What is the nurse's best response?",
  ["*“I'm so very sorry. We aren't going to be able to save your baby; she is too little and her lungs haven't developed. She will probably be born soon, may be moving at birth, and you can hold her as long as you like. I'll be with you the whole time.”",
   ("“We'll do everything we can; the NICU team is on the way to save her.”", "This gives false hope; at 21 weeks the lungs are not developed and nothing can save her.", "gives false hope"),
   ("“Let's not talk about that right now. Try to rest.”", "This avoids her question when she needs honest information and support.", None),
   ("“Your doctor will explain everything after the delivery.”", "Deferring the answer leaves her without support now; the nurse answers honestly and stays with her.", None)],
  "At 21 weeks the baby is too small and the lungs are not developed, and with the feet through a 4 cm cervix she will be born soon. The best response is honest and compassionate: say the baby cannot be saved, explain she may be moving and alive at delivery, offer to let the mother hold her as long as she likes, and stay with her. Honesty prevents false hope and lets the family prepare. (L&D worksheet)", lp=True)

Q("i3", "mc",
  "A term G4P3 presents to OB triage alone; her exam is 7/90/0. Her husband is deployed, she has no support person, and she asks the nurse to stay with her until the baby comes. She wants an epidural and an IV immediately. The nurse's other patient is an induction still in latent phase and sleeping comfortably. What is the nurse's priority?",
  ["*Give report to the charge nurse, hand off the other patient, admit her and place the IV and draw blood right away; tell her she may not have time for the epidural, then set up the delivery table",
   ("Finish charting on the sleeping induction patient first, then admit her", "A multipara at 7/90/0 may deliver quickly; the stable latent-phase induction can be handed off.", "misjudges how fast a multipara can deliver"),
   ("Call anesthesia for the epidural before anything else", "IV access and labs come first, and she may not have time for an epidural.", None),
   ("Ask her to wait in triage until a support person can be found", "She needs admission now; the nurse can be her support.", None)],
  "A G4P3 at 7 cm and 90% effaced can deliver quickly, so she is the priority over a stable latent-phase induction. The nurse gives report to the charge nurse, relinquishes the other patient, admits her, places the IV and draws blood as soon as possible, tells her she may not have time for the epidural, and then puts a delivery table together. Staying with her also meets her need for support. (L&D worksheet)", lp=True)

Q("i3", "sata",
  "A client in active labor is being admitted to the labor unit. Which assessments should the nurse include in the admission assessment? Select all that apply.",
  ["*Vital signs",
   "*FHT / electronic fetal monitoring",
   "*CBC (H&H, WBC)",
   "*Type and screen",
   "*Urinalysis",
   ("Troponin level", "Troponin is a cardiac lab and is not part of the routine maternal admission assessment.", None),
   "*Leopold's maneuvers"],
  "The maternal admission assessment includes VS, FHT/EFM, contractions, ROM status and an SVE; STD and drug screens as needed; an abdominal exam with fundal height and Leopold's; labs (CBC with H&H and WBC, type and screen, UA); labor progress and meds; heart, lungs, DTRs and clonus; last PO intake; and psychological state and support systems. (Intrapartum practice test)")

Q("i3", "mc",
  "A client at 39 weeks is stable and progressing well in labor. The provider tells the nurse to prepare for an amniotomy “to speed things up.” Which action by the nurse is best?",
  ["*Question the order and advocate for the client, because she is stable with good labor progression",
   ("Prepare the amnihook and assist with the procedure", "A stable client with good progress has no medical indication for the procedure; the nurse questions it first.", "follows an unneeded order without question"),
   ("Tell the client she has no choice because the provider ordered it", "Clients have a say in their care; the nurse advocates for her.", None),
   ("Start oxytocin first so the amniotomy works better", "Oxytocin also needs a medical indication and is not ordered here.", None)],
  "Amniotomy is not necessary for a client who is not yet at 42 weeks and is stable with good labor progression. If the client is stable, the nurse questions the action and advocates for the client. Induction and augmentation methods, including AROM, require a medical indication, and opening the membranes adds infection and cord prolapse risk. (study guide)", lp=True)

Q("i3", "mc",
  "A client in active labor reports severe, constant back pain. Leopold's maneuvers suggest the fetal back is toward her spine. Which fetal position should the nurse suspect?",
  ["*Right occiput posterior (ROP)",
   ("Left occiput anterior (LOA)", "LOA is an anterior position; severe back pain in labor points to a posterior (OP or ROP) position.", "mixes up anterior and posterior positions"),
   ("Right occiput anterior (ROA)", "ROA is an anterior position; severe back pain points to a posterior position.", "mixes up anterior and posterior positions"),
   ("Occiput anterior (OA)", "OA is anterior; back labor is the classic sign of OP or ROP.", "mixes up anterior and posterior positions")],
  "A fetus in the OP or ROP position will likely give the mother severe back pain during labor, because the back of the fetal head presses against her spine. Comfort measures for an OP baby include back care, massage, counterpressure and side-lying positions. An OP position is also one of the malpositions that may need an assisted delivery. (study guide)", lp=True)

# ---- i4 First-stage nursing care ----
Q("i4", "mc",
  "A nurse is planning care for a client in the first stage of labor. Which nursing diagnosis should be the priority to support maternal and fetal oxygenation?",
  ["*Risk for ineffective tissue perfusion related to maternal position and vasoconstriction",
   ("Fatigue related to prolonged labor", "Fatigue matters, but oxygenation and perfusion come first.", "skips the ABC priority"),
   ("Fear related to the discomfort of labor", "Fear is psychosocial; perfusion is the physiologic priority.", "skips the ABC priority"),
   ("Ineffective coping related to the progress of labor", "Coping is psychosocial; perfusion is the physiologic priority.", "skips the ABC priority")],
  "Perfusion and oxygenation come first. Maternal position affects uteroplacental perfusion: lying supine compresses the vena cava and lowers blood flow to the placenta. Interventions are to discourage the supine position, use a hip wedge or left lateral recumbent position, assess BP between contractions, change position often and encourage relaxation. (Intrapartum practice test)")

Q("i4", "mc",
  "A laboring client becomes pale and dizzy while lying flat in bed. Which action should the nurse take first?",
  ["*Place her in a left lateral position (uterine displacement)",
   ("Place her in Trendelenburg", "Head-down with the client still supine keeps the uterus on the vena cava.", "treats it as plain hypotension"),
   ("Encourage her to push with the next contraction", "Pushing does not treat hypotension and she may not be fully dilated.", None),
   ("Decrease her IV fluids", "Fluids help correct hypotension; decreasing them makes it worse.", "reverses the fluid response")],
  "Left lateral positioning, or left uterine displacement, takes the uterus off the vena cava, prevents supine hypotension and improves perfusion. It is also the first step of intrauterine resuscitation, followed by increased IV fluids and oxygen. (Intrapartum practice test)")

Q("i4", "mc",
  "A client in labor reports her water just broke (SROM). Which nursing action is most appropriate to reduce her risk of infection?",
  ["*Monitor her temperature every 1-2 hours",
   ("Perform a sterile vaginal exam every hour to assess dilation", "Frequent SVEs raise infection risk; they are done only as necessary.", "adds exams that raise infection risk"),
   ("Encourage frequent vaginal cleansing with soap", "Perineal hygiene is kept up, but vaginal cleansing with soap is not part of care.", None),
   ("Wait to document the fluid's characteristics until after delivery", "The time and characteristics of the fluid are noted at ROM.", None)],
  "After ROM the nurse notes the time and characteristics of the fluid, monitors temperature every 1-2 hours, performs SVEs only as necessary, uses aseptic technique, keeps up perineal hygiene, watches the FHR for tachycardia and monitors labs. An open pathway to the uterus raises infection risk, and fever and fetal tachycardia are early signs. (Intrapartum practice test)")

Q("i4", "mc",
  "A laboring client is diaphoretic and hyperventilating. Which vital sign trend best supports a fluid volume deficit?",
  ["*Increased pulse with decreased BP",
   ("Decreased pulse with increased BP", "This pattern is the opposite of volume loss.", "reverses the shock pattern"),
   ("Increased temperature with a stable pulse and BP", "Temperature can rise with dehydration, but a rising pulse with falling BP is the volume-loss trend.", None),
   ("Decreased respirations with increased urine output", "These do not reflect volume deficit; output falls with dehydration.", None)],
  "Diaphoresis, hyperventilation and muscular activity cause fluid loss in labor. A rising pulse with falling BP is concerning for volume loss or shock. The nurse monitors I&O, voiding every 1-2 hours, PO or IV fluids, and VS every 30 minutes (every 60 in latent phase), watching for signs of bleeding. (Intrapartum practice test)")

Q("i4", "mc",
  "A laboring client is receiving IV fluids, including several boluses. Which assessment should the nurse emphasize to detect fluid volume overload?",
  ["*Lung sounds",
   ("Deep tendon reflexes", "DTRs are watched for preeclampsia and magnesium therapy, not for overload.", None),
   ("Lochia color", "Lochia is a postpartum assessment.", None),
   ("Cervical effacement", "Effacement measures labor progress, not fluid status.", None)],
  "IV hydration in labor brings a risk of fluid volume overload. The nurse keeps accurate I&O, particularly intake, records all IV fluids including boluses and medications, and listens to lung sounds for crackles from fluid backing into the lungs. (Intrapartum practice test)")

Q("i4", "sata",
  "A nurse is assessing how a client in active labor is coping with pain. Which behaviors are adaptive pain responses? Select all that apply.",
  ["*Rubbing or stroking",
   "*Hot or cold applications",
   "*Relaxation techniques",
   ("Thrashing", "Thrashing is a maladaptive pain response.", "confuses adaptive with maladaptive responses"),
   ("Screaming", "Screaming is a maladaptive pain response.", "confuses adaptive with maladaptive responses"),
   ("Hyperventilating", "Hyperventilating is maladaptive and can cause fluid loss.", "confuses adaptive with maladaptive responses")],
  "Labor pain comes from cervical stretch receptors, pressure on nerves, traction on pelvic structures and muscle hypoxia and ischemia. Adaptive responses are rubbing and stroking, hot or cold applications and relaxation techniques. Maladaptive responses are thrashing, screaming and hyperventilating, and fear and tension make pain worse. (Intrapartum practice test)")

Q("i4", "blanks",
  "A client in labor with an occiput posterior baby has severe back pain. The nurse offers {0} to the lower back and helps her into {1} positions.",
  [["*counterpressure", ("ice to the abdomen", "Cold to the abdomen does not relieve back labor; the listed back measures are back care, massage and counterpressure.", None)],
   ["*side-lying", ("supine", "Supine positioning compresses the vena cava and is discouraged in labor.", "forgets supine hypotension"), ("Trendelenburg", "Trendelenburg is not a comfort position for back labor.", None)]],
  "Physical comfort care in labor includes back care, massage and counterpressure, side-lying positions for an OP baby, effleurage, ice chips for mouth care, cool cloths or warm compresses, a bath or shower, and dorsiflexion for leg cramps. These are adaptive, nonpharmacologic measures. (Intrapartum notes)")

Q("i4", "mc",
  "A client in active labor has not voided in 3 hours and says she feels pressure and discomfort. Which action should the nurse take?",
  ["*Help her void now and encourage voiding every 1-2 hours",
   ("Wait until she feels a strong urge before helping her void", "The bladder can fill without a strong urge in labor; voiding is encouraged every 1-2 hours.", None),
   ("Restrict fluids so the bladder fills more slowly", "Hydration is needed in labor; restricting fluids risks volume deficit.", None),
   ("Recheck her bladder in 4 hours", "A full bladder impedes labor now; waiting 4 hours is too long.", None)],
  "Urinary retention in labor is related to labor progression, bedrest, position and reluctance to move. A full bladder causes discomfort and impedes labor, so the nurse monitors I&O and IV intake, encourages PO fluids and encourages bladder elimination every 1-2 hours. A catheter may be needed if the presenting part presses on the urethra. (Intrapartum notes)")

Q("i4", "tf",
  "A nursing student asks to check a laboring client's cervix. Students may perform sterile vaginal exams in labor as long as the membranes are intact.",
  (False, "SVEs are performed only as necessary and not by students, because each exam adds infection risk.", None),
  "Risk for infection in labor is related to SVEs, ROM and an open cervix. SVEs are performed only as necessary and not by students, with aseptic technique, good perineal hygiene, temperature checks every 1-2 hours after ROM and watching the FHR for tachycardia. True version: students do not perform SVEs, and exams are limited to those necessary. (Intrapartum notes)")

Q("i4", "mc",
  "A client in labor suddenly cries out with a painful cramp in her calf. Which comfort measure should the nurse use?",
  ["*Dorsiflex her foot",
   ("Point her toes (plantar flexion)", "Pointing the toes shortens the calf and can worsen a cramp; dorsiflexion is the listed measure.", "reverses the cramp maneuver"),
   ("Have her lie flat on her back with her legs extended", "Lying supine risks supine hypotension and does not relieve the cramp.", "forgets supine hypotension"),
   ("Keep the leg still and avoid touching it", "Dorsiflexion is the comfort measure for leg cramps.", None)],
  "Physical comfort care in labor includes back care, massage and counterpressure, side-lying positions for an OP baby, effleurage, ice chips, cool cloths or warm compresses, a bath or shower, and dorsiflexion for leg cramps. Dorsiflexion stretches the calf and relieves the cramp. (Intrapartum notes)")

# ---- i5 Danger signs in labor and intrauterine resuscitation ----
Q("i5", "sata",
  "A nurse is monitoring a client in active labor. Which findings are danger signs in labor that the nurse should act on? Select all that apply.",
  ["*Maternal pulse above 100 bpm",
   "*Contractions lasting longer than 70 seconds",
   "*Frank bleeding the size of a dinner plate in less than an hour",
   ("FHR consistently 145 bpm", "An FHR of 145 is within the normal range (110-160).", "misreads a normal FHR"),
   "*A change in the mother's level of consciousness",
   "*FHR consistently above 160 bpm"],
  "Danger signs in labor are maternal BP increased or decreased, maternal pulse over 100, a change in LOC, a large amount of frank bleeding (dinner-plate sized on chux in under an hour), contractions longer than 70 seconds, increasing apprehension or sense of doom, and a non-reassuring NST or Category II or III tracing with the FHR consistently above 160 or below 110. (Intrapartum practice test)")

Q("i5", "order",
  "A laboring client on oxytocin has a non-reassuring fetal heart rate tracing. Place the interventions for fetal distress in the correct order.",
  ["Turn the client to a left lateral position", "Increase IV fluids", "Give O₂ by face mask at 10 L/min", "Turn off the Pitocin", "Call the provider"],
  "Intrauterine fetal resuscitation goes in this order: left lateral position to get mom off her back and off the IVC for better blood and oxygen flow, increase IV fluids to correct hypotension, oxygen by face mask at 10 L/min, turn off Pitocin to correct uterine tachysystole, then call the provider so a plan is in place. (Intrapartum practice test)")

Q("i5", "mc",
  "A client on oxytocin has contractions every 1-2 minutes and a Category II tracing. What is the priority action among these choices?",
  ["*Stop the oxytocin infusion",
   ("Increase the oxytocin to speed delivery", "More oxytocin worsens tachysystole and fetal distress.", "speeds up the cause of distress"),
   ("Encourage pushing with each contraction", "Pushing does not treat tachysystole and she may not be fully dilated.", None),
   ("Place the client supine to reduce movement", "Supine positioning reduces placental perfusion and worsens distress.", "forgets supine hypotension")],
  "With tachysystole and a non-reassuring tracing, oxytocin is stopped; its short half-life of minutes means the stimulation reverses quickly. In the full intrauterine resuscitation sequence, left lateral positioning, increased IV fluids and oxygen come before turning off the Pitocin, but none of those is offered here, so stopping the infusion is the best of these choices. (Intrapartum practice test)")

Q("i5", "mc",
  "A nurse is caring for four clients in active labor. Which finding requires immediate follow-up?",
  ["*Maternal pulse 112 bpm with increasing apprehension",
   ("FHR baseline 140 bpm with accelerations", "A baseline of 140 with accelerations is reassuring.", "misreads a normal FHR"),
   ("Contractions every 3 minutes lasting 60 seconds", "This is an expected active-labor pattern; contractions over 70 seconds are the danger sign.", None),
   ("BP 118/72 taken between contractions", "This is a normal BP, correctly measured between contractions.", None)],
  "A maternal pulse over 100 and increasing apprehension or a sense of doom are both danger signs in labor and can signal bleeding or shock. The other findings are normal: an FHR between 110 and 160 with accelerations, contractions under 70 seconds, and a normal BP checked between contractions. (Intrapartum notes)")

Q("i5", "tf",
  "During labor, a fetal heart rate that stays consistently above 160 or below 110 bpm is a danger sign.",
  (True, "A non-reassuring tracing with an FHR consistently above 160 or below 110 is listed as a danger sign in labor.", "misreads FHR limits"),
  "The normal FHR range is 110-160 bpm. A non-reassuring NST or a Category II or III tracing, with the FHR consistently above 160 or below 110, is a danger sign in labor and calls for intrauterine resuscitation. Fetal tachycardia can also be an early sign of infection after ROM. (Intrapartum notes)")

Q("i5", "fill",
  "During intrauterine resuscitation for a non-reassuring tracing, the nurse applies oxygen by face mask at _____.",
  ["*10 L/min",
   ("2 L/min", "Two L/min is far below the face-mask flow used for fetal resuscitation.", None),
   ("8 L/min", "Eight L/min by mask is the rate listed for DIC care, not intrauterine resuscitation.", "mixes up the oxygen rates")],
  "Intrauterine resuscitation, in order: left lateral position, increase IV fluids, O₂ by face mask at 10 L/min, turn off Pitocin, call the provider. Maternal oxygen raises the oxygen available to cross the placenta to the fetus. (Intrapartum notes)")

# ---- i6 Second to fourth stage and postpartum ----
Q("i6", "sata",
  "A multiparous client in labor says, “My baby's coming!” Which findings suggest full dilation? Select all that apply.",
  ["*An urge to push",
   "*Perineal or rectal bulging",
   "*Bloody show with diaphoresis",
   ("Contractions stop completely", "Second-stage contractions may space out, but they do not stop.", None),
   "*The vaginal introitus opens and caput is visible",
   "*A burning or stretching sensation in the perineum"],
  "Signs of full dilation are bloody show, nausea, vomiting and diaphoresis, perineal or rectal bulging with passing stool or urine, an uncontrollable urge to push, an opening vaginal introitus with molding and caput visible, and a burning or stretching sensation in the perineum. Contractions may become less frequent but do not stop. (Intrapartum practice test)")

Q("i6", "mc",
  "A nurse is coaching a client through the second stage of labor. Which nursing diagnosis is specific to this stage?",
  ["*Decreased cardiac output related to expulsive efforts",
   ("Deficient knowledge related to induction", "This belongs to planning an induction, not the second stage.", None),
   ("Risk for hypothermia related to environmental exposure", "Hypothermia risk is a newborn concern after birth.", None),
   ("Risk for postpartum hemorrhage related to uterine atony", "Hemorrhage is the major risk of the fourth stage.", "mixes up the stages")],
  "Second-stage diagnoses are impaired urinary elimination (pressure of the presenting part, epidural), decreased cardiac output related to expulsive efforts, ineffective coping with second-stage work, acute pain, and risk for infection. Bearing down raises intrathoracic pressure and lowers venous return, which is why maternal BP is checked every 5-15 minutes. (Intrapartum practice test)")

Q("i6", "sata",
  "The baby was born 5 minutes ago and the nurse is watching for the placenta to separate. Which signs indicate separation? Select all that apply.",
  ["*The uterus rises and becomes globular with firm contractions",
   "*A sudden gush of blood",
   "*The cord lengthens about 2-3 inches",
   ("The uterus becomes soft and boggy", "A boggy uterus means atony and bleeding risk, not separation.", None),
   ("The cord shortens and retracts", "The cord lengthens as the placenta separates.", None)],
  "Signs of placental separation in the third stage are a rising, globular uterus with firm contractions, a sudden gush of blood, and the cord lengthening about 2-3 inches. The placenta delivers spontaneously with contractions by the Duncan or Schultze mechanism, or the OB removes it manually if it is retained. (Intrapartum notes)")

Q("i6", "mc",
  "A client is in the fourth stage of labor after an uncomplicated vaginal birth. Which risk should the nurse's assessments focus on?",
  ["*Hemorrhage",
   ("Hypothermia", "Shaking and chills are common in recovery, but hemorrhage is the major risk.", None),
   ("Hyperglycemia", "Glucose is not the major fourth-stage risk.", None),
   ("Shoulder dystocia", "Shoulder dystocia happens during the birth, not in recovery.", None)],
  "Hemorrhage is the major risk in the fourth stage, even in a normal client. The nurse assesses every 15 minutes for at least 1 hour: fundus firm and midline at or below the umbilicus, lochia rubra with only occasional small clots, pulse and BP, temperature, and recovery from anesthesia. (Intrapartum practice test)")

Q("i6", "fill",
  "After an uncomplicated vaginal birth, the nurse assesses the mother's fundus, lochia and vital signs _____ for at least the first hour.",
  ["*every 15 minutes",
   ("every 30 minutes", "Every 30 minutes is the active-labor vital sign interval.", "uses the labor VS interval"),
   ("every hour", "Hourly is the latent-phase vital sign interval; recovery needs closer checks.", "uses the labor VS interval"),
   ("every 4 hours", "Every 4 hours is the labor temperature interval before ROM.", "uses the labor VS interval")],
  "Because hemorrhage is the major fourth-stage risk, the mother is assessed every 15 minutes for at least 1 hour: fundus firm and midline at or below the umbilicus, lochia rubra with occasional small clots, pulse and BP, and temperature. The baby's TPR, color and respiratory effort are also checked every 15 minutes during the golden hour. (Intrapartum notes)")

Q("i6", "mc",
  "A client delivered vaginally 30 minutes ago. Which estimated blood loss should the nurse recognize as concerning and report?",
  ["*1,000 mL",
   ("400 mL", "This is below the 1,000 mL level the study guide sets as concerning.", None),
   ("200 mL", "This is well below the concerning level.", None),
   ("100 mL", "This is well below the concerning level.", None)],
  "Blood loss during delivery becomes concerning at 1,000 mL or greater. The nurse helps establish the EBL after delivery and weighs pads (1 g = 1 mL) when bleeding is heavy. A dinner-plate amount of frank bleeding in under an hour is a danger sign. (study guide)", lp=True)

Q("i6", "mc",
  "Mom delivered 2 hours ago after a 39-hour induction and has been breastfeeding most of that time. Her fundus was deviated and boggy, so the nurse helped her to the bathroom; she voided, became diaphoretic and pale, said she was going to vomit, and passed out. Back in bed she is conscious but shaky: P 75, R 26, BP 115/68, T 100.1. What should the nurse do now?",
  ["*Give her juice, crackers and peanut butter, and make sure she gets a meal soon",
   ("Start a fluid bolus with Pitocin and call a postpartum hemorrhage", "Her pulse and BP are normal; the picture fits low blood sugar after a long fast, not blood loss.", "assumes every faint is hemorrhage"),
   ("Place her in Trendelenburg and call a rapid response", "Her vital signs are stable apart from her respirations; she needs food.", None),
   ("Insert a Foley catheter because her bladder displaced the fundus", "She just voided; the shakiness and fainting point to low blood sugar.", None)],
  "Many assume a postpartum hemorrhage, but her vital signs are normal except the respiratory rate. Besides blood loss, low blood sugar can cause these symptoms and tachypnea: laboring clients are not fed, she labored 39 hours and has been breastfeeding. The nurse gives juice, crackers and peanut butter and makes sure she gets a meal soon; a blood sugar check is optional unless she is a confirmed diabetic. (L&D worksheet)", lp=True)

Q("i6", "mc",
  "A G1P1 mom is 3 hours postpartum. The nurse helps her up for the first void and into the shower. The dad is holding the baby but seems nervous and unsure what to do. What is the nurse's best therapeutic response?",
  ["*“Dad, let me help you put the baby skin to skin! It will help the baby recognize you and get used to you, just like he did with mom.”",
   ("“I can take the baby to the nursery so you can rest.”", "Separating them misses the chance to start dad's bonding.", None),
   ("“Just hold him until mom is out of the shower.”", "This does not address dad's uncertainty or teach him anything.", None),
   ("“Don't worry, most dads feel nervous at first.”", "Reassurance alone does not give him a way to bond with the baby.", None)],
  "The nurse invites dad to do skin to skin and then assists and instructs him, knowing it starts a bonding response. Dads are encouraged to do skin to skin after the first hour or when mom needs a break. Bonding is gradual, continual and reciprocal, and the nurse observes and encourages it. (L&D worksheet)", lp=True)

Q("i6", "mc",
  "A G3P2 mom 1 hour postpartum says she felt something come out of her vagina and feels faint. Her uterus is boggy, her pad is saturated, and she has passed a clot the size of a baseball. What is the nurse's first action?",
  ["*Massage the fundus",
   ("Call the provider before touching the uterus", "Fundal massage is started at once; the provider is called right after.", None),
   ("Give a tocolytic to relax the uterus", "Tocolytics relax uterine muscle, which would worsen atony; she needs uterine stimulants such as Pitocin or Methergine.", "calls a uterine stimulant a tocolytic"),
   ("Walk her to the bathroom to void first", "She is faint and bleeding heavily; walking her is unsafe and delays massage.", None)],
  "A boggy uterus with heavy bleeding and a large clot means possible postpartum hemorrhage from atony. The nurse massages the fundus, places a clean pad and saves all pads for weighing, gets IV access with a fluid bolus containing Pitocin, calls the MD to report a possible PPH and the need for uterine medications such as Methergine, Cytotec and/or Pitocin, and calls the charge nurse for help. Note: the source worksheet calls Methergine a “tocolytic” and doses Pitocin in mg; Methergine is an ergot uterine stimulant (oxytocic), and Pitocin is dosed in units (10-20 units after delivery). (L&D worksheet)", lp=True)

Q("i6", "order",
  "A mom 1 hour postpartum has a boggy uterus, a saturated pad and a baseball-sized clot. Place the nurse's actions in order.",
  ["Massage the fundus", "Place a clean pad and keep every pad for weighing", "Start IV access with a fluid bolus containing Pitocin", "Call the provider to report a possible PPH and the need for uterine medications", "Call the charge nurse for another nurse to assist and keep the family informed"],
  "Fundal massage comes first because it contracts the uterus and slows bleeding at the source. Saving pads lets the team weigh the loss (1 g = 1 mL). IV access with a Pitocin bolus treats atony, the provider is called for further uterine medications (Methergine, Cytotec, Pitocin), and the charge nurse brings help. (L&D worksheet)", lp=True)

# ---- i7 Immediate newborn care and Apgar ----
Q("i7", "mc",
  "A newborn has just been delivered onto the mother's abdomen. Which action best supports newborn priorities in the first 15-30 seconds?",
  ["*Dry and stimulate the newborn, assess respirations, and suction or give O₂ only if needed",
   ("Weigh the infant and measure length", "Measurements come later during the brief assessment, not in the first seconds.", "skips the airway priority"),
   ("Apply ID bands and the security tag", "Identification is done later, skin to skin or at the warmer.", "skips the airway priority"),
   ("Give vitamin K and erythromycin", "Medications are not the first-seconds priority.", "skips the airway priority")],
  "The goals of immediate newborn care are respirations and thermoregulation. In the first 15-30 seconds the nurse dries by rubbing vigorously, stimulates, checks respirations, suctions as needed (keeping it minimal) and gives O₂ as needed, all while the infant is skin to skin. (Intrapartum practice test)")

Q("i7", "order",
  "A term newborn has just been placed skin to skin with the mother. Place the nurse's actions for the first 15-30 seconds in order.",
  ["Dry the newborn, rubbing vigorously", "Stimulate", "Check respirations", "Suction only if needed (keep it minimal)", "Give O₂ only if needed"],
  "Nursing interventions in the first 15-30 seconds, in order: dry by rubbing vigorously, stimulate, check respirations, suction as needed (kept to a minimum), and O₂ as needed. Drying both stimulates breathing and prevents heat loss, which serves both goals: respirations and thermoregulation. (Intrapartum notes)")

Q("i7", "mc",
  "A newborn has secretions and needs bulb suctioning. Which technique should the nurse use?",
  ["*Suction the mouth first, then the nose",
   ("Suction the nose first, then the mouth", "Suctioning the nose first can trigger laryngospasm, low oxygen and bradycardia.", "reverses the suction order"),
   ("Suction deeply and repeatedly to clear all fluid", "Suctioning is kept to a minimum.", None),
   ("Suction before drying the newborn", "Drying and stimulation come first; suction only as needed.", None)],
  "Suctioning is kept to a minimum, but if needed the nurse bulb-suctions the mouth first, then the nose. Suctioning the nose first can make the newborn gasp and inhale mouth secretions, and can cause laryngospasm, decreased O₂ and bradycardia. (Intrapartum notes)")

Q("i7", "blanks",
  "At 1 minute a newborn is blue, HR 98, with slow respiratory effort, no cry and some flexion of the extremities. At 5 minutes the newborn has a strong cry, HR 132, is very flexed and has acrocyanosis. The 1-minute Apgar is {0} and the 5-minute Apgar is {1}.",
  [["*3", ("4", "Four counts the HR of 98 as 2; only a rate above 100 scores 2.", "miscounts the heart rate score"), ("5", "Five gives points for color and reflex; blue scores 0 and no cry scores 0 for reflex irritability.", None)],
   ["*9", ("10", "Ten needs a completely pink baby; acrocyanosis scores 1.", "counts acrocyanosis as pink"), ("8", "Eight undercounts; strong cry earns 2 for respirations and 2 for reflex, very flexed earns 2 for tone, and HR 132 earns 2.", None)]],
  "Apgar scores five signs 0-2: heart rate (absent 0, below 100 1, above 100 2), respiratory effort (absent 0, slow or irregular 1, good crying 2), muscle tone (flaccid 0, some flexion 1, active motion 2), reflex irritability (none 0, grimace 1, vigorous cry 2) and color (pale or blue 0, acrocyanosis 1, completely pink 2). At 1 minute: color 0, HR 1, respirations 1, reflex 0, tone 1 = 3. At 5 minutes: 2+2+2+2+1 = 9. (L&D worksheet)", lp=True)

Q("i7", "mc",
  "At 1 minute a newborn has acrocyanosis, HR 178, a strong cry and vigorous movement. What is the 1-minute Apgar score?",
  ["*9",
   ("10", "Ten needs a completely pink baby; acrocyanosis scores 1.", "counts acrocyanosis as pink"),
   ("8", "Eight undercounts: HR over 100, strong cry for respirations and reflex, and active motion each score 2.", None),
   ("7", "Seven undercounts; only color loses a point.", None),
   ("6", "Six would mean several signs scoring low; only color is less than 2.", None)],
  "HR 178 scores 2 (above 100), a strong cry scores 2 for respiratory effort and 2 for reflex irritability, vigorous movement scores 2 for tone, and acrocyanosis scores 1 for color: 9. At 5 minutes this newborn is pink, HR 130, strong cry, rooting, flexed, respirations 38, which scores 10. A score of 7-10 is good. (L&D worksheet)", lp=True)

Q("i7", "mc",
  "A newborn's Apgar is 1 at 1 minute and 3 at 5 minutes: blue, HR 101, flaccid, with a weak cry, grunting and intercostal retractions. What should the nurse plan?",
  ["*Keep reassessing the Apgar at 5-minute intervals, up to 20 minutes",
   ("Stop scoring, because Apgars are only done at 1 and 5 minutes", "When a score is below 7 the Apgar is repeated, not stopped.", None),
   ("Score again at 1 hour of life", "One hour is far too long for a newborn scoring 3.", None),
   ("Give routine care, because a score of 3 is in the fair range", "Zero to 3 is poor; 4-6 is fair.", "misplaces the Apgar ranges")],
  "The Apgar is done at 1 and 5 minutes, and again at 10 minutes if either is below 7. For this newborn, who scores 1 and then 3 (poor), the worksheet says to keep assessing at 5-minute intervals up to 20 minutes. Scores of 0-3 are poor, 4-6 fair and 7-10 good. (L&D worksheet)", lp=True)

Q("i7", "cloze",
  "A nurse is scoring a newborn's 1-minute Apgar. Match each finding to the points it earns.",
  [("Heart rate 90 bpm", "1"), ("Acrocyanosis", "1"), ("Good, strong crying (respiratory effort)", "2"), ("Flaccid muscle tone", "0")],
  "Each Apgar sign earns 0-2 points. Heart rate below 100 scores 1 and above 100 scores 2; acrocyanosis scores 1 for color; good crying scores 2 for respiratory effort; flaccid tone scores 0. Scores of 0-3 are poor, 4-6 fair and 7-10 good. (Intrapartum notes)",
  rows={"Heart rate 90 bpm": "A newborn's heart rate at 1 minute is 90 bpm. How many Apgar points does the nurse give for heart rate?",
        "Acrocyanosis": "At 1 minute a newborn's body is pink but the hands and feet are blue. How many Apgar points does the nurse give for color?"})

Q("i7", "tf",
  "A newborn's 5-minute Apgar is 6. This score is in the good range.",
  (False, "Six is in the fair range (4-6); 7-10 is good, and a score below 7 means the Apgar is repeated at 10 minutes.", "misplaces the Apgar ranges"),
  "Apgar evaluation: 0-3 poor, 4-6 fair, 7-10 good. Because the score is below 7, the nurse repeats the Apgar at 10 minutes and supports respirations and warmth. True version: a 5-minute Apgar of 6 is fair. (Intrapartum notes)")

Q("i7", "tf",
  "After birth, placing the newborn on the right side promotes closure of the foramen ovale.",
  (True, "Right-side positioning promotes closure of the foramen ovale.", None),
  "Positioning after birth: the right side promotes closure of the foramen ovale, and belly-to-belly placement on the mother initiates rooting. Skin to skin with a warm blanket over both also supports thermoregulation. (Intrapartum notes)")

# ---- i8 Labor pain relief and epidural ----
Q("i8", "sata",
  "A client has just received an epidural for labor. Which common side effects or concerns should the nurse monitor for? Select all that apply.",
  ["*Hypotension",
   "*Urinary retention",
   ("Increased urge to push", "The epidural DEcreases the urge to push, which may lead to vacuum or low forceps delivery or laboring down.", "reverses the epidural's effect on pushing"),
   "*Platelet count (platelets may drop)",
   ("Hypertension", "The epidural causes hypotension, not hypertension.", "reverses the epidural's effect on BP")],
  "Epidural side effects are hypotension, urinary retention, a decreased urge to push (which may lead to vacuum or low forceps delivery, or laboring down), and a possible drop in platelets, so the nurse checks the platelet count on the CBC. Hypotension comes from the block's effect on perfusion, which is why left uterine displacement and an IV bolus are given. (Intrapartum practice test)")

Q("i8", "mc",
  "A client is about to receive an epidural for labor. Which nursing action is most important to prevent complications?",
  ["*Left uterine displacement and an IV bolus per protocol",
   ("Keep the client supine to limit movement", "Supine positioning worsens hypotension; the uterus is displaced to the left.", "forgets supine hypotension"),
   ("Turn off the EFM during placement", "EFM and the oximeter stay on during the procedure.", None),
   ("Offer a full meal to prevent nausea", "A meal does not prevent epidural complications; GI emptying is slowed in labor.", None)],
  "Epidural nursing care is left uterine displacement, an IV bolus, the oximeter and EFM on during the procedure, help with positioning and explanation, BP every 2 minutes for 7 or more readings per protocol, and O₂ and a vasopressor as needed. These steps prevent and catch hypotension, the main side effect. (Intrapartum practice test)")

Q("i8", "mc",
  "A client's BP drops to 86/50 after her epidural is placed. Which medication, left at the bedside by anesthesia, should the nurse expect to give?",
  ["*Ephedrine sulfate",
   ("Nalbuphine (Nubain)", "Nubain is a narcotic analgesic for pain, not a vasopressor.", None),
   ("Promethazine (Phenergan)", "Phenergan is an antiemetic used for nausea from narcotics.", None),
   ("Diphenhydramine (Benadryl)", "Benadryl is an antihistamine used for itching from the epidural.", None)],
  "Ephedrine sulfate is a vasopressor that increases BP and corrects hypotension caused by the epidural's effects on perfusion. Anesthesia leaves it at the bedside, and it is at the nurse's discretion to give it or call anesthesia back. (Intrapartum practice test)")

Q("i8", "cloze",
  "A labor nurse is reviewing medications used during labor. Match each medication to its class.",
  [("Promethazine (Phenergan)", "Antiemetic"), ("Butorphanol (Stadol)", "Narcotic analgesic"), ("Diphenhydramine (Benadryl)", "Antihistamine"), ("Ephedrine sulfate", "Vasopressor")],
  "Promethazine (Phenergan) is an antiemetic that relieves narcotic side effects such as nausea and is often used with Stadol for sedation. Butorphanol (Stadol), nalbuphine (Nubain) and fentanyl are narcotic analgesics. Diphenhydramine (Benadryl) is an antihistamine that controls epidural itching. Ephedrine is a vasopressor that corrects epidural hypotension. (Intrapartum notes)",
  extras=[("Anticonvulsant", "Anticonvulsant is the class of magnesium sulfate in preeclampsia, not of these labor drugs.", None)],
  rows={"Ephedrine sulfate": "A client's BP falls after her epidural and the nurse gives ephedrine sulfate. Which drug class is ephedrine?",
        "Promethazine (Phenergan)": "A client who received Stadol is nauseated and the nurse gives promethazine (Phenergan). Which drug class is Phenergan?"})

Q("i8", "mc",
  "A client received butorphanol (Stadol) for labor pain and delivered 45 minutes later. The newborn has slow, shallow respirations. Which medication should the nurse anticipate for the newborn?",
  ["*Naloxone (Narcan)",
   ("Ephedrine sulfate", "Ephedrine raises maternal BP after an epidural; it does not reverse a narcotic.", None),
   ("Calcium gluconate", "Calcium gluconate is the antidote for magnesium sulfate.", "mixes up the antidotes"),
   ("Promethazine (Phenergan)", "Phenergan is an antiemetic; it adds sedation rather than reversing it.", None)],
  "Timing of narcotic analgesics in labor is crucial: a narcotic given shortly before delivery can affect the fetal heart rate, variability and behavior, and depress the newborn. Narcan is the reversal agent anticipated for narcotic effects on the newborn. (Intrapartum notes)")

Q("i8", "tf",
  "Before a client receives an epidural, the nurse checks her platelet count on the CBC.",
  (True, "Platelets may drop with an epidural, so the platelet count is checked from the CBC report.", None),
  "Epidural side effects include hypotension, urinary retention, a decreased urge to push, and a possible drop in platelets, so the nurse obtains the platelet count from the CBC report. Low platelets raise bleeding risk at the epidural site. (Intrapartum notes)")

Q("i8", "blanks",
  "A client has a labor epidural. The nurse watches for {0}, urinary {1}, and a {2} urge to push.",
  [["*hypotension", ("hypertension", "The epidural lowers BP; hypotension is the main side effect.", "reverses the epidural's effect on BP")],
   ["*retention", ("incontinence", "Incontinence is a long-term complication of forceps delivery; the epidural causes retention.", None)],
   ["*decreased", ("increased", "The urge to push is decreased, which may lead to a vacuum or forceps delivery or laboring down.", "reverses the epidural's effect on pushing")]],
  "Epidural side effects are hypotension, urinary retention, a decreased urge to push (vacuum or low forceps, or laboring down), and possibly lower platelets. Nursing care includes left uterine displacement, an IV bolus, the oximeter and EFM on, BP every 2 minutes for 7 or more readings, and O₂ or a vasopressor as needed. (Intrapartum notes)")

# ---- i9 Induction and cervical ripening ----
Q("i9", "mc",
  "The nurse is reviewing the induction schedule. Which client has a medically indicated induction?",
  ["*A client whose pregnancy is beyond 41.6 weeks",
   ("A client at 39 weeks who requests induction for convenience", "Convenience is not a medical indication; ACOG requires one.", "accepts elective reasons for induction"),
   ("A client at 38 weeks with mild back pain", "Mild back pain is a normal third-trimester discomfort, not an indication.", None),
   ("A client who wants to deliver before a family vacation", "This is elective, not medical.", "accepts elective reasons for induction")],
  "ACOG recommendations require a medical indication for induction. Indications include DM/GDM, preeclampsia or eclampsia, PROM/PPROM, chorioamnionitis, post-term pregnancy past 41.6 weeks, oligohydramnios, IUFD, IUGR, alloimmunization, a non-reassuring NST or low BPP, and maternal factors such as cholestasis, CHTN or a previous late-term stillbirth. (Intrapartum practice test)")

Q("i9", "sata",
  "Following an amniotomy, the nurse would implement which important nursing actions? Select all that apply.",
  ["*Place a clean pad under the patient",
   "*Listen to the fetal heart tones",
   "*Observe the color and amount of the amniotic fluid",
   ("Position the patient in lithotomy position for imminent delivery", "Amniotomy does not mean delivery is imminent.", None),
   ("Take vital signs every 4 hours to monitor for infection", "After ROM, temperature is checked every 1-2 hours, not every 4.", "uses too long a temperature interval after ROM")],
  "After an amniotomy the nurse places a clean pad, listens to FHTs (the cord can prolapse when the membranes open) and observes the color and amount of the fluid. The time and characteristics of the fluid are documented, and temperature is monitored every 1-2 hours after ROM because the open membranes raise infection risk. (Intrapartum notes)")

Q("i9", "tf",
  "Patients attempting a VBAC are good candidates for prostaglandins for cervical ripening.",
  (False, "A client with a prior cesarean has a uterine scar at risk of rupture with strong stimulation; uterine stimulation (Pitocin) is avoided in VBAC.", "forgets VBAC rupture risk"),
  "Uterine rupture risk is related to uterine hyperstimulation and to previous surgical or cesarean sites, and Pitocin is avoided in VBAC clients. Prostaglandins are uterine stimulants capable of producing contractions at any stage of pregnancy, so a VBAC client is not a good candidate for prostaglandin ripening. True version: VBAC clients are not good candidates for prostaglandin cervical ripening. (Intrapartum notes)")

Q("i9", "sata",
  "A charge nurse is reviewing scheduled inductions. Which conditions are medical indications for induction? Select all that apply.",
  ["*Gestational diabetes",
   "*Preeclampsia",
   "*Premature rupture of membranes",
   "*Chorioamnionitis",
   "*Oligohydramnios",
   "*Intrauterine fetal demise",
   ("Maternal request at 39 weeks", "A request is not a medical indication.", "accepts elective reasons for induction"),
   ("A provider's schedule", "Scheduling convenience is not a medical indication.", "accepts elective reasons for induction")],
  "Induction indications should be medical only: DM/GDM, preeclampsia or eclampsia, PROM/PPROM, chorioamnionitis, post-term past 41.6 weeks, oligohydramnios, IUFD, IUGR, alloimmunization, a non-reassuring NST or low BPP, and maternal factors such as cholestasis, CHTN or a previous late-term stillbirth. (Intrapartum notes)")

Q("i9", "blanks",
  "Before induction, the nurse reviews the {0} score for cervical readiness. If dinoprostone (Cervidil) is ordered, the vaginal insert releases medication at {1} mg/hr over 12 hours.",
  [["*Bishop", ("Apgar", "The Apgar scores the newborn after birth.", None), ("biophysical profile", "The BPP scores fetal well-being, not the cervix.", None)],
   ["*0.3", ("10", "Ten mg is the total the Cervidil insert contains, not the hourly release rate.", "confuses the total dose with the rate"), ("3", "Three mg/hr is ten times the listed release rate.", None)]],
  "The Bishop score is a prelabor evaluation of cervical readiness: dilation, effacement, station, cervical consistency and position. Cervical ripening is done at term (or late preterm with a medical indication); Cervidil (dinoprostone) is a prostaglandin vaginal insert that releases 10 mg at 0.3 mg/hr over 12 hours. (Intrapartum notes)")

Q("i9", "mc",
  "A client at 41 weeks is having cervical ripening with misoprostol (Cytotec). Which statement about this drug should the nurse reinforce?",
  ["*It is a synthetic prostaglandin given as 25 mcg tablets about every 4 hours for ripening",
   ("It is given IV by pump like oxytocin", "Cytotec is given orally, vaginally, rectally, sublingually or buccally, not IV.", "mixes up Cytotec with Pitocin"),
   ("It may be used for ripening before term without a medical indication", "Cervical ripening must be at term, or late preterm with a medical indication.", None),
   ("It is an ergot derivative used only after delivery", "That describes Methergine; Cytotec is a prostaglandin.", "mixes up Cytotec with Methergine")],
  "Misoprostol (Cytotec) is a synthetic PGE1 analogue given orally, vaginally, rectally, sublingually or buccally; for ripening it is 25 mcg tablets every 4 hours, and the oral route is effective with less tachysystole. Larger doses are used for IUFD, abortion and controlling PPH. Cervical ripening must be at term or late preterm with a medical indication. (Intrapartum notes)")

Q("i9", "tf",
  "A healthy client at 39 weeks asks to be induced so her mother can be in town for the birth. This request meets ACOG's requirement for an induction.",
  (False, "ACOG recommendations require a medical indication; a family's travel plans are not one.", "accepts elective reasons for induction"),
  "Induction is the artificial initiation of labor and augmentation is artificial stimulation to enhance progress; ACOG recommendations require a medical indication. Inductions also need more vigilant nursing (VS every 15-30 minutes, continuous EFM) and bring a harder labor. True version: an induction for convenience does not meet ACOG's requirement. (Intrapartum notes)")

Q("i9", "mc",
  "A client is being induced with oxytocin. Which monitoring plan should the nurse follow?",
  ["*Vital signs every 15-30 minutes with continuous EFM of the FHR and contractions",
   ("Intermittent auscultation every 2 hours", "Inductions need continuous EFM of FHT and contractions.", None),
   ("Vital signs every 4 hours", "Induced clients need VS every 15-30 minutes.", None),
   ("EFM only once she reaches active labor", "Monitoring is continuous from the start of the induction.", None)],
  "Inductions call for more vigilant nursing: VS every 15-30 minutes, continuous EFM of FHT and contractions, teaching about relaxation and what to expect, emotional support, and anticipating a harder labor. Oxytocin can cause hyperstimulation and fetal distress, so contractions and the FHR are watched continuously. (Intrapartum notes)")

# ---- i10 Oxytocin and other oxytocics ----
Q("i10", "mc",
  "A preceptor is reviewing oxytocin (Pitocin) safety with a new nurse. Which statement by the new nurse requires correction?",
  ["*“Pitocin is infused through the primary IV line.”",
   ("“Pitocin is IV only and must run on an electronic pump.”", "This is correct: Pitocin is IV only on an electronic pump.", None),
   ("“Pitocin is given as a secondary line at the Y-site closest to the patient.”", "This is correct: it piggybacks into the Y-site port closest to the patient.", None),
   ("“Pitocin is titrated gradually to establish a contraction pattern.”", "This is correct: it starts at 2 milliunits/min and increases 1-2 milliunits/min every 30 minutes.", None)],
  "Per policy, Pitocin is IV only using an electronic pump, set up as 30 units in 500 mL piggybacked at the Y-site port closest to the patient, with LR as the primary infusion. It is not infused through the primary line, so it can be stopped at once while the primary line keeps running for fluids. It starts at 2 milliunits/min and increases by 1-2 milliunits/min every 30 minutes to a maximum of 20 milliunits/min before consulting the MD. (Intrapartum practice test)")

Q("i10", "tf",
  "Pitocin is infused through the primary IV line.",
  (False, "Pitocin runs as a secondary line via the Y-site closest to the patient; the primary infusion is LR.", "thinks Pitocin is the primary line"),
  "Oxytocin is IV only on an electronic pump: 30 units in 500 mL via the Y-site port closest to the patient, with LR as the primary infusion. Running it secondary means it can be stopped at once if hyperstimulation occurs, while the primary line stays open. True version: Pitocin is infused as a secondary line. (Intrapartum notes)")

Q("i10", "mc",
  "An induction is ordered: oxytocin 30 units in 500 mL LR, start at 2 milliunits/min. At what rate in mL/hr should the nurse set the pump?",
  ["*2 mL/hr",
   ("120 mL/hr", "120 is the milliunits per hour; it was never divided by the 60 milliunits/mL concentration.", None),
   ("20 mL/hr", "Twenty mL/hr would deliver 20 milliunits/min, the maximum dose.", None),
   ("0.03 mL/hr", "This divides 2 by 60 without converting minutes to hours.", None)],
  "Set up the units first: 30 units = 30,000 milliunits in 500 mL = 60 milliunits/mL. The dose is 2 milliunits/min x 60 min = 120 milliunits/hr. Then 120 milliunits/hr divided by 60 milliunits/mL = 2 mL/hr. With this standard bag, milliunits/min equals mL/hr. (Intrapartum notes)",
  num={"answer": 2, "unit": "mL/hr", "setup": "30 units = 30,000 milliunits / 500 mL = 60 milliunits/mL. 2 milliunits/min x 60 = 120 milliunits/hr. 120 / 60 = 2 mL/hr.",
       "accept": {"2.0": "Right number, but write 2: a trailing zero can be misread as 20."},
       "wrong": {"120": "120 is milliunits per hour; divide by the 60 milliunits/mL concentration.", "0.033": "This divides 2 by 60 without converting minutes to hours (x 60).", "20": "20 mL/hr would give 20 milliunits/min, the maximum dose.", "30": "30 is the units in the bag, not the rate."}})

Q("i10", "mc",
  "An oxytocin induction (30 units in 500 mL) was started at 2 milliunits/min and increased by 2 milliunits/min every 30 minutes. After 2 hours of increases, at what rate in mL/hr is the pump running?",
  ["*10 mL/hr",
   ("8 mL/hr", "Eight counts only 3 increases; 2 hours at every 30 minutes is 4 increases.", None),
   ("6 mL/hr", "Six counts only 2 increases.", None),
   ("20 mL/hr", "Twenty is the maximum dose, which is not reached here.", None)],
  "Two hours at one increase every 30 minutes is 4 increases of 2 milliunits/min: 2 + (4 x 2) = 10 milliunits/min. The bag is 30,000 milliunits/500 mL = 60 milliunits/mL, so 10 milliunits/min x 60 = 600 milliunits/hr, divided by 60 = 10 mL/hr. The maximum is 20 milliunits/min before the MD is consulted. (Intrapartum notes)",
  num={"answer": 10, "unit": "mL/hr", "setup": "Increases in 2 hours at every 30 min = 4. Dose = 2 + 4 x 2 = 10 milliunits/min. Bag = 60 milliunits/mL. 10 x 60 = 600 milliunits/hr; 600 / 60 = 10 mL/hr.",
       "wrong": {"8": "8 counts only 3 increases; 2 hours at every 30 minutes is 4.", "6": "6 counts only 2 increases.", "600": "600 is milliunits per hour; divide by 60 milliunits/mL.", "20": "20 is the maximum dose, not reached here."}})

Q("i10", "sata",
  "A client is receiving an oxytocin infusion for induction. Which findings should the nurse monitor for as side effects? Select all that apply.",
  ["*Edema",
   "*Frequent, painful contractions",
   "*Fetal distress from contractions that are too forceful or too frequent",
   ("Absent deep tendon reflexes", "Absent DTRs are a sign of magnesium toxicity, not oxytocin.", "mixes up oxytocin and magnesium effects"),
   ("Respirations below 12/min", "Respiratory depression below 12/min is a magnesium toxicity sign.", "mixes up oxytocin and magnesium effects"),
   ("Contractions becoming less frequent", "Oxytocin increases both the frequency and force of contractions.", None)],
  "Oxytocin increases both the frequency and force of contractions. Side effects include an increased chance of edema and frequent, painful contractions. If contractions are too forceful or too frequent (hyperstimulation), the fetus goes into distress and the infusion is stopped; its short half-life reverses the effect quickly. (study guide)", lp=True)

Q("i10", "mc",
  "A client is still bleeding 20 minutes after delivery despite Pitocin. Her BP is 158/104. Which medication order should the nurse question?",
  ["*Methylergonovine (Methergine)",
   ("Continue the Pitocin infusion", "Pitocin is the first-line oxytocic after delivery and is safe with high BP.", None),
   ("Misoprostol (Cytotec)", "Cytotec is one of the listed options when bleeding continues.", None),
   ("Carboprost (Hemabate)", "Hemabate is one of the listed options when bleeding continues.", None)],
  "After the placenta delivers, Pitocin 10-20 units is given in IV fluid or IM (up to 40 units total). If bleeding continues, Methergine, Hemabate or Cytotec may be added, but Methergine is NOT given if the BP is elevated (Pitocin only). Ergot derivatives produce powerful contractions and are used only to control postpartum bleeding. (Intrapartum notes)")

Q("i10", "tf",
  "A client on oxytocin develops contractions that are too frequent. Because oxytocin has a short half-life, stopping the infusion reverses the uterine stimulation quickly.",
  (True, "Oxytocin's half-life is minutes, so stopping the infusion reverses stimulation rapidly.", None),
  "If uterine contractions are too forceful or too frequent with oxytocin, fetal distress follows and the infusion is stopped. Oxytocin has a short half-life (minutes), so reversal of the uterine stimulation is rapid. This is why it runs on a pump through a secondary line that can be shut off at once. (Intrapartum notes)")

Q("i10", "cloze",
  "A labor nurse is reviewing oxytocic drugs. Match each drug to its description.",
  [("Methylergonovine (Methergine)", "Ergot derivative used only to control postpartum bleeding"),
   ("Dinoprostone (Cervidil)", "Prostaglandin vaginal insert for cervical ripening"),
   ("Pitocin", "Synthetic oxytocin given IV by pump to induce or augment labor")],
  "Ergot derivatives such as Methergine produce powerful uterine contractions too strong for a fetus, so they are used only for postpartum bleeding. Prostaglandins such as Cervidil and Cytotec stimulate contractions at any stage and are used for cervical ripening. Pitocin is synthetic oxytocin, given IV by pump to begin or augment labor and to prevent or control PPH. (Intrapartum notes)",
  extras=[("Tocolytic that relaxes the uterus", "None of these relax the uterus; tocolytics stop contractions, while all three of these stimulate them.", "calls a uterine stimulant a tocolytic")])

Q("i10", "fill",
  "After the placenta delivers, the nurse prepares Pitocin _____ in IV fluid or IM to prevent postpartum hemorrhage.",
  ["*10-20 units",
   ("2 milliunits/min", "Two milliunits/min is the starting rate for an induction, not the postpartum dose.", "mixes up induction and postpartum dosing"),
   ("20 mg", "Pitocin is dosed in units, not mg.", "doses Pitocin in mg")],
  "Oxytocics are given after the placenta delivers to contract the uterus and prevent hemorrhage. Pitocin is 10-20 units in IV fluid or IM, up to 40 units total. If bleeding continues, Methergine (not if BP is elevated), Hemabate or Cytotec may follow. (Intrapartum notes)")

# ---- i11 Assisted delivery, lacerations, cesarean birth ----
Q("i11", "mc",
  "A provider is considering a forceps or vacuum-assisted birth. Which finding is a contraindication?",
  ["*The fetus is not engaged in the pelvis",
   ("Maternal exhaustion", "Maternal exhaustion is an indication for assisted delivery.", "reverses indications and contraindications"),
   ("Prolonged second stage", "A prolonged second stage is an indication.", "reverses indications and contraindications"),
   ("Occiput posterior position", "Malposition such as vertex OP is a fetal indication.", "reverses indications and contraindications")],
  "Forceps and vacuum are NEVER used if the fetus is not engaged in the pelvis or if CPD is suspected. Maternal indications are exhaustion, anesthesia impeding pushing and a prolonged second stage; fetal indications are second-stage distress, failure to descend and malpresentation or malposition such as vertex OP. (Intrapartum practice test)")

Q("i11", "tf",
  "Forceps can be used on a patient who is suspected to have CPD.",
  (False, "Forceps and vacuum are never used when CPD is suspected or the fetus is not engaged.", "reverses indications and contraindications"),
  "Assisted delivery is never used if the presenting part is not engaged in the pelvis or if cephalopelvic disproportion is suspected; pulling a head through a pelvis it cannot fit risks maternal lacerations, uterine rupture and fetal skull fracture or intracranial hemorrhage. CPD is an indication for cesarean birth instead. True version: forceps cannot be used when CPD is suspected. (Intrapartum notes)")

Q("i11", "cloze",
  "A nurse is reviewing a client's delivery note to plan perineal care. Match each laceration degree to how deep it extends.",
  [("First degree", "Perineal skin and vaginal mucosa"),
   ("Second degree", "Underlying fascia and muscle"),
   ("Third degree", "Anal sphincter"),
   ("Fourth degree", "Into the rectal mucosa (rectum)")],
  "A laceration is tearing of tissue. First degree involves the perineal skin and vaginal mucosa; second degree extends to the underlying fascia and muscle; third degree reaches the anal sphincter; fourth degree goes into the rectal mucosa. An abrasion or tear of first degree or less is often not sutured. (Intrapartum notes)",
  extras=[("Urethra and clitoris only", "Urethral and clitoral tears are periurethral lacerations, not a perineal degree.", None)],
  rows={"Third degree": "A client's delivery note documents a laceration that extends to the anal sphincter. Which degree should the nurse expect it to be called?",
        "Second degree": "A client's laceration extends through the perineal skin into the underlying fascia and muscle. Which degree is it?"})

Q("i11", "mc",
  "A client is scheduled for a cesarean birth tomorrow morning. When is the optimum time to teach her turning, coughing, deep breathing and incentive spirometer use?",
  ["*Before surgery, during her preoperative preparation",
   ("In the recovery room right after surgery", "She is recovering from anesthesia and in pain; skills are learned best before surgery.", "teaches after the need begins"),
   ("On the first postoperative day once her pain is controlled", "By then she already needs the skill; teaching beforehand lets her use it from the start.", "teaches after the need begins"),
   ("At discharge", "The skill is needed right after surgery, not at home.", "teaches after the need begins")],
  "Teach the use of the incentive spirometer, along with turning, coughing and deep breathing, before the cesarean. Postoperative care includes pain control, splinting and TCDB, and a client who has learned the skill before surgery can use it right away while she is in pain and drowsy. Preoperative preparation covers physical, emotional and legal care. (lecture summary)")

Q("i11", "sata",
  "A nurse is reviewing the indications for cesarean birth. Which client findings are indications? Select all that apply.",
  ["*Cephalopelvic disproportion",
   "*A previous cesarean (repeat)",
   "*Breech presentation",
   "*Fetal distress",
   "*Active herpes simplex virus (HSV)",
   ("A reactive NST", "A reactive NST is reassuring, not an indication for surgery.", None),
   ("Twins who are both vertex", "Vaginal delivery is possible when both twins are vertex.", None)],
  "Indications for cesarean birth are dystocia, CPD, a previous cesarean (repeat), breech or malpresentation, fetal distress, and HSV and HPV. The labor nurse can help prevent dystocia, and so reduce the cesarean risk, with mobility, position changes, hydration and an empty bladder. (Intrapartum notes)")

Q("i11", "mc",
  "A provider is applying forceps for a second-stage delivery. Which nursing action is appropriate?",
  ["*Keep the client's legs forward and relaxed, reduce tension on the perineum and coach pushing during contractions",
   ("Coach her to push hard between contractions", "Pushing is encouraged during contractions, not between them.", None),
   ("Hold her legs tightly and force them into the supports", "Legs are supported without forcing, kept forward and relaxed.", None),
   ("Stop talking to her so the provider can concentrate", "Communication is essential: communicate, communicate, communicate.", None)],
  "Nursing during forceps use: legs forward and relaxed, decrease tension on the perineum, encourage pushing during contractions, and communicate constantly. Maternal complications include pain, lacerations, uterine rupture and bladder or rectal trauma, and newborn complications include facial marks, cephalhematoma, facial nerve damage and skull fracture. (Intrapartum notes)")

Q("i11", "mc",
  "A newborn was delivered with a vacuum extractor. Which finding should the nurse recognize as a known complication of this delivery?",
  ["*Cephalhematoma",
   ("Macrosomia", "Macrosomia is a risk of a diabetic pregnancy, not a vacuum complication.", None),
   ("Acrocyanosis", "Acrocyanosis is normal newborn color that scores 1 on the Apgar.", None),
   ("Twin-to-twin transfusion", "Twin-to-twin transfusion comes from a shared placenta in monozygotic twins.", None)],
  "The vacuum extractor (Mighty-Vac or KIWI) has the same mechanism and indications as forceps. Newborn complications are scalp bruising and cephalhematoma. Forceps can also cause facial marks, facial nerve damage, cord compression, skull fracture and intracranial hemorrhage. (Intrapartum notes)")
