# HYPOTHYROIDISM, HYPERTHYROIDISM, HYPO- and HYPERPARATHYROIDISM  (sources: Thyroid & Parathyroid slides, Jeopardy review, slide practice questions)

# ---- y1 Hypothyroidism: causes, manifestations, diagnostics ----
Q("y1", "mc",
  "The nurse recognizes that which patient is at greatest risk for hypothyroidism?",
  ["*A 35-year-old female",
   ("A 19-year-old male", "Hypothyroidism is most common in women aged 30-60.", None),
   ("A 45-year-old male", "Women are affected more than men.", None),
   ("An 80-year-old female", "The peak range is 30-60 years.", None)],
  "Hypothyroidism is most common in women between the ages of 30 and 60. The thyroid does not produce enough hormone, so metabolism slows, which explains every manifestation from fatigue to weight gain. (slide practice question)", kw="greatest risk", lp=True)

Q("y1", "mc",
  "The nurse correlates which clinical manifestation to the pathophysiology of hypothyroidism?",
  ["*Cold intolerance",
   ("Weight loss", "Hypothyroidism causes weight GAIN despite anorexia.", "reverses hypo and hyper signs"),
   ("Insomnia", "Hypothyroidism causes sleepiness and fatigue.", "reverses hypo and hyper signs"),
   ("Diarrhea", "Constipation occurs from slowed peristalsis; diarrhea is hyperthyroidism.", "reverses hypo and hyper signs")],
  "Hypothyroid manifestations come from a decreased metabolic rate: cold intolerance, weight gain despite anorexia, sleepiness and fatigue, and constipation from slowed peristalsis. Each distractor is a hyperthyroid sign. (slide practice question)", kw="hypothyroidism", lp=True)

Q("y1", "sata",
  "A nurse is assessing a 48-year-old client with untreated hypothyroidism. Which findings should the nurse expect? Select all that apply.",
  ["*Bradycardia",
   "*Weight gain despite a decreased appetite",
   "*Dry skin and brittle hair and nails",
   "*Constipation",
   "*Heavy menstrual flow",
   "*Elevated cholesterol and triglycerides",
   ("Heat intolerance with diaphoresis", "Heat intolerance is hyperthyroidism; hypothyroidism causes cold intolerance.", "reverses hypo and hyper signs")],
  "Hypothyroidism manifestations: lethargy and fatigue, weight gain despite decreased appetite, cold intolerance, bradycardia, myxedema (nonpitting edema), constipation and abdominal distention, dry skin with brittle hair and nails, elevated cholesterol and triglycerides, reduced medication clearance with drug toxicity, decreased libido and heavy menses. (Jeopardy review)", lp=True)

Q("y1", "mc",
  "A client's labs show low T3 and T4 with an elevated TSH. Which type of hypothyroidism does this indicate?",
  ["*Primary hypothyroidism",
   ("Secondary hypothyroidism", "In secondary hypothyroidism the pituitary does not release enough TSH, so TSH is low.", "mixes up primary and secondary"),
   ("Tertiary hypothyroidism", "In tertiary hypothyroidism the hypothalamus releases too little TRH, so TSH is low.", "mixes up primary and secondary"),
   ("Primary hyperthyroidism", "Hyperthyroidism has HIGH T3 and T4.", None)],
  "Primary hypothyroidism (95%) is a problem in the thyroid itself: it cannot secrete T3 and T4, so the pituitary keeps pushing out TSH, which rises. Secondary is the pituitary not releasing enough TSH, and tertiary is the hypothalamus not releasing enough TRH; in both, TSH is low. (Jeopardy review)", kw="elevated TSH", lp=True)

Q("y1", "mc",
  "A 42-year-old woman is diagnosed with hypothyroidism. What is the MOST common cause?",
  ["*Hashimoto's thyroiditis",
   ("Graves' disease", "Graves' disease is the most common cause of HYPERthyroidism.", "reverses hypo and hyper causes"),
   ("Excess dietary iodine", "Iodine DEFICIENCY is a cause; it is rare in the US.", None),
   ("A pituitary adenoma making excess TSH", "Excess TSH causes secondary HYPERthyroidism.", None)],
  "Hashimoto's thyroiditis, an autoimmune disease in which antibodies destroy thyroid tissue and replace it with fibrous tissue, is the most common cause of hypothyroidism. Other causes are thyroid surgery, radioactive iodine therapy for hyperthyroidism, iodine and tyrosine deficiency (rare in the US), pituitary or hypothalamus damage, congenital disorders and thyroid cancer. (Jeopardy review)", kw="MOST common", lp=True)

Q("y1", "mc",
  "On palpation a client's thyroid is thought to be enlarged. Which assessment should the nurse perform to validate this finding?",
  ["*Auscultate the thyroid for bruits",
   ("Percuss the thyroid for dullness", "The thyroid is inspected, palpated, then auscultated for bruits.", None),
   ("Test for Chvostek's sign", "Chvostek's sign tests for hypocalcemia.", None),
   ("Check the pupils for dilation", "Pupils do not assess the thyroid.", None)],
  "The thyroid is normally not visible or palpable. It is inspected (visible tissue, contour, symmetry), palpated (size, shape, symmetry, tenderness, nodules), and, if enlarged, auscultated for bruits, which may be heard in hyperthyroidism. (Jeopardy review)", kw="validate", lp=True)

Q("y1", "mc",
  "A client asks what a goiter is. Which response by the nurse is accurate?",
  ["*“An enlargement of all or part of the thyroid gland, often caused by excess TSH stimulating it.”",
   ("“A bulging of the eyes from Graves' disease.”", "That is exophthalmos.", None),
   ("“A nonpitting swelling of the skin in hypothyroidism.”", "That is myxedema.", None),
   ("“A tumor of the parathyroid glands.”", "A parathyroid adenoma causes hyperparathyroidism.", None)],
  "A goiter is an enlargement of all or part of the thyroid from excess TSH. Worldwide the #1 cause is low iodine (not in the US, thanks to iodized salt); in primary hypothyroidism TSH rises because the thyroid is not working, and in secondary or tertiary hyperthyroidism the pituitary or hypothalamus over-releases. Goitrogens such as lithium, phenytoin and rifampin can also cause one. (Jeopardy review)", lp=True)

Q("y1", "tf",
  "A client on lithium asks about thyroid effects. Lithium, phenytoin and rifampin are goitrogens that can stimulate thyroid enlargement.",
  (True, "Lithium, phenytoin and rifampin are listed goitrogens.", None),
  "Goitrogens such as lithium, phenytoin and rifampin stimulate gland function and can cause a goiter, so thyroid levels should be monitored in clients who take them. (Thyroid & Parathyroid slides)")

# ---- y2 Levothyroxine and nursing management of hypothyroidism ----
Q("y2", "mc",
  "The nurse is teaching a client who was just prescribed levothyroxine. Which instruction is correct?",
  ["*Take it in the morning on an empty stomach with a full glass of water, at the same time every day",
   ("Take it at bedtime with a snack", "It is taken in the morning; it raises metabolism and could disrupt sleep.", None),
   ("Stop it once you feel better", "Levothyroxine is a lifelong medication.", "stops lifelong replacement"),
   ("Increase the dose yourself if you feel tired", "The client must not titrate the dose on their own.", None)],
  "Levothyroxine replaces thyroid hormone (T4). It is taken in the morning on an empty stomach with a full glass of water, at the same time every day, for life. TSH, T3 and T4 are checked at intervals, and the client must not adjust the dose on their own. (Jeopardy review)", lp=True)

Q("y2", "mc",
  "A client with hypothyroidism has been taking levothyroxine for 2 months. Which finding requires the nurse to notify the provider?",
  ["*New chest pain and shortness of breath",
   ("Weight gain has stopped", "This is expected as metabolism normalizes.", None),
   ("Energy level has improved", "This is the expected outcome.", None),
   ("TSH is moving toward normal", "This shows the medication is working.", None)],
  "Levothyroxine is used with caution in clients with a cardiac history because it stresses the heart by raising the metabolic rate. The nurse teaches the client to report any chest pain, shortness of breath or swelling; elevated cholesterol in hypothyroidism already raises cardiovascular risk. (Jeopardy review)", kw="notify the provider", lp=True)

Q("y2", "mc",
  "A client with hypothyroidism is scheduled for a colonoscopy with sedation. Which action by the nurse is MOST important?",
  ["*Make sure the provider knows about the hypothyroidism before sedatives or narcotics are given",
   ("Give double the usual sedative dose for comfort", "Sedatives accumulate in hypothyroidism; doses may need to be LOWER.", "gives normal or high sedation in hypothyroidism"),
   ("Hold all thyroid labs for the procedure", "Labs are not the issue; medication metabolism is.", None),
   ("Keep the client cold to slow metabolism", "Clients with hypothyroidism are already cold-intolerant.", None)],
  "Hypothyroidism slows the metabolism of medications, so sedatives, hypnotics and narcotics can accumulate. Clients must tell all providers about their hypothyroidism, because doses may need to be decreased and the interval between doses increased. (Jeopardy review)", kw="MOST important", lp=True)

Q("y2", "mc",
  "A client with hypothyroidism is cold and asks for more blankets. Which action is best?",
  ["*Provide warm blankets, but avoid warming the client too quickly",
   ("Apply a heating pad at the highest setting", "Rapid warming can cause vasodilation and hypotension.", None),
   ("Keep the room cool to raise metabolism", "Cold intolerance needs warmth, gently.", None),
   ("Give an extra dose of levothyroxine", "The client must not change the dose on their own; warmth is the intervention.", None)],
  "Decreased metabolism means less energy production and cold intolerance, so the nurse provides warming blankets as needed. Warming too quickly can cause vasodilation and hypotension. Other care includes turning for skin integrity (myxedema), preventing constipation and giving narcotics and sedatives with caution. (Thyroid & Parathyroid slides)", kw="cold")

Q("y2", "tf",
  "A client asks how long levothyroxine is needed. Levothyroxine is usually taken for the rest of the client's life.",
  (True, "Levothyroxine is a lifelong regimen.", "stops lifelong replacement"),
  "Thyroid hormone replacement is lifelong, taken at the same time every day in the morning. The client also learns the signs of hypothyroidism (dose too low) and hyperthyroidism (dose too high). (Jeopardy review)")

Q("y2", "tf",
  "A client with hypothyroidism is admitted with pneumonia. During illness or stress, the levothyroxine dose never needs to change.",
  (False, "During times of stress such as illness, an increased dose may be needed.", None),
  "Teaching for hypothyroidism includes taking replacement as prescribed (not titrating on one's own) and knowing that during stress such as illness an increased dose may be needed, so all providers must know about the condition. True version: illness can call for a dose increase ordered by the provider. (Thyroid & Parathyroid slides)", kw="never")

# ---- y3 Myxedema coma ----
Q("y3", "mc",
  "A client with poorly controlled hypothyroidism is admitted with pneumonia. Which finding is the MOST profound early sign of myxedema coma?",
  ["*Deteriorating mental status",
   ("Tachycardia and hypertension", "Myxedema coma causes profound bradycardia and hypotension.", "reverses myxedema coma and thyroid storm"),
   ("Fever of 104 °F", "Myxedema coma causes hypothermia.", "reverses myxedema coma and thyroid storm"),
   ("Visible nonpitting edema", "The client may not even have myxedema; mental status is the key early sign.", None)],
  "Myxedema coma is the most severe hypothyroidism, triggered by infection, stroke, trauma or medications in an already hypothyroid client. The most profound initial sign is deterioration of mental status (the client is often not actually in a coma), followed by hypoventilation with hypoxia and CO2 retention, hypoglycemia, hyponatremia, hypothermia, and profound bradycardia and hypotension. Mortality is high. (Thyroid & Parathyroid slides)", kw="MOST profound early sign", lp=True)

Q("y3", "sata",
  "A nurse is caring for a client in myxedema coma. Which findings should the nurse expect? Select all that apply.",
  ["*Hypothermia",
   "*Hypoventilation with carbon dioxide retention",
   "*Hypoglycemia and hyponatremia",
   "*Profound bradycardia and hypotension",
   ("Fever and tremors", "Fever and tremors are thyroid storm.", "reverses myxedema coma and thyroid storm"),
   ("Hypercalcemia", "Hypercalcemia is hyperparathyroidism.", None)],
  "Myxedema coma brings hypoxia and CO2 retention (hypoventilation), fluid and electrolyte imbalances (hypoglycemia, hyponatremia), hypothermia, and profound bradycardia and hypotension from severely decreased cardiac function. These clients are especially sensitive to sedatives, analgesics and anesthetics. (Jeopardy review)", lp=True)

Q("y3", "tf",
  "A nurse is reviewing hypothyroid complications. Myxedema coma can be triggered by infection, stroke, trauma or medications.",
  (True, "Acute illness or trauma increases metabolic demand and can precipitate myxedema coma.", None),
  "Myxedema coma is triggered when acute illness or trauma (infection, stroke, surgery, burns, certain medications) increases metabolic demands on an already hypothyroid client and overwhelms compensation. It has a high mortality rate. (Jeopardy review)")

# ---- t1 Hyperthyroidism: causes, manifestations, diagnostics ----
Q("t1", "mc",
  "A 32-year-old woman is diagnosed with hyperthyroidism. What is the MOST common cause?",
  ["*Graves' disease",
   ("Hashimoto's thyroiditis", "Hashimoto's is the most common cause of HYPOthyroidism.", "reverses hypo and hyper causes"),
   ("Iodine deficiency", "Iodine deficiency causes low thyroid hormone.", None),
   ("Removal of the parathyroid glands", "That causes hypoparathyroidism.", None)],
  "Graves' disease is the most common cause of hyperthyroidism: an autoimmune disorder in which thyroid-stimulating immunoglobulins bind to the thyroid and cause enlargement and hypersecretion. It is most common in women aged 20-40. Graves' is also an example of type V hypersensitivity. (Jeopardy review)", kw="MOST common", lp=True)

Q("t1", "sata",
  "A nurse is assessing a client with untreated hyperthyroidism. Which findings should the nurse expect? Select all that apply.",
  ["*Tachycardia",
   "*Weight loss with increased appetite",
   "*Heat intolerance with diaphoresis",
   "*Diarrhea",
   "*Exophthalmos",
   "*Nervousness and insomnia",
   ("Cold intolerance", "Cold intolerance is hypothyroidism.", "reverses hypo and hyper signs")],
  "Hyperthyroidism means an increased metabolic rate: tachycardia and dysrhythmias, a thyroid bruit, increased gastric activity (diarrhea), increased appetite with weight loss, nervousness, insomnia, hair loss, light to absent menses, heat intolerance with diaphoresis, goiter and exophthalmos. (Jeopardy review)", lp=True)

Q("t1", "mc",
  "The nurse correlates an increase in which laboratory value to the diagnosis of primary hyperthyroidism?",
  ["*Thyroxine (T4)",
   ("Thyroid-stimulating hormone (TSH)", "TSH is DECREASED in primary hyperthyroidism; it is elevated in secondary and tertiary.", "mixes up primary and secondary"),
   ("Serum calcium", "Calcium is not related (hypocalcemia only if the parathyroids are damaged in thyroidectomy).", None),
   ("Serum iodine", "Serum iodine is not the diagnostic marker.", None)],
  "In primary hyperthyroidism the thyroid oversecretes T3 and T4, so they rise, and the feedback loop lowers TSH. In secondary and tertiary hyperthyroidism TSH is elevated because the pituitary or hypothalamus is driving the gland. Graves' disease shows antibodies to TSH receptors, and RAIU is elevated. (slide practice question)", kw="primary hyperthyroidism", lp=True)

Q("t1", "mc",
  "A client's labs show high T3 and T4 with a high TSH. The pituitary is releasing too much TSH. Which type of hyperthyroidism is this?",
  ["*Secondary hyperthyroidism",
   ("Primary hyperthyroidism", "In primary hyperthyroidism TSH is LOW.", "mixes up primary and secondary"),
   ("Tertiary hyperthyroidism", "Tertiary hyperthyroidism is the hypothalamus over-releasing TRH.", None),
   ("Primary hypothyroidism", "Hypothyroidism has LOW T3 and T4.", None)],
  "Primary hyperthyroidism is a problem in the thyroid itself, hypersecreting T3 and T4. Secondary is the pituitary releasing too much TSH and overstimulating the thyroid. Tertiary is the hypothalamus oversecreting TRH. (Jeopardy review)", kw="pituitary", lp=True)

Q("t1", "tf",
  "A nurse is comparing thyroid disorders. Hyperthyroidism causes weight gain despite a decreased appetite.",
  (False, "Hyperthyroidism causes weight LOSS despite an increased appetite; weight gain with poor appetite is hypothyroidism.", "reverses hypo and hyper signs"),
  "Hyperthyroidism speeds metabolism, so the client loses weight despite an increased appetite, and protein stores are used up, causing muscle loss. True version: hyperthyroidism causes weight loss with increased appetite. (Thyroid & Parathyroid slides)", kw="weight gain")

# ---- t2 Antithyroid medications and nursing management ----
Q("t2", "mc",
  "A client is prescribed methimazole. Which teaching should the nurse include?",
  ["*Take it at the same time every day; it blocks the synthesis of thyroid hormone",
   ("Take it only when your heart races", "Antithyroid drugs are taken every day at the same time.", None),
   ("It replaces missing thyroid hormone", "That is levothyroxine.", "confuses antithyroid drugs with replacement"),
   ("It is safe to take with no follow-up labs", "TSH, T4 and T3 are drawn periodically.", None)],
  "Methimazole (first choice) and propylthiouracil (PTU) inhibit the synthesis of thyroid hormone and must be taken at the same time every day. Teaching: weigh daily and expect weight loss to stop and appetite to normalize, have TSH, T4 and T3 drawn periodically, watch for signs of hypothyroidism (fatigue, low BP, weight gain), and do not use PTU in the 2nd or 3rd trimester of pregnancy. (Jeopardy review)", lp=True)

Q("t2", "mc",
  "A client in her second trimester of pregnancy has hyperthyroidism. Which medication order should the nurse question?",
  ["*Propylthiouracil (PTU)",
   ("Methimazole", "PTU is the drug not to use in the 2nd or 3rd trimester.", None),
   ("Metoprolol for tachycardia", "Beta blockers manage tachycardia and palpitations.", None),
   ("Acetaminophen for fever", "Acetaminophen is used for fever in hyperthyroid crisis.", None)],
  "Do not use PTU in the 2nd or 3rd trimester of pregnancy. Antithyroid drugs (methimazole first choice, PTU) inhibit hormone synthesis; their cautions are hypersensitivity, hypothyroidism and agranulocytosis. (Jeopardy review)", kw="second trimester", lp=True)

Q("t2", "mc",
  "A client with hyperthyroidism is started on metoprolol. Which finding shows a therapeutic effect?",
  ["*Decreased heart rate",
   ("Increased respiratory rate", "Beta blockers do not increase respirations.", None),
   ("Increased appetite", "Appetite is not the beta-blocker target.", None),
   ("Decreased bowel sounds", "Bowel sounds are not the target.", None)],
  "Beta-adrenergic blockers (-lol drugs such as metoprolol) treat the hypermetabolic effects of hyperthyroidism: they decrease heart rate and palpitations and lower BP. They are also used in thyroid storm and before thyroidectomy. (slide practice question)", kw="therapeutic effect", lp=True)

Q("t2", "sata",
  "A client with Graves' disease has exophthalmos. Which interventions should the nurse teach? Select all that apply.",
  ["*Use lubricating eye drops",
   "*Tape the eyelids closed at night if they won't close",
   "*Keep the head elevated at night",
   "*Do not smoke",
   "*Wear sunglasses outdoors",
   ("Wear sunglasses indoors all day", "Sunglasses indoors make the eyes adapt to darkness and worsen light sensitivity.", None)],
  "Exophthalmos changes the eye's shape and can cause corneal abrasions. Care: lubricating or corticosteroid eye drops, sunglasses outdoors (not indoors, which worsens light sensitivity over time), taping the lids at night if they won't close, elevating the head at night, no smoking, and avoiding smoky, dry, dusty places and extreme temperatures. (Thyroid & Parathyroid slides)")

Q("t2", "mc",
  "A client with hyperthyroidism has a temperature of 100.8 °F, heart rate 118 and frequent diarrhea. Which nursing concern is a safety priority?",
  ["*Fluid and electrolyte loss",
   ("Constipation", "Hyperthyroidism causes diarrhea, not constipation.", None),
   ("Cold intolerance", "Cold intolerance is hypothyroidism.", None),
   ("Weight gain", "Hyperthyroidism causes weight loss.", None)],
  "The hypermetabolic state increases insensible loss of water and electrolytes through perspiration, tachypnea, fever and diarrhea, so the safety alert is to monitor fluids and electrolytes and ensure adequate fluid intake. Care also includes heart-rate control, cooling and a calm environment. (Thyroid & Parathyroid slides)", kw="safety priority")

Q("t2", "tf",
  "A client taking methimazole asks why she must have labs drawn. Antithyroid medications can cause hypothyroidism, so thyroid levels and vital signs are monitored.",
  (True, "A complication of antithyroid drugs is hypothyroidism; thyroid function and VS are monitored.", None),
  "Antithyroid medications can overshoot into hypothyroidism, so TSH, T3 and T4 and the vital signs are monitored, and the client learns the signs of both hyper- and hypothyroidism. (Thyroid & Parathyroid slides)")

# ---- t3 Thyroid storm ----
Q("t3", "sata",
  "The nurse cares for a client admitted with thyroid storm. Which signs and symptoms are likely upon assessment? Select all that apply.",
  ["*The client's heart rate is 108 beats/min",
   "*The client displays tremors of the hands bilaterally",
   "*The client's temperature is 102 °F (38.6 °C)",
   ("The client reports frequent constipation", "Constipation is hypothyroidism; thyroid storm is hypermetabolic.", "reverses hypo and hyper signs"),
   ("The client's blood pressure is 122/89 mmHg", "This is a normal BP; thyroid storm causes hypertension.", None)],
  "Thyroid storm is extreme hypermetabolism from poorly managed hyperthyroidism: profound tachycardia and hypertension leading to heart failure, fever, tremors and tachypnea leading to respiratory failure, and restlessness and confusion that can progress to seizures. (slide practice question)", lp=True)

Q("t3", "mc",
  "A client is admitted with thyroid storm: heart rate 148, temperature 104 °F, respiratory rate 32 and restless. Which action is the nurse's FIRST priority?",
  ["*Manage the airway and breathing",
   ("Apply a cooling blanket", "Cooling is part of care, but airway and breathing come first.", None),
   ("Give acetaminophen", "Fever treatment follows airway management.", None),
   ("Dim the lights and limit visitors", "A calm environment helps, but airway is #1.", None)],
  "Thyroid storm treatment: #1 airway and breathing management (tachypnea, respiratory failure and seizure risk), #2 fluid resuscitation, then a cooling blanket and acetaminophen, antithyroid drugs and iodine, beta blockers, glucocorticoids such as dexamethasone, a calm environment and seizure precautions, with monitoring for dysrhythmias and seizures. (Jeopardy review)", kw="FIRST priority", lp=True)

Q("t3", "mc",
  "A client in thyroid storm is ordered several interventions besides medications. Which intervention is appropriate?",
  ["*A cooling blanket and a calm, quiet environment with seizure precautions",
   ("A warming blanket", "Thyroid storm causes fever; cooling is needed.", "reverses myxedema coma and thyroid storm"),
   ("Encourage visitors to distract the client", "A calm, quiet environment is needed.", None),
   ("Restrict IV fluids", "Fluid resuscitation is the #2 priority.", None)],
  "Aside from medications (antithyroid drugs, iodine, beta blockers, glucocorticoids), thyroid storm care is airway management and fluid resuscitation, a cooling blanket and acetaminophen, a calm, quiet environment and seizure precautions. (Jeopardy review)", lp=True)

Q("t3", "tf",
  "A nurse is reviewing thyroid emergencies. Thyroid storm is caused by poorly managed hyperthyroidism.",
  (True, "Thyroid storm results from poorly managed hyperthyroidism.", None),
  "Thyroid storm (thyrotoxicosis) occurs with poorly managed hyperthyroidism: tachycardia and hypertension leading to heart failure, fever, tremors, tachypnea leading to respiratory failure, and restlessness and confusion before seizures. (Jeopardy review)")

# ---- t4 Thyroidectomy ----
Q("t4", "sata",
  "A client is scheduled for a thyroidectomy. Which preoperative interventions should the nurse anticipate? Select all that apply.",
  ["*Establish a euthyroid state with antithyroid medications",
   "*Give iodine preparations to decrease blood flow to the thyroid",
   "*Give beta blockers to control heart rate and BP",
   "*Provide teaching about the postoperative course",
   ("Give levothyroxine to increase thyroid hormone before surgery", "The goal before surgery is to LOWER hormone levels to euthyroid.", "confuses antithyroid drugs with replacement")],
  "Before thyroidectomy the client is brought to a euthyroid state: antithyroid drugs (methimazole, PTU), iodine preparations (SSKI) given short term to decrease blood flow and hormone production, and beta blockers for HR and BP, plus usual pre-op assessment and teaching. (Jeopardy review)", lp=True)

Q("t4", "mc",
  "A client is 6 hours post-total thyroidectomy and reports tingling around the mouth and fingers. Which action is the priority?",
  ["*Assess for signs of hypocalcemia and prepare calcium gluconate",
   ("Reassure the client this is an expected effect of anesthesia", "Tingling after thyroidectomy points to hypocalcemia from parathyroid damage.", None),
   ("Give levothyroxine now", "Replacement is lifelong but does not treat this emergency.", None),
   ("Have the client turn the head side to side to stretch", "The head is kept midline with pillows.", None)],
  "The parathyroids sit on the thyroid and can be damaged or removed during thyroidectomy, causing hypoparathyroidism and hypocalcemia: tingling, cramps and tetany that can lead to laryngospasm. Calcium gluconate treats it, and O2 and a trach kit stay at the bedside. (Jeopardy review)", kw="tingling", lp=True)

Q("t4", "sata",
  "A nurse is caring for a client after a thyroidectomy. Which postoperative actions are appropriate? Select all that apply.",
  ["*Semi-Fowler's position with pillows to keep the head midline",
   "*Keep oxygen and a tracheostomy kit at the bedside",
   "*Check the dressing and the back of the neck for bleeding",
   "*Assess speech every 1-2 hours for laryngeal nerve damage",
   "*Monitor for stridor and airway swelling",
   ("Lie flat with the neck hyperextended", "Semi-Fowler's with the head midline protects the sutures.", None)],
  "After thyroidectomy: watch for hypoparathyroidism (hypocalcemia, calcium gluconate), semi-Fowler's with pillows to keep the head midline, monitor the airway for swelling and stridor with O2 and a trach kit at the bedside, check the dressing and behind the neck for bleeding, check speech every 1-2 hours for 24 hours for laryngeal nerve damage, and usual post-op care. (Jeopardy review)", lp=True)

Q("t4", "mc",
  "A client is 12 hours post-thyroidectomy. Which finding requires immediate action?",
  ["*New stridor",
   ("A hoarse voice that is unchanged since surgery", "Hoarseness is checked, but stridor is the airway emergency.", None),
   ("Incisional pain of 3/10", "Controlled pain is expected.", None),
   ("A dry dressing", "A dry dressing is expected.", None)],
  "Stridor after thyroidectomy signals airway swelling or laryngospasm from hypocalcemia, an airway emergency; O2 and a trach kit are kept at the bedside for this reason. (Thyroid & Parathyroid slides)", kw="immediate action")

Q("t4", "tf",
  "A client had a total thyroidectomy. The client will need thyroid hormone replacement for the rest of their life.",
  (True, "After total thyroidectomy, thyroid replacement is lifelong.", None),
  "With a total thyroidectomy the client takes thyroid replacement hormone for the remainder of life. Potential complications are removal of the parathyroids (hypocalcemia) and laryngeal nerve damage affecting swallowing and voice. (Thyroid & Parathyroid slides)")

# ---- p1 Hypoparathyroidism ----
Q("p1", "mc",
  "The nurse correlates a positive Chvostek sign to the hyposecretion of which hormone?",
  ["*Parathyroid hormone (PTH)",
   ("Thyroxine (T4)", "T4 affects metabolism, not calcium.", None),
   ("Thyrocalcitonin", "Calcitonin LOWERS calcium; too little of it would not cause hypocalcemia.", "reverses calcitonin and PTH"),
   ("Triiodothyronine (T3)", "T3 affects metabolism, not calcium.", None)],
  "PTH raises serum calcium by pulling it from bone, conserving it in the kidneys and absorbing it in the small intestine. Too little PTH (hypoparathyroidism) means hypocalcemia, and Chvostek's sign (facial twitching when the facial nerve is tapped) is a sign of the tetany risk. (slide practice question)", kw="hyposecretion", lp=True)

Q("p1", "sata",
  "A nurse is assessing a client with hypoparathyroidism. Which findings should the nurse expect? Select all that apply.",
  ["*Numbness and tingling around the mouth and in the hands and feet",
   "*Muscle cramps and spasms",
   "*Positive Trousseau's sign",
   "*Dysrhythmias",
   "*Stridor",
   ("Kidney stones", "Kidney stones come with HYPERparathyroidism (hypercalcemia).", "reverses hypo and hyper parathyroid"),
   ("Bone pain from demineralization", "Bone demineralization is HYPERparathyroidism.", "reverses hypo and hyper parathyroid")],
  "Hypocalcemia signs follow CATS: Convulsions, Arrhythmias, Tetany, Spasms and stridor, plus circumoral and hand and foot paresthesias, cramps, positive Chvostek and Trousseau signs, QT prolongation and hypotension. Tetany can cause laryngospasm and airway compromise. (Thyroid & Parathyroid slides)")

Q("p1", "mc",
  "A client with acute hypoparathyroidism has laryngeal stridor and carpal spasm. Which is the nurse's PRIORITY concern?",
  ["*Ineffective airway clearance from laryngospasm",
   ("Decreased cardiac output", "Cardiac output is the #2 priority; airway is #1.", None),
   ("Constipation", "Constipation is a hypercalcemia problem.", None),
   ("Risk for kidney stones", "Kidney stones come with hypercalcemia.", None)],
  "In hypoparathyroidism the #1 priority is the risk of ineffective airway clearance from laryngospasm caused by hypocalcemia, and #2 is decreased cardiac output from suppressed contractility. The nurse gives IV calcium (calcium gluconate or chloride) slowly over 10-15 minutes. (Thyroid & Parathyroid slides)", kw="PRIORITY", lp=True)

Q("p1", "cloze",
  "A nurse is reviewing labs for a client after thyroidectomy. Match each lab finding to what it suggests in hypoparathyroidism.",
  [("Serum calcium", "Below 8.0 (low)"), ("Phosphorus", "Above 4.5 (high)"), ("PTH", "Low"), ("Ionized calcium if albumin is low", "Below 4.5")],
  "Hypoparathyroidism shows serum calcium under 8.0, phosphorus over 4.5 (calcium and phosphorus move in opposite directions) and low PTH. Magnesium is checked because low magnesium blocks PTH synthesis, and albumin is checked because most calcium is protein bound; if albumin is low, an ionized calcium (under 4.5) is needed. (Thyroid & Parathyroid slides)",
  extras=[("Above 10.5 (high)", "A high calcium is hyperparathyroidism.", "reverses hypo and hyper parathyroid")],
  rows={"Phosphorus": "A client with hypoparathyroidism has a phosphorus level drawn. Which result should the nurse expect?"})

Q("p1", "mc",
  "A client with chronic hypoparathyroidism is learning about diet. Which food choice indicates understanding?",
  ["*Dark green leafy vegetables such as kale",
   ("Cola", "Cola is high in phosphorus, which binds calcium and lowers it further.", None),
   ("Deli meats", "Processed meats are high in phosphorus.", None),
   ("Fast-food burgers", "Fast foods are high in phosphorus.", None)],
  "Clients with hypoparathyroidism eat foods high in calcium but low in phosphorus: fruit and fruit juices such as orange juice, dark green leafy vegetables (kale, collards, spinach) and soy. They avoid high-phosphorus foods (deli and organ meats, whole grains, cola, fast food), because phosphorus binds calcium and lowers serum levels. Phosphate binders, calcium and vitamin D are taken for life. (Thyroid & Parathyroid slides)", kw="indicates understanding")

Q("p1", "tf",
  "A client with chronic hypoparathyroidism asks about his medications. Phosphate binders may be prescribed along with calcium and vitamin D.",
  (True, "Chronic hypoparathyroidism is treated with oral calcium, vitamin D and phosphate binders.", None),
  "Chronic hypoparathyroidism is treated with oral calcium and vitamin D (needed to absorb calcium) based on calcium levels, plus phosphate binders because phosphorus is high. Acute hypocalcemia is treated with IV calcium given slowly. (Thyroid & Parathyroid slides)")

Q("p1", "tf",
  "A nurse is giving IV calcium gluconate for acute hypocalcemia. It should be pushed rapidly to correct the calcium quickly.",
  (False, "IV calcium is given over 10-15 minutes to prevent hypotension and bradycardia.", None),
  "Acute hypocalcemia is treated with IV calcium (gluconate or chloride) administered over 10-15 minutes, slowly in clients with cardiac disease, to minimize hypotension and bradycardia, then followed by oral calcium and vitamin D. True version: give IV calcium slowly. (Thyroid & Parathyroid slides)", kw="pushed rapidly")

# ---- q1 Hyperparathyroidism ----
Q("q1", "mc",
  "A 58-year-old woman with primary hyperparathyroidism asks what problem her high PTH can cause. Which complication should the nurse teach her about?",
  ["*Kidney stones",
   ("Tetany and laryngospasm", "Tetany comes with HYPOcalcemia.", "reverses hypo and hyper parathyroid"),
   ("Myxedema", "Myxedema is hypothyroidism.", None),
   ("Exophthalmos", "Exophthalmos is Graves' disease.", None)],
  "Excess PTH raises serum calcium; more calcium in the urine filtrate causes hypercalciuria and calcium-containing kidney stones. PTH also breaks down bone (pathologic fractures, bone pain), so these clients risk both stones and fractures. (slide practice question)", kw="high PTH", lp=True)

Q("q1", "sata",
  "A nurse is assessing a client with hyperparathyroidism. Which findings should the nurse expect? Select all that apply.",
  ["*Elevated serum calcium",
   "*Low serum phosphorus",
   "*Bone pain",
   "*Constipation",
   "*Lethargy and muscle weakness",
   ("Positive Chvostek's sign", "Chvostek's sign is hypocalcemia.", "reverses hypo and hyper parathyroid"),
   ("Circumoral tingling", "Tingling is hypocalcemia.", "reverses hypo and hyper parathyroid")],
  "Hyperparathyroidism (85% from parathyroid adenomas, more common in women over 50) causes high calcium with low phosphorus. Signs: polyuria and kidney stones, bone pain from demineralization, nausea, vomiting and constipation, lethargy, confusion, muscle weakness and fatigue, hypertension, and ECG changes (prolonged PR, shortened QT). (Thyroid & Parathyroid slides)")

Q("q1", "sata",
  "A client with hyperparathyroidism and a calcium of 12.4 mg/dL is admitted. Which interventions should the nurse anticipate? Select all that apply.",
  ["*IV normal saline",
   "*Furosemide to increase calcium excretion",
   "*Oral fluids of about 3 L a day",
   "*Straining the urine",
   "*Using a lift sheet when repositioning",
   ("High-calcium diet", "The diet is LOW in calcium.", None),
   ("Restricting fluids", "Fluids are INCREASED to protect against stones.", None)],
  "Treatment lowers calcium: IV normal saline and diuretics (furosemide) to increase calcium excretion, oral fluids to 3 L a day, oral phosphate, a low-calcium diet, and parathyroidectomy if an adenoma is the cause; calcitonin and dialysis are for extreme emergencies. Lift sheets prevent fractures, and the urine is strained for stones. (Thyroid & Parathyroid slides)")

Q("q1", "mc",
  "A client with severe hypercalcemia is not responding to fluids and diuretics. Which medication may be given in an emergency to lower calcium quickly?",
  ["*Calcitonin",
   ("Calcium gluconate", "Calcium gluconate RAISES calcium; it treats hypocalcemia.", "gives calcium for hypercalcemia"),
   ("Levothyroxine", "Levothyroxine replaces thyroid hormone.", None),
   ("Vitamin D", "Vitamin D increases calcium absorption.", None)],
  "Calcitonin is secreted by the thyroid when calcium is high; it stops osteoclasts from removing calcium from bone, which lowers serum calcium. In extreme emergencies calcitonin (and dialysis) can lower calcium quickly; synthetic calcitonin (salmon, Miacalcin) is also used for osteoporosis. (Jeopardy review)", kw="lower calcium quickly", lp=True)

Q("q1", "mc",
  "A client with hyperparathyroidism has an ECG. Which change should the nurse expect?",
  ["*A shortened QT interval with a prolonged PR interval",
   ("A prolonged QT interval", "A prolonged QT is hypocalcemia.", "reverses hypo and hyper parathyroid"),
   ("Tall peaked T waves only", "These are not the listed hypercalcemia changes.", None),
   ("No change, because calcium does not affect the heart", "Calcium affects cardiac conduction.", None)],
  "High calcium shortens the ST segment, so the QT interval shortens and the PR interval prolongs. The #1 priority in hyperparathyroidism is recognizing dysrhythmias and hypertension. Hypocalcemia does the opposite and prolongs the QT. (Thyroid & Parathyroid slides)", kw="hyperparathyroidism")

Q("q1", "tf",
  "A nurse is reviewing calcium regulation. Parathyroid hormone increases serum calcium, while calcitonin decreases it.",
  (True, "PTH raises calcium; calcitonin lowers it.", "reverses calcitonin and PTH"),
  "PTH is secreted when calcium is low and pulls calcium from bone, conserves it in the kidneys and absorbs it in the small intestine. Calcitonin, from the thyroid, is secreted when calcium is high and moves calcium back into bone. (Thyroid & Parathyroid slides)")

Q("q1", "tf",
  "A client with hyperparathyroidism asks about diet. A high-calcium diet is recommended.",
  (False, "The diet is LOW in calcium, with more fluids and fiber.", None),
  "Teaching in hyperparathyroidism covers the signs of hypercalcemia, a low-calcium diet, and more fluids and fiber, because high calcium slows gastric motility and causes constipation. True version: a low-calcium diet is recommended. (Thyroid & Parathyroid slides)", kw="high-calcium")

# ---- balancing true/false statements ----
Q("y3", "tf",
  "A nurse is comparing thyroid crises. Myxedema coma causes tachycardia and a high fever.",
  (False, "Myxedema coma causes profound BRADYcardia, hypotension and HYPOthermia; tachycardia and fever are thyroid storm.", "reverses myxedema coma and thyroid storm"),
  "Myxedema coma is the most severe hypothyroidism: deteriorating mental status, hypoventilation, hypoglycemia, hyponatremia, hypothermia, and profound bradycardia and hypotension. Thyroid storm is the opposite picture. True version: myxedema coma causes bradycardia and hypothermia. (Jeopardy review)", kw="tachycardia and a high fever", lp=True)

Q("y2", "tf",
  "A client is learning to take levothyroxine. It is best taken at bedtime with food.",
  (False, "Levothyroxine is taken in the morning on an empty stomach with a full glass of water.", None),
  "Because thyroid hormone raises metabolism, levothyroxine is taken in the morning (to avoid interrupting sleep) on an empty stomach with a full glass of water, at the same time each day. True version: take it in the morning on an empty stomach. (Jeopardy review)", kw="bedtime")

Q("t2", "tf",
  "A client with exophthalmos asks about sunglasses. Wearing sunglasses indoors all day is a good long-term way to protect the eyes.",
  (False, "Sunglasses are worn outdoors only; wearing them indoors makes the eyes adapt to darkness and worsens light sensitivity.", None),
  "For exophthalmos, sunglasses are for outdoors; wearing them indoors chronically makes the retinas adapt to darkness and worsens light sensitivity, so it is not a long-term solution. Lubricating drops, taping lids at night and head elevation are used instead. True version: sunglasses outdoors only. (Thyroid & Parathyroid slides)", kw="indoors")

Q("t2", "tf",
  "A pregnant client in her third trimester has hyperthyroidism. PTU is safe to use throughout pregnancy.",
  (False, "Do not use PTU in the 2nd or 3rd trimester of pregnancy.", None),
  "Antithyroid drugs are methimazole (first choice) and PTU, but PTU is not used in the 2nd or 3rd trimester of pregnancy. True version: PTU is avoided in the 2nd and 3rd trimesters. (Jeopardy review)", kw="throughout pregnancy", lp=True)
