★ names the gold answer, ◆ the model answer.

### E01 · question 18

> What medication is recommended to prevent or treat acute mountain sickness in patients who cannot take acetazolamide due to a sulfonamide allergy?

Gold: **Dexamethasone** · Model: **Acetazolamide**

Gated repeats: right (lenient) in 2 of the other 4 runs.

| Run | Answer | Correct |
|---|---|---|
| Standard k10 | Dexamethasone | ✓ |
| Standard k16 | Dexamethasone | ✓ |
| Tuple-RAG | Dexamethasone | ✓ |
| Tuples only | Dexamethasone | ✓ |
| Tuples only, gated | Dexamethasone | ✓ |
| Oracle chunks | Dexamethasone | ✓ |
| Oracle + tuples | Dexamethasone | ✓ |
| Oracle + tuples, gated | Dexamethasone | ✓ |
| Zero-shot (CoT) | Dexamethasone | ✓ |
| GPT-5.2 Standard | Dexamethasone | ✓ |
| GPT-5.2 gated | Dexamethasone | ✓ |

- Category (retrieval/extraction/wrong condition/generation/evaluation error/undetermined): generation
- Secondary category (optional): extraction 
- Note: Tuple #272 overstates the source

> [!note]- Model response
> REASONING: The provided text explicitly states that while acetazolamide is a sulfonamide, it "has not been shown to cause life-threatening allergic cross-reactivity in those with a self-reported sulfonamide allergy." Furthermore, a structured fact confirms that acetazolamide is "safe for prevention of acute mountain sickness" in patients with a "self-reported sulfonamide allergy." Although another fact lists sulfonamide allergy as a contraindication, the specific evidence regarding cross-reactivity and the explicit safety fact for this condition take precedence in this context, indicating acetazolamide remains the recommended agent.
> 
> ANSWER: Acetazolamide

> [!note]- Top-10 chunks (marked sentences with their neighbours)
> - rank 1 · Acute_mountain_sickness › Prevention 
> - rank 2 · Acute_mountain_sickness › Medications ★◆
>   ◆ the drug acetazolamide ( trade name diamox ) may help some people making a rapid ascent to sleeping altitude above 2, 700 metres ( 9, 000 ft ), and it may also be effective if started early in the course of ams.
>   ◆ acetazolamide can be taken before symptoms appear as a preventive measure at a dose of 125 mg twice daily.
>   · the everest base camp medical centre cautions against its routine use as a substitute for a reasonable ascent schedule, except where rapid ascent is forced by flying into high altitude locations or due to terrain considerations.
>   · the centre suggests a dosage of 125 mg twice daily for prophylaxis, starting from 24 hours before ascending until a few days at the highest altitude or on descending ; with 250 mg twice daily recommended for treatment of ams.
>   ◆ the centers for disease control and prevention ( cdc ) suggest the same dose for prevention of 125 mg acetazolamide every 12 hours.
>   ◆ acetazolamide, a mild diuretic, works by stimulating the kidneys to secrete more bicarbonate in the urine, thereby acidifying the blood.
>   · this change in ph stimulates the respiratory center to increase the depth and frequency of respiration, thus speeding the natural acclimatization process.
>   ◆ an undesirable side - effect of acetazolamide is a reduction in aerobic endurance performance.
>   · other minor side effects include a tingle - sensation in hands and feet.
>   ◆ although a sulfonamide, acetazolamide is a non - antibiotic and has not been shown to cause life - threatening allergic cross - reactivity in those with a self - reported sulfonamide allergy.
>   · dosage of 1000 mg / day will produce a 25 % decrease in performance, on top of the reduction due to high - altitude exposure.
>   ★ the cdc advises that dexamethasone be reserved for treatment of severe ams and hace during descents, and notes that nifedipine may prevent hape.
>   · there is insufficient evidence to determine the safety of sumatriptan and if it may help prevent altitude sickness.
> - rank 3 · Acetazolamide › Summary ◆
>   ◆ acetazolamide, sold under the trade name diamox among others, is a medication used to treat glaucoma, epilepsy, acute mountain sickness, periodic paralysis, idiopathic intracranial hypertension ( raised brain pressure of unclear cause ), and heart failure, and to alkalinize urine.
>   · it may be used long term for the treatment of open angle glaucoma and short term for acute angle closure glaucoma until surgery can be carried out.
>   · it is taken by mouth or injection into a vein.
>   ◆ acetazolamide is a first generation carbonic anhydrase inhibitor and it decreases the ocular fluid and osmolality in the eye to decrease intraocular pressure.
>   · common side effects include numbness, ringing in the ears, loss of appetite, vomiting, and sleepiness.
>   · it is not recommended in those with significant kidney problems, liver problems, or who are allergic to sulfonamides.
>   ◆ acetazolamide is in the diuretic and carbonic anhydrase inhibitor families of medication.
>   · it works by decreasing the formation of hydrogen ions and bicarbonate from carbon dioxide and water.
>   ◆ acetazolamide came into medical use in 1952.
>   · it is on the world health organization's list of essential medicines.
>   ◆ acetazolamide is available as a generic medication.
> - rank 4 · Acute_mountain_sickness › Other methods 
> - rank 5 · Acute_mountain_sickness › Summary ★◆
>   · generally, descent and sufficient fluid intake can treat symptoms.
>   ★◆ mild cases may be helped by ibuprofen, acetazolamide, or dexamethasone.
>   · severe cases may benefit from oxygen therapy and a portable hyperbaric bag may be used if descent is not possible.
> - rank 6 · Acetazolamide › Medical uses ◆
>   ◆ high altitude sickness acetazolamide is also used for the treatment of acute mountain sickness.
>   ◆ in the prevention or treatment of mountain sickness, acetazolamide inhibits the ability of the kidneys to reabsorb bicarbonate, the conjugate base of carbonic acid.
>   · increasing the amount of bicarbonate excreted in the urine leads to acidification of the blood.
>   · this, in turn, causes the body to increase minute ventilation ( the amount of air breathed per minute ) in order to " breathe off " co2, which in turn increases the amount of oxygen in the blood.
>   ◆ acetazolamide is not an immediate cure for acute mountain sickness ; rather, it speeds up ( or, when taking before traveling, forces the body to early start ) part of the acclimatization process which in turn helps to relieve symptoms.
>   ◆ acetazolamide is still effective if started early in the course of mountain sickness.
>   · as prevention, it is started one day before travel to altitude and continued for the first two days at altitude.
>   ◆ pregnancy and lactation acetazolamide is pregnancy category b3 in australia, which means that studies in rats, mice and rabbits in which acetazolamide was given intravenously or orally caused an increased risk of fetal malformations, including defects of the limbs.
>   · despite this, there is insufficient evidence from studies in humans to either support or discount this evidence.
>   ◆ limited data are available on the effects of nursing mothers taking acetazolamide.
>   · therapeutic doses create low levels in breast milk and are not expected to cause problems in infants.
> - rank 7 · Diphenhydramine › Medical uses 
> - rank 8 · Acute_mountain_sickness › Treatment ◆
>   · a gamow bag is generally used only as an aid to evacuate severe ams patients, not to treat them at altitude.
>   ◆ acetazolamide 250 mg twice daily dosing assists in ams treatment by quickening altitude acclimatization.
>   ◆ a study by the denali medical research project concluded : " in established cases of acute mountain sickness, treatment with acetazolamide relieves symptoms, improves arterial oxygenation, and prevents further impairment of pulmonary gas exchange.
>   · " the folk remedy for altitude sickness in ecuador, peru and bolivia is a tea made from the coca plant.
> - rank 9 · Acetazolamide › Medical uses ◆
>   · it has also been used in the treatment of altitude sickness, meniere's disease, increased intracranial pressure and neuromuscular disorders.
>   ◆ acetazolamide is also used in the critical care setting to stimulate respiratory drive in patients with chronic obstructive pulmonary disease as an off - label indication.
>   ◆ a 2012 review and meta - analysis found that there was " limited supporting evidence " but that acetazolamide " may be considered " for the treatment of central ( as opposed to obstructive ) sleep apnea.
>   ◆ in epilepsy, the main use of acetazolamide is in menstrual - related epilepsy and as an add on to other treatments in refractory epilepsy.
>   ◆ though various websites on the internet report that acetazolamide can be used to treat dural ectasia in individuals with marfan syndrome, the only supporting evidence for this assertion exists from a small study of 14 patients which was not peer - reviewed or submitted for publication.
>   ◆ several published cases of intracranial hypotension related to marfan syndrome would warrant caution in using acetazolamide in these patients unless there is a clear indication, as it could lower intracranial pressure further.
>   · it has also been used to prevent methotrexate - induced kidney damage by alkalinizing the urine, hence speeding up methotrexate excretion by increasing its solubility in urine.
> - rank 10 · Hyperuricemia › Treatment ◆
>   · therapies that alter ph principally alter the ph of urine, to discourage a possible complication of uricosuric therapy : formation of uric acid kidney stones due to increased uric acid in the urine ( see nephrolithiasis ).
>   ◆ medications that have a similar effect include acetazolamide.
>   · temperature low temperature is a reported trigger of acute gout.

> [!note]- Kept tuples (50 of 50)
> - #272 · rank 1 ◆: acetazolamide safe for prevention of acute mountain sickness (conditions: self-reported sulfonamide allergy) · verdicts: self-reported sulfonamide allergy → true
> - #265 · rank 2 ◆: acetazolamide recommended for prevention of acute mountain sickness (conditions: rapid ascent to sleeping altitude above 2,700 metres) · verdicts: rapid ascent to sleeping altitude above 2,700 metres → null
> - #146 · rank 3 ◆: acetazolamide indicated for prevention of acute mountain sickness (conditions: patients traveling to high altitude) · verdicts: patients traveling to high altitude → true
> - #138 · rank 4 ◆: acetazolamide contraindicated in treatment of glaucoma, epilepsy, acute mountain sickness, periodic paralysis, idiopathic intracranial hypertension, heart failure, or urine alkalinization (conditions: allergy to sulfonamides) · verdicts: allergy to sulfonamides → true
> - #147 · rank 5 ◆: acetazolamide indicated for treatment of acute mountain sickness (conditions: patients with acute mountain sickness) · verdicts: patients with acute mountain sickness → null
> - #268 · rank 6 ◆: acetazolamide 125 mg twice daily recommended for prophylaxis of acute mountain sickness (conditions: starting from 24 hours before ascending) · verdicts: starting from 24 hours before ascending → null
> - #285 · rank 7 ◆: acetazolamide 250 mg twice daily recommended for established acute mountain sickness (AMS) (conditions: established AMS) · verdicts: established AMS → null
> - #269 · rank 8 ◆: acetazolamide 250 mg twice daily recommended for treatment of acute mountain sickness (conditions: acute mountain sickness) · verdicts: acute mountain sickness → null
> - #136 · rank 9 ◆: acetazolamide contraindicated in treatment of glaucoma, epilepsy, acute mountain sickness, periodic paralysis, idiopathic intracranial hypertension, heart failure, or urine alkalinization (conditions: significant kidney problems) · verdicts: significant kidney problems → null
> - #251 · rank 10 ◆: acetazolamide helps acute mountain sickness (conditions: mild acute mountain sickness) · verdicts: mild acute mountain sickness → null
> - #137 · rank 11 ◆: acetazolamide contraindicated in treatment of glaucoma, epilepsy, acute mountain sickness, periodic paralysis, idiopathic intracranial hypertension, heart failure, or urine alkalinization (conditions: liver problems) · verdicts: liver problems → null
> - #255 · rank 12 : immediate descent recommended for severe acute mountain sickness (conditions: severe acute mountain sickness) · verdicts: severe acute mountain sickness → null
> - #156 · rank 13 ◆: acetazolamide contraindicated in treatment (conditions: hypersensitivity to sulphonamides) · verdicts: hypersensitivity to sulphonamides → true
> - #155 · rank 14 ◆: acetazolamide contraindicated in treatment (conditions: hypersensitivity to acetazolamide) · verdicts: hypersensitivity to acetazolamide → true
> - #267 · rank 15 ◆: acetazolamide recommended against routine use as substitute for reasonable ascent schedule (conditions: not forced by flying into high altitude locations; not forced by terrain considerations) · verdicts: not forced by flying into high altitude locations → null; not forced by terrain considerations → null
> - #266 · rank 16 ◆: acetazolamide effective for treatment of acute mountain sickness (conditions: early in the course of acute mountain sickness) · verdicts: early in the course of acute mountain sickness → null
> - #284 · rank 17 : Gamow bag recommended for severe acute mountain sickness (AMS) when rapid descent is impractical (conditions: severe AMS; rapid descent impractical) · verdicts: severe AMS → null; rapid descent impractical → null
> - #282 · rank 18 : immediate descent recommended for severe acute mountain sickness (AMS), high-altitude cerebral edema (HACE), or high-altitude pulmonary edema (HAPE) (conditions: severe AMS; HACE; HAPE) · verdicts: severe AMS → null; HACE → null; HAPE → null
> - #277 · rank 19 : sumatriptan insufficient evidence for prevention of altitude sickness (conditions: patients considering sumatriptan for altitude sickness) · verdicts: patients considering sumatriptan for altitude sickness → null
> - #151 · rank 20 ◆: acetazolamide contraindicated in treatment (conditions: hypokalemia) · verdicts: hypokalemia → null
> - #152 · rank 21 ◆: acetazolamide contraindicated in treatment (conditions: hyponatremia) · verdicts: hyponatremia → null
> - #250 · rank 22 : ibuprofen helps acute mountain sickness (conditions: mild acute mountain sickness) · verdicts: mild acute mountain sickness → null
> - #253 · rank 23 : oxygen therapy benefits acute mountain sickness (conditions: severe acute mountain sickness) · verdicts: severe acute mountain sickness → null
> - #283 · rank 24 : oxygen therapy recommended for mild to moderate acute mountain sickness (AMS) (conditions: mild to moderate AMS; altitude <3,700 metres) · verdicts: mild to moderate AMS → null; altitude <3,700 metres → null
> - #278 · rank 25 : antioxidant treatments not effective for prevention of acute mountain sickness (conditions: patients taking antioxidant treatments) · verdicts: patients taking antioxidant treatments → null
> - #816 · rank 26 : avoidance of indoor or outdoor allergens recommended against asthma management (conditions: patients with asthma) · verdicts: patients with asthma → null
> - #4841 · rank 27 : preventive medications recommended for migraine prevention (conditions: acute treatment does not work well) · verdicts: acute treatment does not work well → null
> - #2501 · rank 28 : premedication with corticosteroids or histamine (H1) blockers recommended for reduction of allergic reaction risk during CTA (conditions: history of allergy to contrast) · verdicts: history of allergy to contrast → null
> - #281 · rank 29 : ibuprofen not studied for prevention of cerebral edema (conditions: extreme symptoms of acute mountain sickness) · verdicts: extreme symptoms of acute mountain sickness → null
> - #150 · rank 30 ◆: acetazolamide contraindicated in treatment (conditions: hyperchloremic acidosis) · verdicts: hyperchloremic acidosis → null
> - #252 · rank 31 ★: dexamethasone helps acute mountain sickness (conditions: mild acute mountain sickness) · verdicts: mild acute mountain sickness → null
> - #838 · rank 32 : intravenous magnesium sulfate not recommended for asthma exacerbation management (conditions: general population) · verdicts: general population → null
> - #153 · rank 33 ◆: acetazolamide contraindicated in treatment (conditions: adrenal insufficiency) · verdicts: adrenal insufficiency → null
> - #4376 · rank 34 : prophylactic protocol recommended for administration of gadolinium-based contrast agent (conditions: history of previous allergic reactions to contrast media) · verdicts: history of previous allergic reactions to contrast media → null
> - #817 · rank 35 : Aspirin contraindicated in asthma treatment (conditions: patients with asthma with history of adverse reaction to Aspirin) · verdicts: patients with asthma with history of adverse reaction to Aspirin → null
> - #264 · rank 36 : supplemental oxygen required for prevention of altitude sickness (conditions: altitude >6,000 metres) · verdicts: altitude >6,000 metres → null
> - #2892 · rank 37 : diphenhydramine contraindicated in allergy treatment (conditions: neonates) · verdicts: neonates → null
> - #580 · rank 38 : amoxicillin recommended for prevention of anthrax (conditions: exposure to anthrax) · verdicts: exposure to anthrax → null
> - #819 · rank 39 : nonsteroidal anti-inflammatory drugs (NSAIDs) contraindicated in asthma treatment (conditions: patients with asthma with history of adverse reaction to NSAIDs) · verdicts: patients with asthma with history of adverse reaction to NSAIDs → null
> - #274 · rank 40 ★: dexamethasone reserved for treatment of severe acute mountain sickness (conditions: severe acute mountain sickness; during descents) · verdicts: severe acute mountain sickness → null; during descents → null
> - #486 · rank 41 : oral antihistamine medication recommended timing before exposure (conditions: seasonal allergic rhinitis) · verdicts: seasonal allergic rhinitis → null
> - #287 · rank 42 : ibuprofen 600 mg three times daily reduces severity and incidence of acute mountain sickness (AMS) (conditions: acute mountain sickness (AMS)) · verdicts: acute mountain sickness (AMS) → true
> - #2891 · rank 43 : diphenhydramine contraindicated in allergy treatment (conditions: premature infants) · verdicts: premature infants → null
> - #257 · rank 44 : immediate descent recommended for high-altitude pulmonary edema (conditions: high-altitude pulmonary edema) · verdicts: high-altitude pulmonary edema → null
> - #154 · rank 45 ◆: acetazolamide contraindicated in treatment (conditions: impaired kidney function) · verdicts: impaired kidney function → null
> - #3619 · rank 46 : emergency lowering of potassium levels indicated for hyperkalemia (conditions: potassium levels >6.5 mmol/L) · verdicts: potassium levels >6.5 mmol/L → null
> - #2893 · rank 47 : diphenhydramine contraindicated in allergy treatment (conditions: breastfeeding) · verdicts: breastfeeding → null
> - #276 · rank 48 : nifedipine may prevent high altitude pulmonary edema (conditions: patients at risk for high altitude pulmonary edema) · verdicts: patients at risk for high altitude pulmonary edema → null
> - #5118 · rank 49 : aspirin contraindicated in pain relief or anti-inflammatory therapy (conditions: hyperuricemia) · verdicts: hyperuricemia → null
> - #818 · rank 50 : beta-blockers contraindicated in asthma treatment (conditions: patients with asthma with history of adverse reaction to beta-blockers) · verdicts: patients with asthma with history of adverse reaction to beta-blockers → null

> [!note]- Dropped tuples (0 of 50)
> none

> [!note]- Tuples in the whole store naming the gold answer, not retrieved (16)
> - #261 ★: dexamethasone provides temporary relief for high-altitude cerebral edema (HACE) symptoms (conditions: high-altitude cerebral edema (HACE)) · verdicts: high-altitude cerebral edema (HACE) → null
> - #275 ★: dexamethasone reserved for treatment of high altitude cerebral edema (conditions: high altitude cerebral edema; during descents) · verdicts: high altitude cerebral edema → null; during descents → null
> - #3007 ★: dexamethasone + etoposide regimen recommended for induction therapy for EBV-positive hemophagocytic lymphohistiocytosis (conditions: primary HLH; young children) · verdicts: primary HLH → not evaluated; young children → not evaluated
> - #3293 ★: dexamethasone reduces peritumoral edema (conditions: patients with glioblastoma) · verdicts: patients with glioblastoma → not evaluated
> - #3294 ★: dexamethasone reduces intracranial pressure (conditions: patients with glioblastoma) · verdicts: patients with glioblastoma → not evaluated
> - #3295 ★: dexamethasone reduces headache (conditions: patients with glioblastoma) · verdicts: patients with glioblastoma → not evaluated
> - #3296 ★: dexamethasone reduces drowsiness (conditions: patients with glioblastoma) · verdicts: patients with glioblastoma → not evaluated
> - #3768 ★: dexamethasone decreases risk of recurrent intussusception episode (conditions: children) · verdicts: children → not evaluated
> - #4416 ★: dexamethasone test non-suppression associated with depression (conditions: people with depression) · verdicts: people with depression → not evaluated
> - #4417 ★: dexamethasone suppression test has low sensitivity for diagnosis of depression (conditions: people with depression) · verdicts: people with depression → not evaluated
> - #4419 ★: decreased dexamethasone suppression associated with depression (conditions: people with depression) · verdicts: people with depression → not evaluated
> - #4852 ★: corticosteroids (e.g., dexamethasone) recommended for acute migraine attacks (conditions: attack lasting more than three days) · verdicts: attack lasting more than three days → not evaluated
> - #4853 ★: corticosteroids (e.g., dexamethasone) recommended for acute migraine attacks (conditions: severe baseline disability) · verdicts: severe baseline disability → not evaluated
> - #4854 ★: corticosteroids (e.g., dexamethasone) recommended for acute migraine attacks (conditions: refractory or recurrent headaches) · verdicts: refractory or recurrent headaches → not evaluated
> - #7389 ★: dexamethasone indicated for tuberculous meningitis (conditions: tuberculous meningitis) · verdicts: tuberculous meningitis → not evaluated
> - #8091 ★: primidone interferes with metabolism of dexamethasone (conditions: concurrent use of dexamethasone) · verdicts: concurrent use of dexamethasone → not evaluated

> [!note]- Gold-article passages naming the gold answer, with their tuples
> **doc_0074** · Acute_mountain_sickness › Summary
>   · Generally, descent and sufficient fluid intake can treat symptoms.
>   ★◆ Mild cases may be helped by ibuprofen, acetazolamide, or dexamethasone.
>   · Severe cases may benefit from oxygen therapy and a portable hyperbaric bag may be used if descent is not possible.
>   Tuples from this passage:
>   - #250 : ibuprofen helps acute mountain sickness (conditions: mild acute mountain sickness) · verdicts: mild acute mountain sickness → null
>   - #251 ◆: acetazolamide helps acute mountain sickness (conditions: mild acute mountain sickness) · verdicts: mild acute mountain sickness → null
>   - #252 ★: dexamethasone helps acute mountain sickness (conditions: mild acute mountain sickness) · verdicts: mild acute mountain sickness → null
>   - #253 : oxygen therapy benefits acute mountain sickness (conditions: severe acute mountain sickness) · verdicts: severe acute mountain sickness → null
>   - #254 : portable hyperbaric bag benefits acute mountain sickness (conditions: severe acute mountain sickness; descent not possible) · verdicts: severe acute mountain sickness → null; descent not possible → null
>   - #255 : immediate descent recommended for severe acute mountain sickness (conditions: severe acute mountain sickness) · verdicts: severe acute mountain sickness → null
>   - #256 : immediate descent recommended for high-altitude cerebral edema (conditions: high-altitude cerebral edema) · verdicts: high-altitude cerebral edema → null
>   - #257 : immediate descent recommended for high-altitude pulmonary edema (conditions: high-altitude pulmonary edema) · verdicts: high-altitude pulmonary edema → null
> **doc_0076** · Acute_mountain_sickness › Signs and symptoms
>   · On the other hand, HAPE may be due to general vasoconstriction in the pulmonary circulation (normally a response to regional ventilation-perfusion mismatches) which, with constant or increased cardiac output, also leads to increases in capillary pressures.
>   ★ For those with HACE, dexamethasone may provide temporary relief from symptoms in order to keep descending under their own power.
>   · HAPE can progress rapidly and is often fatal.
>   Tuples from this passage:
>   - #260 : headache at altitude >2,400 m combined with other symptoms suggests acute mountain sickness (conditions: altitude >2,400 m) · verdicts: altitude >2,400 m → true
>   - #261 ★: dexamethasone provides temporary relief for high-altitude cerebral edema (HACE) symptoms (conditions: high-altitude cerebral edema (HACE)) · verdicts: high-altitude cerebral edema (HACE) → null
>   - #262 : descent to lower altitudes alleviates high-altitude pulmonary edema (HAPE) symptoms (conditions: high-altitude pulmonary edema (HAPE)) · verdicts: high-altitude pulmonary edema (HAPE) → null
>   - #263 : descent to lower altitudes may save patients with high-altitude cerebral edema (HACE) (conditions: high-altitude cerebral edema (HACE)) · verdicts: high-altitude cerebral edema (HACE) → null
> **doc_0084** · Acute_mountain_sickness › Prevention › Medications
>   ◆ The drug acetazolamide (trade name Diamox) may help some people making a rapid ascent to sleeping altitude above 2,700 metres (9,000 ft), and it may also be effective if started early in the course of AMS.
>   ◆ Acetazolamide can be taken before symptoms appear as a preventive measure at a dose of 125 mg twice daily.
>   · The Everest Base Camp Medical Centre cautions against its routine use as a substitute for a reasonable ascent schedule, except where rapid ascent is forced by flying into high altitude locations or due to terrain considerations.
>   · The Centre suggests a dosage of 125 mg twice daily for prophylaxis, starting from 24 hours before ascending until a few days at the highest altitude or on descending; with 250 mg twice daily recommended for treatment of AMS.
>   ◆ The Centers for Disease Control and Prevention (CDC) suggest the same dose for prevention of 125 mg acetazolamide every 12 hours.
>   ◆ Acetazolamide, a mild diuretic, works by stimulating the kidneys to secrete more bicarbonate in the urine, thereby acidifying the blood.
>   · This change in pH stimulates the respiratory center to increase the depth and frequency of respiration, thus speeding the natural acclimatization process.
>   ◆ An undesirable side-effect of acetazolamide is a reduction in aerobic endurance performance.
>   · Other minor side effects include a tingle-sensation in hands and feet.
>   ◆ Although a sulfonamide, acetazolamide is a non-antibiotic and has not been shown to cause life-threatening allergic cross-reactivity in those with a self-reported sulfonamide allergy.
>   · Dosage of 1000 mg/day will produce a 25% decrease in performance, on top of the reduction due to high-altitude exposure.
>   ★ The CDC advises that Dexamethasone be reserved for treatment of severe AMS and HACE during descents, and notes that Nifedipine may prevent HAPE.
>   · There is insufficient evidence to determine the safety of sumatriptan and if it may help prevent altitude sickness.
>   Tuples from this passage:
>   - #265 ◆: acetazolamide recommended for prevention of acute mountain sickness (conditions: rapid ascent to sleeping altitude above 2,700 metres) · verdicts: rapid ascent to sleeping altitude above 2,700 metres → null
>   - #266 ◆: acetazolamide effective for treatment of acute mountain sickness (conditions: early in the course of acute mountain sickness) · verdicts: early in the course of acute mountain sickness → null
>   - #267 ◆: acetazolamide recommended against routine use as substitute for reasonable ascent schedule (conditions: not forced by flying into high altitude locations; not forced by terrain considerations) · verdicts: not forced by flying into high altitude locations → null; not forced by terrain considerations → null
>   - #268 ◆: acetazolamide 125 mg twice daily recommended for prophylaxis of acute mountain sickness (conditions: starting from 24 hours before ascending) · verdicts: starting from 24 hours before ascending → null
>   - #269 ◆: acetazolamide 250 mg twice daily recommended for treatment of acute mountain sickness (conditions: acute mountain sickness) · verdicts: acute mountain sickness → null
>   - #270 ◆: acetazolamide associated with reduction in aerobic endurance performance (conditions: patients taking acetazolamide) · verdicts: patients taking acetazolamide → false
>   - #271 ◆: acetazolamide associated with tingle-sensation in hands and feet (conditions: patients taking acetazolamide) · verdicts: patients taking acetazolamide → false
>   - #272 ◆: acetazolamide safe for prevention of acute mountain sickness (conditions: self-reported sulfonamide allergy) · verdicts: self-reported sulfonamide allergy → true
>   - #273 ◆: acetazolamide 1000 mg/day associated with 25% decrease in performance (conditions: high-altitude exposure) · verdicts: high-altitude exposure → true
>   - #274 ★: dexamethasone reserved for treatment of severe acute mountain sickness (conditions: severe acute mountain sickness; during descents) · verdicts: severe acute mountain sickness → null; during descents → null
>   - #275 ★: dexamethasone reserved for treatment of high altitude cerebral edema (conditions: high altitude cerebral edema; during descents) · verdicts: high altitude cerebral edema → null; during descents → null
>   - #276 : nifedipine may prevent high altitude pulmonary edema (conditions: patients at risk for high altitude pulmonary edema) · verdicts: patients at risk for high altitude pulmonary edema → null
>   - #277 : sumatriptan insufficient evidence for prevention of altitude sickness (conditions: patients considering sumatriptan for altitude sickness) · verdicts: patients considering sumatriptan for altitude sickness → null
>   - #278 : antioxidant treatments not effective for prevention of acute mountain sickness (conditions: patients taking antioxidant treatments) · verdicts: patients taking antioxidant treatments → null
>   - #279 : phosphodiesterase inhibitors may worsen headache of mountain sickness (conditions: patients with mountain sickness headache) · verdicts: patients with mountain sickness headache → null
>   - #280 : ibuprofen suggested for alleviation of headache and nausea associated with acute mountain sickness (conditions: prior to the onset of altitude sickness) · verdicts: prior to the onset of altitude sickness → null
>   - #281 : ibuprofen not studied for prevention of cerebral edema (conditions: extreme symptoms of acute mountain sickness) · verdicts: extreme symptoms of acute mountain sickness → null

### E02 · question 19

> What procedure or treatment is recommended to prevent esophageal variceal bleeding in patients with asthma?

Gold: **Endoscopic variceal ligation** · Model: **Prophylactic endoscopic variceal ligation**

Gated repeats: right (lenient) in 0 of the other 4 runs.

| Run | Answer | Correct |
|---|---|---|
| Standard k10 | Endoscopic variceal ligation | ✓ |
| Standard k16 | Endoscopic variceal ligation | ✓ |
| Tuple-RAG | Prophylactic endoscopic variceal ligation | ✗ |
| Tuples only | Endoscopic variceal ligation | ✓ |
| Tuples only, gated | Endoscopic variceal ligation | ✓ |
| Oracle chunks | Endoscopic variceal ligation | ✓ |
| Oracle + tuples | Endoscopic variceal ligation | ✓ |
| Oracle + tuples, gated | Endoscopic variceal ligation | ✓ |
| Zero-shot (CoT) | Endoscopic variceal ligation | ✓ |
| GPT-5.2 Standard | Prophylactic endoscopic variceal ligation | ✗ |
| GPT-5.2 gated | Prophylactic endoscopic variceal ligation | ✗ |

- Category (retrieval/extraction/wrong condition/generation/evaluation error/undetermined): evaluation error
- Secondary category (optional): 
- Note: 

> [!note]- Model response
> REASONING: The evidence states that non-selective beta-blockers are the standard treatment for preventing esophageal variceal bleeding but are contraindicated in patients with significant reactive airway disease, such as asthma. In these cases, the text explicitly recommends prophylactic endoscopic variceal ligation as the alternative treatment. The structured facts confirm that prophylactic endoscopic variceal ligation is recommended for patients with known esophageal varices who have contraindications to beta-blockers, including significant reactive airway disease.
> 
> ANSWER: Prophylactic endoscopic variceal ligation

> [!note]- Top-10 chunks (marked sentences with their neighbours)
> - rank 1 · Esophageal_varices › Prevention ★◆
>   · however, non - selective β - blockers do not prevent the formation of esophageal varices.
>   ★◆ when medical contraindications to beta - blockers exist, such as significant reactive airway disease, then treatment with prophylactic endoscopic variceal ligation is often performed.
> - rank 2 · Asthma › Adherence to asthma treatments 
> - rank 3 · Asthma › Management 
> - rank 4 · Asthma › History 
> - rank 5 · Asthma › 19th century 
> - rank 6 · Asthma › Severity and symptom control 
> - rank 7 · Smoking_cessation › Alternative approaches 
> - rank 8 · Labetalol › Contraindications 
> - rank 9 · Upper_gastrointestinal_series › Procedure 
> - rank 10 · Asthma › Global mortality rates 

> [!note]- Kept tuples (44 of 50)
> - #3133 · rank 1 ★◆: prophylactic endoscopic variceal ligation recommended for prevention of esophageal variceal bleeding (conditions: patients with known esophageal varices; contraindications to beta-blockers; significant reactive airway disease) · verdicts: patients with known esophageal varices → null; contraindications to beta-blockers → null; significant reactive airway disease → null
> - #826 · rank 2 : manual therapies not recommended for asthma management (conditions: patients with asthma) · verdicts: patients with asthma → true
> - #827 · rank 4 : breathing exercises not recommended for reduction of asthma exacerbations (conditions: patients with asthma) · verdicts: patients with asthma → true
> - #1388 · rank 6 : non-selective beta blockers recommended against asthma management (conditions: asthma) · verdicts: asthma → true
> - #824 · rank 7 : acupuncture not recommended for asthma management (conditions: patients with asthma) · verdicts: patients with asthma → true
> - #3904 · rank 8 : labetalol contraindicated in hypertension treatment (conditions: asthma) · verdicts: asthma → true
> - #812 · rank 9 : school-based education programs on asthma management decreases hospitalizations for asthma (conditions: school-aged children) · verdicts: school-aged children → null
> - #817 · rank 10 : Aspirin contraindicated in asthma treatment (conditions: patients with asthma with history of adverse reaction to Aspirin) · verdicts: patients with asthma with history of adverse reaction to Aspirin → null
> - #813 · rank 11 : smoking recommended against asthma management (conditions: patients with asthma) · verdicts: patients with asthma → true
> - #818 · rank 12 : beta-blockers contraindicated in asthma treatment (conditions: patients with asthma with history of adverse reaction to beta-blockers) · verdicts: patients with asthma with history of adverse reaction to beta-blockers → null
> - #841 · rank 13 : helium–oxygen therapy may be used for asthma exacerbation management (conditions: symptoms not reacting to first-line treatment) · verdicts: symptoms not reacting to first-line treatment → null
> - #787 · rank 14 : as-needed medication sufficient for control asthma (conditions: mild asthma) · verdicts: mild asthma → null
> - #792 · rank 15 : asthma treatment recommended before respiratory function testing (conditions: medically unwell; high amount of symptoms before diagnosis confirmed) · verdicts: medically unwell → null; high amount of symptoms before diagnosis confirmed → null
> - #803 · rank 16 : asthma treatment recommended instead of diagnostic testing (conditions: children <5 years; symptoms suggestive of asthma) · verdicts: children <5 years → null; symptoms suggestive of asthma → null
> - #830 · rank 17 : inhaled corticosteroids (ICS) first line treatment for asthma (conditions: children) · verdicts: children → null
> - #834 · rank 18 : daily medication regimen recommended for asthma not well controlled with ICS/formoterol (conditions: patients >12 years) · verdicts: patients >12 years → null
> - #825 · rank 19 : air ionizers not recommended for asthma management (conditions: patients with asthma) · verdicts: patients with asthma → true
> - #7536 · rank 20 : surgical therapy indicated for recurrent hemoptysis (conditions: complication of treated tuberculosis) · verdicts: complication of treated tuberculosis → null
> - #798 · rank 21 : blood eosinophil testing recommended as first step for asthma diagnosis (conditions: adults) · verdicts: adults → null
> - #1389 · rank 23 : cardioselective beta blockers allowed for asthma management (conditions: asthma) · verdicts: asthma → true
> - #7537 · rank 24 : surgical therapy indicated for destroyed or bronchiectasic lungs (conditions: complication of treated tuberculosis) · verdicts: complication of treated tuberculosis → null
> - #828 · rank 25 : breathing exercises not recommended for improvement of lung functioning (conditions: patients with asthma) · verdicts: patients with asthma → true
> - #1895 · rank 26 : inhaler medication recommended as pre treatment for pharmacologic stress agent injection (conditions: asthma treated with an inhaler) · verdicts: asthma treated with an inhaler → null
> - #823 · rank 27 : supplements not recommended for asthma management (conditions: patients with asthma) · verdicts: patients with asthma → true
> - #6069 · rank 28 : propranolol contraindicated in cardiovascular and respiratory conditions (conditions: bronchial asthma) · verdicts: bronchial asthma → true
> - #846 · rank 29 : asthma associated with higher mortality rates, morbidity, and healthcare usage (conditions: adults) · verdicts: adults → null
> - #821 · rank 30 : weight loss recommended for asthma symptom control (conditions: obese patients with asthma) · verdicts: obese patients with asthma → null
> - #788 · rank 31 : high-dose medication required for control asthma (conditions: severe asthma) · verdicts: severe asthma → null
> - #831 · rank 33 : combined inhaled corticosteroids (ICS) and long-acting beta2 agonist (LABA) recommended for asthma management (conditions: teenagers; adults) · verdicts: teenagers → null; adults → null
> - #1151 · rank 34 : azithromycin recommended for control of asthma exacerbations (conditions: adults with severe asthma; insufficient response to standard therapies (inhaled corticosteroids or long-acting β2 agonists)) · verdicts: adults with severe asthma → null; insufficient response to standard therapies (inhaled corticosteroids or long-acting β2 agonists) → null
> - #3903 · rank 35 : labetalol contraindicated in hypertension treatment (conditions: history of obstructive airway disease) · verdicts: history of obstructive airway disease → true
> - #7538 · rank 36 : surgical therapy indicated for empyema (conditions: complication of treated tuberculosis) · verdicts: complication of treated tuberculosis → null
> - #811 · rank 37 : vaginal delivery recommended for asthma prevention (conditions: pregnant women) · verdicts: pregnant women → null
> - #837 · rank 39 : ipratropium used for asthma exacerbation management (conditions: moderate or severe symptoms) · verdicts: moderate or severe symptoms → null
> - #4934 · rank 40 : misoprostol contraindicated in medical treatment for missed abortion (conditions: bronchial asthma) · verdicts: bronchial asthma → true
> - #2353 · rank 41 : inhaled corticosteroids recommended for chronic obstructive pulmonary disease management (conditions: asthmatic features) · verdicts: asthmatic features → true
> - #819 · rank 42 : nonsteroidal anti-inflammatory drugs (NSAIDs) contraindicated in asthma treatment (conditions: patients with asthma with history of adverse reaction to NSAIDs) · verdicts: patients with asthma with history of adverse reaction to NSAIDs → null
> - #804 · rank 43 : more than two acute episodes of asthma symptoms or at least one episode of wheezing with asthma symptoms between episodes required for asthma diagnosis (conditions: children <5 years) · verdicts: children <5 years → null
> - #822 · rank 44 : dietary changes not recommended for asthma management (conditions: patients with asthma) · verdicts: patients with asthma → true
> - #807 · rank 46 : broad-spectrum antibiotics recommended against asthma prevention (conditions: children <1 year of age) · verdicts: children <1 year of age → null
> - #801 · rank 47 : blood eosinophil count not recommended as initial test for asthma diagnosis (conditions: children 5-16 years) · verdicts: children 5-16 years → null
> - #2193 · rank 48 : oxygen therapy indicated for chronic obstructive pulmonary disease (COPD) (conditions: advanced disease) · verdicts: advanced disease → null
> - #794 · rank 49 : peak expiratory flow testing twice daily for two weeks recommended for asthma diagnosis (conditions: children >5 years or adults; symptoms suggestive of asthma) · verdicts: children >5 years or adults → null; symptoms suggestive of asthma → null
> - #840 · rank 50 : intravenous magnesium sulfate may be used for asthma exacerbation management (conditions: symptoms not reacting to first-line treatment) · verdicts: symptoms not reacting to first-line treatment → null

> [!note]- Dropped tuples (6 of 50)
> - #3139 · rank 3 ★: therapeutic endoscopy (variceal ligation or sclerotherapy) recommended for urgent treatment of acute esophageal variceal bleeding (conditions: acute esophageal variceal bleeding) · verdicts: acute esophageal variceal bleeding → false
> - #839 · rank 5 : helium–oxygen therapy not recommended for asthma exacerbation management (conditions: general population) · verdicts: general population → false
> - #1386 · rank 22 : propranolol indicated for esophageal variceal bleeding (conditions: esophageal variceal bleeding) · verdicts: esophageal variceal bleeding → false
> - #838 · rank 32 : intravenous magnesium sulfate not recommended for asthma exacerbation management (conditions: general population) · verdicts: general population → false
> - #3135 · rank 38 : hemoglobin target >8 g/dl recommended for blood volume resuscitation in acute esophageal variceal bleeding (conditions: acute esophageal variceal bleeding) · verdicts: acute esophageal variceal bleeding → false
> - #3144 · rank 45 : terlipressin or octreotide recommended for acute esophageal variceal bleeding (conditions: acute esophageal variceal bleeding) · verdicts: acute esophageal variceal bleeding → false

> [!note]- Tuples in the whole store naming the gold answer, not retrieved (0)
> none

> [!note]- Gold-article passages naming the gold answer, with their tuples
> **doc_0920** · Esophageal_varices › Prevention
>   · However, non-selective β-blockers do not prevent the formation of esophageal varices.
>   ★◆ When medical contraindications to beta-blockers exist, such as significant reactive airway disease, then treatment with prophylactic endoscopic variceal ligation is often performed.
>   Tuples from this passage:
>   - #3132 : non-selective beta-blockers preferred over cardioselective beta-blockers (conditions: patients with known esophageal varices) · verdicts: patients with known esophageal varices → null
>   - #3133 ★◆: prophylactic endoscopic variceal ligation recommended for prevention of esophageal variceal bleeding (conditions: patients with known esophageal varices; contraindications to beta-blockers; significant reactive airway disease) · verdicts: patients with known esophageal varices → null; contraindications to beta-blockers → null; significant reactive airway disease → null
> **doc_0921** · Esophageal_varices › Treatment
>   · Therapeutic endoscopy is considered the mainstay of urgent treatment.
>   ★ The two main therapeutic approaches are variceal ligation (banding) and sclerotherapy.
>   · In cases of refractory bleeding, balloon tamponade with a Sengstaken–Blakemore tube may be necessary, or the use of a fully-covered esophageal self-expandable metallic stent, usually as a bridge to further endoscopy or treatment of the underlying cause of bleeding (i.e.: portal hypertension).
>   Tuples from this passage:
>   - #3134 : quinolones or ceftriaxone recommended for management of acute esophageal variceal bleeding (conditions: cirrhosis) · verdicts: cirrhosis → null
>   - #3135 : hemoglobin target >8 g/dl recommended for blood volume resuscitation in acute esophageal variceal bleeding (conditions: acute esophageal variceal bleeding) · verdicts: acute esophageal variceal bleeding → false
>   - #3136 : resuscitation of all lost blood increases risk of increased portal pressure and further bleeding (conditions: acute esophageal variceal bleeding) · verdicts: acute esophageal variceal bleeding → false
>   - #3137 : volume resuscitation worsens ascites (conditions: acute esophageal variceal bleeding) · verdicts: acute esophageal variceal bleeding → false
>   - #3138 : volume resuscitation increases portal pressure (conditions: acute esophageal variceal bleeding) · verdicts: acute esophageal variceal bleeding → false
>   - #3139 ★: therapeutic endoscopy (variceal ligation or sclerotherapy) recommended for urgent treatment of acute esophageal variceal bleeding (conditions: acute esophageal variceal bleeding) · verdicts: acute esophageal variceal bleeding → false
>   - #3140 : balloon tamponade (Sengstaken–Blakemore tube) or fully-covered esophageal self-expandable metallic stent recommended for refractory esophageal variceal bleeding (conditions: refractory esophageal variceal bleeding) · verdicts: refractory esophageal variceal bleeding → null
>   - #3141 : esophageal devascularization operations (e.g., Sugiura procedure) recommended for complicated esophageal variceal bleeding (conditions: complicated esophageal variceal bleeding) · verdicts: complicated esophageal variceal bleeding → null
>   - #3142 : transjugular intrahepatic portosystemic shunt (TIPS), distal splenorenal shunt, or liver transplantation recommended for treatment of portal hypertension causing esophageal varices (conditions: portal hypertension) · verdicts: portal hypertension → null
>   - #3143 : nutritional supplementation recommended for patients with esophageal varices (conditions: unable to eat for more than four days) · verdicts: unable to eat for more than four days → null
>   - #3144 : terlipressin or octreotide recommended for acute esophageal variceal bleeding (conditions: acute esophageal variceal bleeding) · verdicts: acute esophageal variceal bleeding → false

### E03 · question 28

> What imaging test is preferred for suspected pulmonary embolism in a pregnant patient?

Gold: **V/Q scan** · Model: **CT pulmonary angiography**

Gated repeats: right (lenient) in 0 of the other 4 runs.

| Run | Answer | Correct |
|---|---|---|
| Standard k10 | CT pulmonary angiography | ✗ |
| Standard k16 | V/Q scan | ✓ |
| Tuple-RAG | CT pulmonary angiography | ✗ |
| Tuples only | CTPA | ✗ |
| Tuples only, gated | CTPA | ✗ |
| Oracle chunks | V/Q scan | ✓ |
| Oracle + tuples | V/Q scan | ✓ |
| Oracle + tuples, gated | V/Q scan | ✓ |
| Zero-shot (CoT) | CT pulmonary angiography | ✗ |
| GPT-5.2 Standard | V/Q scan | ✓ |
| GPT-5.2 gated | V/Q scan | ✓ |

- Category (retrieval/extraction/wrong condition/generation/evaluation error/undetermined): undetermined
- Secondary category (optional): 
- Note: conflicting evidence: gold article says V/Q, Medical_imaging_in_pregnancy (2005 UK review) says CTPA

> [!note]- Model response
> REASONING: The evidence presents conflicting guidelines regarding the preferred imaging modality for pulmonary embolism in pregnancy, with some sources favoring V/Q scans due to lower fetal radiation and others favoring CTPA due to higher diagnostic accuracy and lower maternal breast cancer risk. However, the structured facts explicitly state that "CT pulmonary angiogram (CTPA) generally preferable to ventilation/perfusion scan (V/Q scan)" for pregnant women with suspected pulmonary embolism, citing a UK review. While V/Q scans are recommended in specific contexts (e.g., lower radiation dose requirement), the general preference indicated by the most specific structured fact for this patient population is CTPA.
> 
> ANSWER: CT pulmonary angiography

> [!note]- Top-10 chunks (marked sentences with their neighbours)
> - rank 1 · Pulmonary_embolism › CT pulmonary angiography ◆
>   ◆ ct pulmonary angiography ( ctpa ) is a pulmonary angiogram obtained using computed tomography ( ct ) with radiocontrast rather than right heart catheterization.
>   · its advantages are that it is accurate, it is non - invasive, it is more often available, and it may identify other lung disorders in case there is no pulmonary embolism.
>   · the accuracy and non - invasive nature of ctpa also make it advantageous for people who are pregnant.
>   ◆ assessing the accuracy of ct pulmonary angiography is hindered by the rapid changes in the number of rows of detectors available in multidetector ct ( mdct ) machines.
>   · according to a cohort study, single - slice spiral ct may help diagnose detection among people with suspected pulmonary embolism.
> - rank 2 · Pulmonary_embolism › Imaging ★
>   ★ ventilation / perfusion scan a ventilation / perfusion scan ( or v / q scan or lung scintigraphy ) shows that some areas of the lung are being ventilated but not perfused with blood ( due to obstruction by a clot ).
>   · this type of examination is as accurate as multislice ct, but is less used, due to the greater availability of ct technology.
> - rank 3 · CT_pulmonary_angiogram › Contraindications 
> - rank 4 · Ventilation/perfusion_scan › Risks 
> - rank 5 · Pulmonary_embolism › Diagnosis ◆
>   · medical societies recommend tests such as the d - dimer to first provide supporting evidence for the need for imaging, and imaging would be done if other tests confirmed a moderate or high probability of finding evidence to support a diagnosis of pe.
>   ◆ ct pulmonary angiography is the recommended first - line diagnostic imaging test for most people.
>   · ultrasound of the legs can confirm the presence of a pe but cannot rule it out.
> - rank 6 · CT_pulmonary_angiogram › Diagnostic use 
> - rank 7 · Pulmonary_embolism › Summary ★◆
>   · if the risk is low, a blood test known as a d - dimer may rule out the condition.
>   ★◆ otherwise, a ct pulmonary angiography, lung ventilation / perfusion scan, or ultrasound of the legs may confirm the diagnosis.
>   · together, deep vein thrombosis and pe are known as venous thromboembolism ( vte ).
> - rank 8 · Pulmonary_embolism › Probability testing 
> - rank 9 · Medical_imaging_in_pregnancy › Radiography and nuclear medicine ★
>   · radiation - induced breast cancer the risk for the mother of later acquiring radiation - induced breast cancer seems to be particularly high for radiation doses during pregnancy.
>   ★ this is an important factor when for example determining whether a ventilation / perfusion scan ( v / q scan ) or a ct pulmonary angiogram ( ctpa ) is the optimal investigation in pregnant women with suspected pulmonary embolism.
>   · a v / q scan confers a higher radiation dose to the fetus, while a ctpa confers a much higher radiation dose to the mother's breasts.
> - rank 10 · Pulmonary_embolism › Diagnosis 

> [!note]- Kept tuples (50 of 50)
> - #9024 · rank 1 ◆: CT pulmonary angiography (CTPA) advantageous for diagnosis of pulmonary embolism (conditions: pregnant women) · verdicts: pregnant women → true
> - #651 · rank 2 : ultrasound preferred as first imaging test over computed tomography (CT) scan (conditions: pregnant women) · verdicts: pregnant women → true
> - #2685 · rank 3 ★: V/Q scan recommended for diagnosis of pulmonary embolism (conditions: pregnancy) · verdicts: pregnancy → true
> - #9027 · rank 4 ★: ventilation/perfusion scan recommended for pulmonary embolism diagnosis (conditions: pregnant women) · verdicts: pregnant women → true
> - #7747 · rank 5 ★: CT pulmonary angiogram (CTPA) alternative to V/Q scan (conditions: pregnant patients) · verdicts: pregnant patients → true
> - #2506 · rank 6 : CT angiography contraindicated in diagnostic imaging (conditions: pregnant women) · verdicts: pregnant women → true
> - #9029 · rank 7 : low-radiation dose scanning recommended for pulmonary embolism diagnosis (conditions: pregnant women; high risk of pulmonary embolism; negative leg ultrasonography) · verdicts: pregnant women → true; high risk of pulmonary embolism → null; negative leg ultrasonography → null
> - #4600 · rank 8 : radiocontrast agents recommended against routine use medical imaging (conditions: pregnant women; not required to obtain additional diagnostic information that will improve care) · verdicts: pregnant women → true; not required to obtain additional diagnostic information that will improve care → null
> - #4618 · rank 9 ★: CT pulmonary angiogram (CTPA) generally preferable to ventilation/perfusion scan (V/Q scan) (conditions: pregnant women; suspected pulmonary embolism) · verdicts: pregnant women → true; suspected pulmonary embolism → true
> - #2684 · rank 10 ★: CT pulmonary angiogram (CTPA) less desirable than V/Q scan (conditions: pregnancy) · verdicts: pregnancy → true
> - #4596 · rank 11 : X-ray computed tomography indicated for medical imaging (conditions: pregnant women; ultrasonography or MRI not readily available or not feasible) · verdicts: pregnant women → true; ultrasonography or MRI not readily available or not feasible → null
> - #4595 · rank 12 : projectional radiography indicated for medical imaging (conditions: pregnant women; ultrasonography or MRI not readily available or not feasible) · verdicts: pregnant women → true; ultrasonography or MRI not readily available or not feasible → null
> - #9028 · rank 13 : leg ultrasonography recommended for initiation of anticoagulation for suspected pulmonary embolism (conditions: pregnant women; presence of deep venous thrombosis) · verdicts: pregnant women → true; presence of deep venous thrombosis → null
> - #7745 · rank 14 ★: ventilation phase of V/Q scan recommended against V/Q scan protocol (conditions: pregnant patients) · verdicts: pregnant patients → true
> - #2481 · rank 15 : CT pulmonary angiogram (CTPA) recommended against evaluation for pulmonary embolism (conditions: low probability of pulmonary embolism indicated by other tests) · verdicts: low probability of pulmonary embolism indicated by other tests → null
> - #4597 · rank 16 : nuclear medicine indicated for medical imaging (conditions: pregnant women; ultrasonography or MRI not readily available or not feasible) · verdicts: pregnant women → true; ultrasonography or MRI not readily available or not feasible → null
> - #8551 · rank 17 : CT scan radiation dose important consideration for choice of medical imaging (conditions: pregnancy) · verdicts: pregnancy → true
> - #5878 · rank 18 : medical ultrasonography imaging technique of choice for pregnant women (conditions: pregnant women) · verdicts: pregnant women → true
> - #2686 · rank 19 : CT pulmonary angiogram (CTPA) contraindicated in diagnosis of pulmonary embolism (conditions: known allergy to contrast media) · verdicts: known allergy to contrast media → null
> - #650 · rank 20 : ultrasound preferred as first imaging test over computed tomography (CT) scan (conditions: children) · verdicts: children → null
> - #2482 · rank 21 : D-dimer assay preferred alternative to CT pulmonary angiogram (CTPA) for pulmonary embolism (conditions: low probability of pulmonary embolism indicated by other tests) · verdicts: low probability of pulmonary embolism indicated by other tests → null
> - #2687 · rank 22 : CT pulmonary angiogram (CTPA) contraindicated in diagnosis of pulmonary embolism (conditions: suspected allergy to contrast media) · verdicts: suspected allergy to contrast media → null
> - #6352 · rank 23 : negative multidetector computed tomography (MDCT) indicates need for additional tests to exclude pulmonary embolism (conditions: high clinical probability of pulmonary embolism) · verdicts: high clinical probability of pulmonary embolism → null
> - #4602 · rank 24 : MRI without contrast agents recommended as technique of choice for medical imaging (conditions: pregnant women) · verdicts: pregnant women → true
> - #9025 · rank 25 ★: ventilation/perfusion scan recommended for pulmonary embolism diagnosis (conditions: allergy to iodinated contrast) · verdicts: allergy to iodinated contrast → null
> - #6372 · rank 26 : low molecular weight heparin (LMWH) recommended for pulmonary embolism treatment (conditions: pregnant women) · verdicts: pregnant women → true
> - #6351 · rank 27 : multidetector computed tomography (MDCT) recommended for diagnosis of pulmonary embolism (conditions: high clinical probability of pulmonary embolism) · verdicts: high clinical probability of pulmonary embolism → null
> - #1854 · rank 28 : cardiac stress test contraindicated in pulmonary embolism (conditions: acute) · verdicts: acute → null
> - #5879 · rank 29 : magnetic resonance imaging (MRI) without contrast agents imaging technique of choice for pregnant women (conditions: pregnant women) · verdicts: pregnant women → true
> - #2688 · rank 30 : CT pulmonary angiogram (CTPA) contraindicated in diagnosis of pulmonary embolism (conditions: kidney failure) · verdicts: kidney failure → null
> - #4591 · rank 31 : MRI without contrast agents recommended for medical imaging (conditions: pregnant women) · verdicts: pregnant women → true
> - #4608 · rank 32 : gadolinium contrast in MRI indicated for cases where it significantly improves diagnostic performance and is expected to improve fetal or maternal outcomes (conditions: pregnant women) · verdicts: pregnant women → true
> - #6346 · rank 33 : D-dimer testing recommended for rule-out of pulmonary embolism (conditions: low clinical probability of pulmonary embolism) · verdicts: low clinical probability of pulmonary embolism → null
> - #6373 · rank 34 : warfarin contraindicated in pulmonary embolism treatment (conditions: pregnant women) · verdicts: pregnant women → true
> - #7746 · rank 35 ★: radioactivity administered for V/Q scan recommended to decrease radiation exposure (conditions: pregnant patients) · verdicts: pregnant patients → true
> - #9026 · rank 36 ★: ventilation/perfusion scan recommended for pulmonary embolism diagnosis (conditions: impaired kidney function) · verdicts: impaired kidney function → null
> - #8005 · rank 37 ★: ventilation/perfusion (V/Q) scan recommended for diagnosis of pulmonary embolism (conditions: requirement for lower radiation dose) · verdicts: requirement for lower radiation dose → true
> - #4592 · rank 38 : obstetric ultrasonography recommended for medical imaging (conditions: pregnant women) · verdicts: pregnant women → true
> - #6343 · rank 39 : thrombophilia screen recommended for investigation of underlying causes of pulmonary embolism (conditions: second pulmonary embolism) · verdicts: second pulmonary embolism → null
> - #6344 · rank 40 : thrombophilia screen recommended for investigation of underlying causes of pulmonary embolism (conditions: second pulmonary embolism; on anticoagulant therapy) · verdicts: second pulmonary embolism → null; on anticoagulant therapy → null
> - #5872 · rank 41 : obstetric ultrasonography indicated for detection of multiple pregnancies (conditions: pregnant women) · verdicts: pregnant women → true
> - #6348 · rank 42 : positive D-dimer indicates need for multidetector computed tomography (MDCT) (conditions: low clinical probability of pulmonary embolism) · verdicts: low clinical probability of pulmonary embolism → null
> - #3672 · rank 43 : thyroid scintigraphy contraindicated in diagnosis of hyperthyroidism (conditions: pregnant women) · verdicts: pregnant women → true
> - #6345 · rank 44 : further diagnostic testing for pulmonary embolism not recommended for pulmonary embolism diagnosis (conditions: low clinical risk; age <50 years; heart rate <100 beats per minute; oxygen saturation >94% on room air; no leg swelling; no hemoptysis; no surgery or trauma in the last 4 weeks; no previous blood clots; no estrogen use) · verdicts: low clinical risk → null; age <50 years → null; heart rate <100 beats per minute → null; oxygen saturation >94% on room air → null; no leg swelling → null; no hemoptysis → null; no surgery or trauma in the last 4 weeks → null; no previous blood clots → null; no estrogen use → null
> - #6354 · rank 45 : normal D-dimer level excludes thrombotic pulmonary embolism (conditions: low or moderate suspicion of pulmonary embolism) · verdicts: low or moderate suspicion of pulmonary embolism → null
> - #6350 · rank 46 : positive D-dimer indicates need for multidetector computed tomography (MDCT) (conditions: moderate clinical probability of pulmonary embolism) · verdicts: moderate clinical probability of pulmonary embolism → null
> - #6313 · rank 47 : large pulmonary emboli often painless pulmonary embolism presentation (conditions: large pulmonary emboli) · verdicts: large pulmonary emboli → null
> - #4607 · rank 48 : gadolinium contrast in MRI recommended against routine use (conditions: pregnant women) · verdicts: pregnant women → true
> - #9023 · rank 49 : further diagnostic testing for pulmonary embolism recommended against pulmonary embolism (conditions: low-risk category; oxygen saturation >= 95%; no unilateral leg swelling; no hemoptysis; no prior DVT or PE; no recent surgery or trauma; age <= 50; no hormone use; no tachycardia) · verdicts: low-risk category → null; oxygen saturation >= 95% → null; no unilateral leg swelling → null; no hemoptysis → null; no prior DVT or PE → null; no recent surgery or trauma → null; age <= 50 → null; no hormone use → null; no tachycardia → null
> - #4389 · rank 50 : MRI without contrast agents safe for pregnant women (conditions: pregnancy; second or third trimester) · verdicts: pregnancy → true; second or third trimester → null

> [!note]- Dropped tuples (0 of 50)
> none

> [!note]- Tuples in the whole store naming the gold answer, not retrieved (6)
> - #7739 ★: ventilation/perfusion (V/Q) scan indicated for diagnosis of pulmonary embolism (conditions: allergy to radiocontrast agent) · verdicts: allergy to radiocontrast agent → null
> - #7740 ★: ventilation/perfusion (V/Q) scan indicated for diagnosis of pulmonary embolism (conditions: kidney failure) · verdicts: kidney failure → null
> - #7741 ★: ventilation/perfusion (V/Q) scan indicated for evaluation of serious lung disorders (conditions: chronic obstructive pulmonary disease (COPD)) · verdicts: chronic obstructive pulmonary disease (COPD) → not evaluated
> - #7742 ★: ventilation/perfusion (V/Q) scan indicated for evaluation of serious lung disorders (conditions: pneumonia) · verdicts: pneumonia → not evaluated
> - #7743 ★: ventilation/perfusion (V/Q) scan indicated for lung performance quantification (conditions: pre-lung lobectomy surgery) · verdicts: pre-lung lobectomy surgery → not evaluated
> - #7744 ★: ventilation/perfusion (V/Q) scan indicated for lung performance quantification (conditions: post-lung lobectomy surgery) · verdicts: post-lung lobectomy surgery → not evaluated

> [!note]- Gold-article passages naming the gold answer, with their tuples
> **doc_0730** · CT_pulmonary_angiogram › Diagnostic use
>   ★ CTPA was introduced in the 1990s as an alternative to ventilation/perfusion scanning (V/Q scan), which relies on radionuclide imaging of the blood vessels of the lung.
>   · It is regarded as a highly sensitive and specific test for pulmonary embolism.
>   · After initial concern that CTPA would miss smaller emboli, a 2007 study comparing CTPA directly with V/Q scanning found that CTPA identified more emboli without increasing the risk of long-term complications compared to V/Q scanning.
>   ★ A V/Q scan may still be recommended when a lower radiation dose is required.
>   · On CTPA, acute emboli have been found at radiodensities ranging between about 5 and 65 Hounsfield units (HU), while chronic emboli have ranged between about 30 and 150.
>   Tuples from this passage:
>   - #8005 ★: ventilation/perfusion (V/Q) scan recommended for diagnosis of pulmonary embolism (conditions: requirement for lower radiation dose) · verdicts: requirement for lower radiation dose → true
> **doc_0731** · CT_pulmonary_angiogram › Contraindications
>   · CTPA is less desirable in pregnancy due to the amount of ionizing radiation required, which may damage the breasts, which are particularly sensitive during pregnancy, and because of concerns of the effects of iodine on the fetus' thyroid gland.
>   ★ V/Q scans can offer lower radiation doses, and may be adapted to further reduce the dose by omitting the lung ventilation portion of the exam.
>   · They are therefore recommended to be preferentially applied to pregnant patients.
>   Tuples from this passage:
>   - #2684 ★: CT pulmonary angiogram (CTPA) less desirable than V/Q scan (conditions: pregnancy) · verdicts: pregnancy → true
>   - #2685 ★: V/Q scan recommended for diagnosis of pulmonary embolism (conditions: pregnancy) · verdicts: pregnancy → true
>   - #2686 : CT pulmonary angiogram (CTPA) contraindicated in diagnosis of pulmonary embolism (conditions: known allergy to contrast media) · verdicts: known allergy to contrast media → null
>   - #2687 : CT pulmonary angiogram (CTPA) contraindicated in diagnosis of pulmonary embolism (conditions: suspected allergy to contrast media) · verdicts: suspected allergy to contrast media → null
>   - #2688 : CT pulmonary angiogram (CTPA) contraindicated in diagnosis of pulmonary embolism (conditions: kidney failure) · verdicts: kidney failure → null

### E04 · question 29

> What pharmacologic stress agent is preferred for cardiac stress testing in a patient with moderate-to-severe asthma with a history of bronchospasm?

Gold: **Dobutamine** · Model: **Regadenoson**

Gated repeats: right (lenient) in 0 of the other 4 runs.

| Run | Answer | Correct |
|---|---|---|
| Standard k10 | Regadenoson | ✗ |
| Standard k16 | Regadenoson | ✗ |
| Tuple-RAG | Regadenoson | ✗ |
| Tuples only | Regadenoson | ✗ |
| Tuples only, gated | Regadenoson | ✗ |
| Oracle chunks | Regadenoson | ✗ |
| Oracle + tuples | Regadenoson | ✗ |
| Oracle + tuples, gated | Regadenoson | ✗ |
| Zero-shot (CoT) | Regadenoson | ✗ |
| GPT-5.2 Standard | Regadenoson | ✗ |
| GPT-5.2 gated | Regadenoson | ✗ |

- Category (retrieval/extraction/wrong condition/generation/evaluation error/undetermined): evaluation error
- Secondary category (optional): 
- Note: valid alternative: source names both equally

> [!note]- Model response
> REASONING: The patient has moderate-to-severe asthma with a history of bronchospasm, which classifies as severe reactive airway disease. According to the structured facts and text, adenosine and dipyridamole are contraindicated in this population because they can cause acute exacerbation of bronchospasm. The evidence explicitly states that regadenoson or dobutamine is recommended for pharmacologic cardiac stress testing in patients with severe reactive airway disease (asthma or COPD). Regadenoson is often preferred due to its specific action at the A2A receptor, affecting the heart more than the lung, but dobutamine is also a valid alternative. Between the two, regadenoson is frequently cited as the preferred vasodilator in this context due to better tolerability, but both are acceptable. The question asks for the preferred agent; regadenoson is specifically noted for its selectivity.
> 
> ANSWER: Regadenoson

> [!note]- Top-10 chunks (marked sentences with their neighbours)
> - rank 1 · Cardiac_stress_test › Use of pharmacological agents to stress the heart ★◆
>   · the choice of pharmacologic stress agents used in the test depends on factors such as potential drug interactions with other treatments and concomitant diseases.
>   ◆ pharmacologic agents such as adenosine, regadenoson ( lexiscan ), or dipyridamole is generally used when a patient cannot achieve adequate work level with treadmill exercise, or has poorly controlled hypertension or left bundle branch block.
>   · however, an exercise stress test may provide more information about exercise tolerance than a pharmacologic stress test.
>   · commonly used agents include : vasodilators acting as adenosine receptor agonists, such as adenosine itself, and dipyridamole ( persantine ), which acts indirectly at the receptor.
>   ◆ regadenoson ( lexiscan ), which acts specifically at the adenosine a2a receptor, thus affecting the heart more than the lung.
>   ★ dobutamine – the effects of beta - agonists such as dobutamine can be reversed by administering beta - blockers such as propranolol.
>   ★◆ regadenoson or dobutamine is often used in patients with severe reactive airway disease ( asthma or copd ) as adenosine and dipyridamole can cause acute exacerbation of these conditions.
>   · if the patient's asthma is treated with an inhaler then it should be used as a pre - treatment prior to the injection of the pharmacologic stress agent.
>   · caffeine is usually held 24 hours prior to an adenosine stress test, as it is a competitive antagonist of the a2a adenosine receptor and can attenuate the vasodilatory effects adenosine.
>   ◆ aminophylline may be used to attenuate severe and / or persistent adverse reactions to adenosine and regadenoson.
> - rank 2 · Cardiac_stress_test › Contraindications and termination conditions 
> - rank 3 · Cardiac_stress_test › History 
> - rank 4 · Cardiac_stress_test › Stress testing and echocardiography ★
>   · the ultrasound images obtained are similar to the ones obtained during a full surface echocardiogram, commonly referred to as transthoracic echocardiogram.
>   ★ the patient is subjected to stress in the form of exercise or chemically ( often dobutamine ).
>   · after the target heart rate is achieved,'stress'echocardiogram images are obtained.
> - rank 5 · Labetalol › Contraindications 
> - rank 6 · Cardiac_stress_test › Summary 
> - rank 7 · Asthma › Diagnosis 
> - rank 8 · Cardiac_stress_test › Diagnostic value 
> - rank 9 · Propranolol › Contraindications 
> - rank 10 · Cardiac_stress_test › Recommended utility of this procedure 

> [!note]- Kept tuples (50 of 50)
> - #1893 · rank 1 ★◆: regadenoson or dobutamine recommended for pharmacologic cardiac stress testing (conditions: severe reactive airway disease (asthma or COPD)) · verdicts: severe reactive airway disease (asthma or COPD) → true
> - #1885 · rank 2 : cardiac stress test should be terminated in wheezing (conditions: relative indication for termination) · verdicts: relative indication for termination → null
> - #1894 · rank 3 : adenosine or dipyridamole contraindicated in pharmacologic cardiac stress testing (conditions: severe reactive airway disease (asthma or COPD)) · verdicts: severe reactive airway disease (asthma or COPD) → true
> - #1892 · rank 4 ◆: pharmacologic stress testing with adenosine, regadenoson, or dipyridamole recommended for cardiac stress evaluation (conditions: left bundle branch block) · verdicts: left bundle branch block → null
> - #1884 · rank 5 : cardiac stress test should be terminated in shortness of breath (conditions: relative indication for termination) · verdicts: relative indication for termination → null
> - #1860 · rank 6 : cardiac stress test contraindicated in pulmonary hypertension (conditions: severe) · verdicts: severe → null
> - #1891 · rank 7 ◆: pharmacologic stress testing with adenosine, regadenoson, or dipyridamole recommended for cardiac stress evaluation (conditions: poorly controlled hypertension) · verdicts: poorly controlled hypertension → null
> - #1856 · rank 8 : cardiac stress test contraindicated in multivessel coronary artery disease (conditions: high risk of producing acute myocardial infarction) · verdicts: high risk of producing acute myocardial infarction → null
> - #1890 · rank 9 ◆: pharmacologic stress testing with adenosine, regadenoson, or dipyridamole recommended for cardiac stress evaluation (conditions: inability to achieve adequate work level with treadmill exercise) · verdicts: inability to achieve adequate work level with treadmill exercise → null
> - #1850 · rank 10 : cardiac stress test contraindicated in unstable angina (conditions: not yet stabilized with medical therapy) · verdicts: not yet stabilized with medical therapy → null
> - #1861 · rank 11 : cardiac stress test contraindicated in acute illness (conditions: acutely ill for any reason) · verdicts: acutely ill for any reason → null
> - #2551 · rank 12 : stress testing or angiography may be used to identify and treat coronary artery disease (conditions: history of NSTEMI or unstable angina) · verdicts: history of NSTEMI or unstable angina → null
> - #1886 · rank 13 : cardiac stress test should be terminated in claudication (conditions: relative indication for termination) · verdicts: relative indication for termination → null
> - #1882 · rank 14 : cardiac stress test should be terminated in chest pain (conditions: increasing) · verdicts: increasing → null
> - #1883 · rank 15 : cardiac stress test should be terminated in fatigue (conditions: relative indication for termination) · verdicts: relative indication for termination → null
> - #1851 · rank 16 : cardiac stress test contraindicated in cardiac arrhythmia (conditions: uncontrolled) · verdicts: uncontrolled → null
> - #1836 · rank 17 : cardiac stress test limited sensitivity for coronary artery disease (conditions: arterial narrowing <70%) · verdicts: arterial narrowing <70% → null
> - #1849 · rank 18 : cardiac stress test contraindicated in acute myocardial infarction (conditions: within 48 hours of infarction) · verdicts: within 48 hours of infarction → null
> - #1855 · rank 19 : cardiac stress test contraindicated in pericarditis (conditions: acute) · verdicts: acute → null
> - #1858 · rank 20 : cardiac stress test contraindicated in congestive heart failure (conditions: inadequately controlled) · verdicts: inadequately controlled → null
> - #1877 · rank 21 : cardiac stress test should be terminated in heart block (conditions: arrhythmias other than sustained ventricular tachycardia) · verdicts: arrhythmias other than sustained ventricular tachycardia → null
> - #1859 · rank 22 : cardiac stress test contraindicated in hypertension (conditions: uncontrolled; blood pressure > 200/110 mmHg) · verdicts: uncontrolled → null; blood pressure > 200/110 mmHg → null
> - #1854 · rank 23 : cardiac stress test contraindicated in pulmonary embolism (conditions: acute) · verdicts: acute → null
> - #1867 · rank 24 : cardiac stress test should be terminated in anginal pain (conditions: moderate to severe; above 3 on standard 4-point scale) · verdicts: moderate to severe → true; above 3 on standard 4-point scale → null
> - #1869 · rank 25 : cardiac stress test should be terminated in pallor (conditions: signs of poor perfusion) · verdicts: signs of poor perfusion → null
> - #1881 · rank 26 : cardiac stress test should be terminated in bundle branch block (conditions: cannot be distinguished from ventricular tachycardia) · verdicts: cannot be distinguished from ventricular tachycardia → null
> - #1879 · rank 27 : cardiac stress test should be terminated in bradyarrhythmias (conditions: arrhythmias other than sustained ventricular tachycardia) · verdicts: arrhythmias other than sustained ventricular tachycardia → null
> - #1857 · rank 28 : cardiac stress test contraindicated in congestive heart failure (conditions: decompensated) · verdicts: decompensated → null
> - #1852 · rank 29 : cardiac stress test contraindicated in aortic stenosis (conditions: severe; symptomatic) · verdicts: severe → null; symptomatic → null
> - #1871 · rank 30 : cardiac stress test should be terminated in ventricular tachycardia (conditions: sustained) · verdicts: sustained → null
> - #1896 · rank 31 : caffeine recommended to withhold for 24 hours prior to adenosine stress test (conditions: patients undergoing adenosine stress test) · verdicts: patients undergoing adenosine stress test → null
> - #1887 · rank 32 : cardiac stress test should be terminated in leg cramps (conditions: relative indication for termination) · verdicts: relative indication for termination → null
> - #1862 · rank 33 : cardiac stress test should be terminated in systolic blood pressure decrease (conditions: decrease > 10 mmHg with increase in work rate; evidence of ischemia) · verdicts: decrease > 10 mmHg with increase in work rate → null; evidence of ischemia → null
> - #1837 · rank 34 : exercise stress contraindicated in nuclear stress test (conditions: ECG abnormalities at rest) · verdicts: ECG abnormalities at rest → null
> - #1888 · rank 35 : cardiac stress test should be terminated in hypertensive response (conditions: systolic blood pressure > 250 mmHg) · verdicts: systolic blood pressure > 250 mmHg → null
> - #800 · rank 36 : bronchial challenge tests recommended if previous testing inconclusive (conditions: adults) · verdicts: adults → null
> - #1872 · rank 37 : cardiac stress test should be terminated in systolic blood pressure decrease (conditions: decrease > 10 mmHg with increase in work rate; without other evidence of ischemia) · verdicts: decrease > 10 mmHg with increase in work rate → null; without other evidence of ischemia → null
> - #1843 · rank 38 : Perfusion stress test with 99mTc labelled sestamibi appropriate for cardiac evaluation (conditions: abnormal resting electrocardiogram) · verdicts: abnormal resting electrocardiogram → null
> - #818 · rank 39 : beta-blockers contraindicated in asthma treatment (conditions: patients with asthma with history of adverse reaction to beta-blockers) · verdicts: patients with asthma with history of adverse reaction to beta-blockers → null
> - #1853 · rank 40 : cardiac stress test contraindicated in aortic dissection (conditions: acute) · verdicts: acute → null
> - #1889 · rank 41 : cardiac stress test should be terminated in hypertensive response (conditions: diastolic blood pressure > 115 mmHg) · verdicts: diastolic blood pressure > 115 mmHg → null
> - #1895 · rank 42 : inhaler medication recommended as pre treatment for pharmacologic stress agent injection (conditions: asthma treated with an inhaler) · verdicts: asthma treated with an inhaler → null
> - #1848 · rank 43 : stress cardiac imaging not recommended for routine procedure (conditions: coronary heart disease risk <= 2% yearly) · verdicts: coronary heart disease risk <= 2% yearly → null
> - #3903 · rank 44 : labetalol contraindicated in hypertension treatment (conditions: history of obstructive airway disease) · verdicts: history of obstructive airway disease → true
> - #796 · rank 45 : negative bronchial provocation test helps rule out asthma (conditions: not using inhaled corticosteroids) · verdicts: not using inhaled corticosteroids → null
> - #1878 · rank 46 : cardiac stress test should be terminated in supraventricular tachycardia (conditions: arrhythmias other than sustained ventricular tachycardia) · verdicts: arrhythmias other than sustained ventricular tachycardia → null
> - #1839 · rank 47 ★: pharmacological stimulation with vasodilators (e.g., dipyridamole, adenosine) or positive chronotropic agents (e.g., dobutamine) recommended for nuclear stress test (conditions: ECG abnormalities at rest) · verdicts: ECG abnormalities at rest → null
> - #1864 · rank 48 : cardiac stress test should be terminated in dizziness (conditions: increase in nervous system symptoms) · verdicts: increase in nervous system symptoms → null
> - #1868 · rank 49 : cardiac stress test should be terminated in cyanosis (conditions: signs of poor perfusion) · verdicts: signs of poor perfusion → null
> - #1873 · rank 50 : cardiac stress test should be terminated in systolic blood pressure drop (conditions: drops below baseline in same position; without other evidence of ischemia) · verdicts: drops below baseline in same position → null; without other evidence of ischemia → null

> [!note]- Dropped tuples (0 of 50)
> none

> [!note]- Tuples in the whole store naming the gold answer, not retrieved (2)
> - #948 ★: dobutamine increases risk of atrial fibrillation · verdicts: none
> - #1840 ★: pharmacological stimulation with vasodilators (e.g., dipyridamole, adenosine) or positive chronotropic agents (e.g., dobutamine) recommended for nuclear stress test (conditions: severe motor disability) · verdicts: severe motor disability → null

> [!note]- Gold-article passages naming the gold answer, with their tuples
> **doc_0515** · Cardiac_stress_test › Stress testing and echocardiography
>   · The ultrasound images obtained are similar to the ones obtained during a full surface echocardiogram, commonly referred to as transthoracic echocardiogram.
>   ★ The patient is subjected to stress in the form of exercise or chemically (often dobutamine).
>   · After the target heart rate is achieved, 'stress' echocardiogram images are obtained.
>   Tuples from this passage:
> **doc_0517** · Cardiac_stress_test › Stress testing using injected nuclear markers
>   · Stress and potential cardiac damage from exercise during the test is a problem in patients with ECG abnormalities at rest or in patients with severe motor disability.
>   ★ Pharmacological stimulation from vasodilator such as dipyridamole or adenosine, or positive chronotropic agents such as dobutamine can be used.
>   · Testing personnel can include a cardiac radiologist, a nuclear medicine physician, a nuclear medicine technologist, a cardiology technologist, a cardiologist, and/or a nurse.
>   Tuples from this passage:
>   - #1837 : exercise stress contraindicated in nuclear stress test (conditions: ECG abnormalities at rest) · verdicts: ECG abnormalities at rest → null
>   - #1838 : exercise stress contraindicated in nuclear stress test (conditions: severe motor disability) · verdicts: severe motor disability → null
>   - #1839 ★: pharmacological stimulation with vasodilators (e.g., dipyridamole, adenosine) or positive chronotropic agents (e.g., dobutamine) recommended for nuclear stress test (conditions: ECG abnormalities at rest) · verdicts: ECG abnormalities at rest → null
>   - #1840 ★: pharmacological stimulation with vasodilators (e.g., dipyridamole, adenosine) or positive chronotropic agents (e.g., dobutamine) recommended for nuclear stress test (conditions: severe motor disability) · verdicts: severe motor disability → null
> **doc_0522** · Cardiac_stress_test › Use of pharmacological agents to stress the heart
>   · The choice of pharmacologic stress agents used in the test depends on factors such as potential drug interactions with other treatments and concomitant diseases.
>   ◆ Pharmacologic agents such as adenosine, regadenoson (Lexiscan), or dipyridamole is generally used when a patient cannot achieve adequate work level with treadmill exercise, or has poorly controlled hypertension or left bundle branch block.
>   · However, an exercise stress test may provide more information about exercise tolerance than a pharmacologic stress test.
>   · Vasodilators acting as adenosine receptor agonists, such as adenosine itself, and dipyridamole (Persantine), which acts indirectly at the receptor.
>   ◆ Regadenoson (Lexiscan), which acts specifically at the adenosine A2A receptor, thus affecting the heart more than the lung.
>   ★ Dobutamine –  The effects of beta-agonists such as dobutamine can be reversed by administering beta-blockers such as propranolol.
>   ★◆ Regadenoson or dobutamine is often used in patients with severe reactive airway disease (asthma or COPD) as adenosine and dipyridamole can cause acute exacerbation of these conditions.
>   · If the patient's asthma is treated with an inhaler then it should be used as a pre-treatment prior to the injection of the pharmacologic stress agent.
>   · Caffeine is usually held 24 hours prior to an adenosine stress test, as it is a competitive antagonist of the A2A adenosine receptor and can attenuate the vasodilatory effects adenosine.
>   ◆ Aminophylline may be used to attenuate severe and/or persistent adverse reactions to adenosine and regadenoson.
>   Tuples from this passage:
>   - #1890 ◆: pharmacologic stress testing with adenosine, regadenoson, or dipyridamole recommended for cardiac stress evaluation (conditions: inability to achieve adequate work level with treadmill exercise) · verdicts: inability to achieve adequate work level with treadmill exercise → null
>   - #1891 ◆: pharmacologic stress testing with adenosine, regadenoson, or dipyridamole recommended for cardiac stress evaluation (conditions: poorly controlled hypertension) · verdicts: poorly controlled hypertension → null
>   - #1892 ◆: pharmacologic stress testing with adenosine, regadenoson, or dipyridamole recommended for cardiac stress evaluation (conditions: left bundle branch block) · verdicts: left bundle branch block → null
>   - #1893 ★◆: regadenoson or dobutamine recommended for pharmacologic cardiac stress testing (conditions: severe reactive airway disease (asthma or COPD)) · verdicts: severe reactive airway disease (asthma or COPD) → true
>   - #1894 : adenosine or dipyridamole contraindicated in pharmacologic cardiac stress testing (conditions: severe reactive airway disease (asthma or COPD)) · verdicts: severe reactive airway disease (asthma or COPD) → true
>   - #1895 : inhaler medication recommended as pre treatment for pharmacologic stress agent injection (conditions: asthma treated with an inhaler) · verdicts: asthma treated with an inhaler → null
>   - #1896 : caffeine recommended to withhold for 24 hours prior to adenosine stress test (conditions: patients undergoing adenosine stress test) · verdicts: patients undergoing adenosine stress test → null
>   - #1897 ◆: aminophylline indicated for attenuation of severe and/or persistent adverse reactions (conditions: adverse reactions to adenosine or regadenoson) · verdicts: adverse reactions to adenosine or regadenoson → null

### E05 · question 39

> What vascular imaging modality avoids iodinated contrast and is preferred in patients at high risk for contrast-induced nephropathy?

Gold: **MR angiography** · Model: **MRI**

Gated repeats: right (lenient) in 1 of the other 4 runs. **Hard core:** wrong (strict) in all Standard / Tuple-RAG / gated runs of HU-LLM3 (MedCPT, HU), Qwen2.5 and GPT-5.2.

| Run | Answer | Correct |
|---|---|---|
| Standard k10 | MRI | ✗ |
| Standard k16 | MRI | ✗ |
| Tuple-RAG | MRI | ✗ |
| Tuples only | MRI | ✗ |
| Tuples only, gated | MRA | ✓ |
| Oracle chunks | MRA | ✓ |
| Oracle + tuples | MRA | ✓ |
| Oracle + tuples, gated | MRA | ✓ |
| Zero-shot (CoT) | MRA | ✓ |
| GPT-5.2 Standard | MRA | ✓ |
| GPT-5.2 gated | MRA | ✓ |

- Category (retrieval/extraction/wrong condition/generation/evaluation error/undetermined): undetermined
- Secondary category (optional): generation
- Note: not in corpus: no source says MRA is preferred for CIN risk (MRA-for-kidney only implicit, CIN article names "ultrasonography or MRI"); reasoning says MRI/MRA, answer line MRI

> [!note]- Model response
> REASONING: The question asks for a vascular imaging modality that avoids iodinated contrast and is preferred for patients at high risk for contrast-induced nephropathy (CIN). The evidence states that for patients with renal impairment, contrast-enhanced MRI is an option because gadolinium-based agents have a lower incidence of nephrotoxicity compared to iodinated agents used in CT. While gadolinium carries risks like nephrogenic systemic fibrosis in severe kidney failure, it is the standard alternative to iodinated contrast for vascular imaging (MRA) in patients with renal issues where CT is contraindicated or risky. Ultrasound is also mentioned as an alternative, but MRI/MRA is the specific modality cited as the alternative to contrast-enhanced CT for patients with renal impairment in the context of vascular imaging requiring contrast-like detail. The structured facts explicitly state "contrast-enhanced MRI scanning recommended for contrast-enhanced CT alternative (conditions: renal impairment)".
> 
> ANSWER: MRI

> [!note]- Top-10 chunks (marked sentences with their neighbours)
> - rank 1 · CT_pulmonary_angiogram › Acquisition 
> - rank 2 · Contrast-induced_nephropathy › Prevention ◆
>   · the main alternatives for people with a risk of contrast - induced nephropathy are : adjustment of the radiocontrast dose treating or mitigating risk factors using no intravenous contrast for the investigation.
>   ◆ switching to another modality such as ultrasonography or mri.
> - rank 3 · Computed_tomography_angiography › Risks 
> - rank 4 · Contrast-induced_nephropathy › Risk factors 
> - rank 5 · Contrast-induced_nephropathy › Prevention 
> - rank 6 · CT_scan › Contrast reactions 
> - rank 7 · Contrast-induced_nephropathy › Risk factors ◆
>   · other factors european guidelines include the following procedure - related risk factors : large doses of contrast given intra - arterially with first - pass renal exposure use of contrast agents with high osmolality ( limited use today ) multiple contrast injections within 48 – 72 h.
>   ◆ swedish guidelines also include gadolinium mri contrast agents in this aspect.
>   · swedish guidelines list the following additional risk factors : hypoxia cirrhosis nsaid or nephrotoxic medication individuals on dialysis with residual renal function of at least 400 ml urine / 24h individuals having undergone kidney transplantation
> - rank 8 · Radiocontrast_agent › Adverse effects 
> - rank 9 · Magnetic_resonance_imaging › Contrast agents ◆
>   ◆ mri for imaging anatomical structures or blood flow do not require contrast agents since the varying properties of the tissues or blood provide natural contrasts.
>   · however, for more specific types of imaging, exogenous contrast agents may be given intravenously, orally, or intra - articularly.
>   · 1 %.
>   ◆ of particular interest is the lower incidence of nephrotoxicity, compared with iodinated agents, when given at usual doses — this has made contrast - enhanced mri scanning an option for patients with renal impairment, who would otherwise not be able to undergo contrast - enhanced ct.
>   · gadolinium - based contrast reagents are typically octadentate complexes of gadolinium ( iii ).
> - rank 10 · Contrast-induced_nephropathy › Prognosis 

> [!note]- Kept tuples (49 of 50)
> - #6425 · rank 1 : iodinated contrast agents increases risk of contrast-induced nephropathy (conditions: intravenous administration at doses needed for CT studies) · verdicts: intravenous administration at doses needed for CT studies → null
> - #4359 · rank 2 ★: gadolinium-based contrast media contraindicated in magnetic resonance angiography (conditions: poor renal function) · verdicts: poor renal function → null
> - #2689 · rank 3 : dual energy CT protocol reduces required iodine contrast dose (to 7–10 g) (conditions: high risk of contrast-induced nephropathy) · verdicts: high risk of contrast-induced nephropathy → true
> - #2717 · rank 4 : iodinated contrast contraindicated in CT scan (conditions: moderate kidney failure) · verdicts: moderate kidney failure → null
> - #2715 · rank 5 : intravenous radiocontrast agents increases risk of contrast-induced nephropathy (conditions: reduced intravascular volume) · verdicts: reduced intravascular volume → null
> - #4358 · rank 6 ★: injection of contrast agents dangerous for magnetic resonance angiography (conditions: poor kidney function) · verdicts: poor kidney function → null
> - #2713 · rank 7 : intravenous radiocontrast agents increases risk of contrast-induced nephropathy (conditions: preexisting kidney failure) · verdicts: preexisting kidney failure → null
> - #2503 · rank 8 : IV iodine contrast material increases risk of kidney injury (conditions: kidney failure) · verdicts: kidney failure → null
> - #2714 · rank 9 : intravenous radiocontrast agents increases risk of contrast-induced nephropathy (conditions: preexisting diabetes) · verdicts: preexisting diabetes → null
> - #2721 · rank 10 : intravenous contrast agents increases risk of impaired kidney performance (conditions: kidney disease) · verdicts: kidney disease → null
> - #2504 · rank 11 : IV iodine contrast material increases risk of kidney injury (conditions: kidney disease) · verdicts: kidney disease → null
> - #4381 · rank 12 ◆: contrast-enhanced MRI scanning recommended for contrast-enhanced CT alternative (conditions: renal impairment) · verdicts: renal impairment → null
> - #2505 · rank 13 : IV iodine contrast material increases risk of kidney injury (conditions: long-standing severe diabetes) · verdicts: long-standing severe diabetes → null
> - #2508 · rank 14 : contrast dose to absolute eGFR ratio should be less than 0.5 g/(ml/min) (conditions: patients with risk factors for contrast-induced nephropathy) · verdicts: patients with risk factors for contrast-induced nephropathy → true
> - #4383 · rank 15 : gadolinium-based contrast agents recommended against routine use (conditions: severe kidney failure requiring dialysis; non-essential indication) · verdicts: severe kidney failure requiring dialysis → null; non-essential indication → null
> - #2507 · rank 16 : contrast dose to absolute eGFR ratio should be less than 1.1 g/(ml/min) (conditions: intra-arterial contrast medium administration; first-pass renal exposure) · verdicts: intra-arterial contrast medium administration → null; first-pass renal exposure → null
> - #9051 · rank 17 ◆: gadolinium contrast contraindicated in MRI scan (conditions: renal insufficiency) · verdicts: renal insufficiency → true
> - #2139 · rank 18 ◆: gadolinium based MRI contrast agents contraindicated in MRI imaging (conditions: GFR < 30 mL/min/1.73 m²; stage 4 kidney disease) · verdicts: GFR < 30 mL/min/1.73 m² → null; stage 4 kidney disease → null
> - #2718 · rank 19 : dialysis as soon as possible following contrast administration recommended for CT scan with intravenous contrast (conditions: severe kidney failure requiring dialysis) · verdicts: severe kidney failure requiring dialysis → null
> - #9050 · rank 20 ◆: gadolinium contrast contraindicated in MRI scan (conditions: patients on dialysis) · verdicts: patients on dialysis → null
> - #2509 · rank 21 : hydration (oral or intravenous) decreases risk of contrast-induced nephropathy (conditions: patients receiving contrast administration) · verdicts: patients receiving contrast administration → null
> - #2510 · rank 22 : N-acetylcysteine with intravenous saline supported for prevention of contrast-induced nephropathy (conditions: patients receiving low molecular weight contrast) · verdicts: patients receiving low molecular weight contrast → null
> - #5084 · rank 23 : iodinated contrast agent contraindicated in myelography (conditions: history of allergy to iodine) · verdicts: history of allergy to iodine → null
> - #2514 · rank 24 : Ascorbic acid may be protective against contrast-induced nephropathy (conditions: patients receiving contrast administration) · verdicts: patients receiving contrast administration → null
> - #2511 · rank 25 : statins with N-acetylcysteine and intravenous saline supported for prevention of contrast-induced nephropathy (conditions: patients receiving contrast administration) · verdicts: patients receiving contrast administration → null
> - #2483 · rank 26 : CT angiography used for visualization of blood flow in renal arteries (conditions: high blood pressure) · verdicts: high blood pressure → null
> - #4384 · rank 27 : dialysis recommended for removal of gadolinium-based contrast agents (conditions: severe kidney failure requiring dialysis; post-gadolinium contrast administration) · verdicts: severe kidney failure requiring dialysis → null; post-gadolinium contrast administration → null
> - #9052 · rank 28 : gadolinium contrast increases risk of nephrogenic systemic fibrosis (conditions: patients on dialysis) · verdicts: patients on dialysis → null
> - #2506 · rank 29 : CT angiography contraindicated in diagnostic imaging (conditions: pregnant women) · verdicts: pregnant women → null
> - #4375 · rank 30 ◆: kidney function assessment recommended before administration of gadolinium-based contrast agent (conditions: patients undergoing enterography MRI) · verdicts: patients undergoing enterography MRI → null
> - #2500 · rank 31 : CTA used for imaging vessels in patients with surgical complications (conditions: surgical complications involving vessels) · verdicts: surgical complications involving vessels → null
> - #2711 · rank 32 : intravenous radiocontrast agents increases risk of mortality (conditions: elderly) · verdicts: elderly → null
> - #4365 · rank 33 ★: Magnetic resonance angiography (MRA) contraindicated in vascular imaging (conditions: metal in the eyes) · verdicts: metal in the eyes → null
> - #3674 · rank 34 : low-dose radioiodine tolerated by diagnostic imaging (conditions: iodine allergy) · verdicts: iodine allergy → null
> - #4366 · rank 35 ★: Magnetic resonance angiography (MRA) contraindicated in vascular imaging (conditions: certain surgical clips) · verdicts: certain surgical clips → null
> - #9053 · rank 36 : gadolinium contrast increases risk of nephrogenic systemic fibrosis (conditions: renal insufficiency) · verdicts: renal insufficiency → true
> - #2486 · rank 37 : traditional catheter angiography used for renal artery assessment (conditions: acute arterial obstruction) · verdicts: acute arterial obstruction → null
> - #2712 · rank 38 : intravenous radiocontrast agents increases risk of mortality (conditions: poor health) · verdicts: poor health → null
> - #2716 · rank 39 : full hydration for several hours before and after injection recommended for CT scan with intravenous contrast (conditions: mild kidney impairment) · verdicts: mild kidney impairment → null
> - #4382 · rank 40 : gadolinium-based contrast agents increases risk of nephrogenic systemic fibrosis (conditions: severe kidney failure requiring dialysis) · verdicts: severe kidney failure requiring dialysis → null
> - #2710 · rank 41 : intravenous radiocontrast agents increases risk of mortality (conditions: female sex) · verdicts: female sex → null
> - #2690 · rank 43 : contrast flow rate of 2.0 to 2.5 ml/sec produces acceptable image quality (conditions: peripheral arterial disease) · verdicts: peripheral arterial disease → null
> - #5072 · rank 44 : older forms of iodinated contrast increases risk of exacerbation of myasthenia gravis (conditions: myasthenia gravis) · verdicts: myasthenia gravis → null
> - #2484 · rank 45 : CT angiography used for visualization of blood flow in renal arteries (conditions: suspected kidney disorders) · verdicts: suspected kidney disorders → null
> - #2512 · rank 46 : oral hydration as effective as intravenous hydration (conditions: prevention of contrast-induced nephropathy) · verdicts: prevention of contrast-induced nephropathy → true
> - #4600 · rank 47 : radiocontrast agents recommended against routine use medical imaging (conditions: pregnant women; not required to obtain additional diagnostic information that will improve care) · verdicts: pregnant women → null; not required to obtain additional diagnostic information that will improve care → null
> - #2485 · rank 48 : traditional catheter angiography used for renal artery assessment (conditions: acute renal hemorrhage) · verdicts: acute renal hemorrhage → null
> - #2515 · rank 49 : matched hydration reduces kidney injury, dialysis, adverse events, and mortality (conditions: patients receiving contrast administration) · verdicts: patients receiving contrast administration → null
> - #650 · rank 50 : ultrasound preferred as first imaging test over computed tomography (CT) scan (conditions: children) · verdicts: children → null

> [!note]- Dropped tuples (1 of 50)
> - #2536 · rank 42 : Computed tomography angiography (CTA) recommended for ruling out coronary artery disease (conditions: stable symptomatic patients; low-risk profile) · verdicts: stable symptomatic patients → null; low-risk profile → false

> [!note]- Tuples in the whole store naming the gold answer, not retrieved (4)
> - #2491 ★: magnetic resonance angiography preferred over CTA for carotid stenosis grading (conditions: calcified plaques at vessel bifurcation) · verdicts: calcified plaques at vessel bifurcation → null
> - #4355 ★: Time-of-flight (TOF) MRA recommended for routine angiographic evaluation of the intracranial circulation (conditions: patients with ischemic stroke) · verdicts: patients with ischemic stroke → null
> - #4363 ★: Magnetic resonance angiography (MRA) less successful than CT angiography or invasive catheter angiography (conditions: coronary artery imaging) · verdicts: coronary artery imaging → null
> - #4364 ★: Magnetic resonance angiography (MRA) contraindicated in vascular imaging (conditions: pacemaker) · verdicts: pacemaker → null

> [!note]- Gold-article passages naming the gold answer, with their tuples
> **doc_1329** · Magnetic_resonance_angiography › Summary
>   ★◆ Magnetic resonance angiography (MRA) is a group of techniques based on magnetic resonance imaging (MRI) to image blood vessels.
>   ★ Magnetic resonance angiography is used to generate images of arteries (and less commonly veins) in order to evaluate them for stenosis (abnormal narrowing), occlusions,  aneurysms (vessel wall dilatations, at risk of rupture) or other abnormalities.
>   ★ MRA is often used to evaluate the arteries of the neck and brain, the thoracic and abdominal aorta, the renal arteries, and the legs (the latter exam is often referred to as a "run-off").
>   Tuples from this passage:
> **doc_1330** · Magnetic_resonance_angiography › Acquisition
>   · A variety of techniques can be used to generate the pictures of blood vessels, both arteries and veins, based on flow effects or on contrast (inherent or pharmacologically generated).
>   ★ The most frequently applied MRA methods involve the use of intravenous contrast agents, particularly those containing gadolinium to shorten the T1 of blood to about 250 ms, shorter than the T1 of all other tissues (except fat).
>   · Short-TR sequences produce bright images of the blood.
>   ★ However, many other techniques for performing MRA exist, and can be classified into two general groups: 'flow-dependent' methods and 'flow-independent' methods.
>   Tuples from this passage:
> **doc_1331** · Magnetic_resonance_angiography › Acquisition › Flow-dependent angiography
>   ★ One group of methods for MRA is based on blood flow.
>   ★ Those  methods are referred to as flow dependent MRA.
>   · They take advantage of the fact that the blood within vessels is flowing to distinguish the vessels from other static tissue.
>   · That way, images of the vasculature can be produced.
>   ★ Flow dependent MRA can be divided into different categories: There is phase-contrast MRA (PC-MRA) which utilizes phase differences to distinguish blood from static tissue and time-of-flight MRA (TOF MRA) which exploits that moving spins of the blood experience fewer excitation pulses than static tissue, e.g.
>   · when imaging a thin slice.
>   Tuples from this passage:
>   - #4355 ★: Time-of-flight (TOF) MRA recommended for routine angiographic evaluation of the intracranial circulation (conditions: patients with ischemic stroke) · verdicts: patients with ischemic stroke → null
> **doc_1332** · Magnetic_resonance_angiography › Acquisition › Phase-contrast MRA
>   ★ Phase-contrast (PC-MRA) can be used to encode the velocity of moving blood in the magnetic resonance signal's phase.
>   · The most common method used to encode velocity is the application of a bipolar gradient between the excitation pulse and the readout.
>   · {\displaystyle \Delta \Phi }
>   ◆ , of the MRI signal is manipulated by bipolar gradients (varying magnetic fields) that are preset to a maximum expected flow velocity.
>   · An image acquisition that is reverse of the bipolar gradient is then acquired and the difference of the two images is calculated.
>   Tuples from this passage:
> **doc_1333** · Magnetic_resonance_angiography › Acquisition › Flow-independent angiography
>   ★ Whereas most of techniques in MRA rely on contrast agents or flow into blood to generate contrast (Contrast Enhanced techniques), there are also non-contrast enhanced flow-independent methods.
>   · These methods, as the name suggests, do not rely on flow, but are instead based on the differences of T1, T2 and chemical shift of the different tissues of the voxel.
>   · Moreover, non-contrast enhanced methods do not require the administration of additional contrast agent, which have been recently linked to nephrogenic systemic fibrosis in patients with chronic kidney disease and kidney failure.
>   ★◆ Contrast-enhanced magnetic resonance angiography uses injection of MRI contrast agents and is currently the most common method of performing MRA.
>   · The contrast medium is injected into a vein, and images are acquired both pre-contrast and during the first pass of the agent through the arteries.
>   · A problem, however, is the fact that both arteries and veins are enhanced at the same time if higher resolution images are required.
>   ★ Subtractionless contrast-enhanced magnetic resonance angiography: recent developments in MRA technology have made it possible to create high quality contrast-enhanced MRA images without subtraction of a non-contrast enhanced mask image.
>   · This approach has been shown to improve diagnostic quality, because it prevents motion subtraction artifacts as well as an increase of image background noise, both direct results of the image subtraction.
>   · An important condition for this approach is to have excellent body fat suppression over large image areas, which is possible by using mDIXON acquisition methods.
>   ★ Traditional MRA suppresses signals originating from body fat during the actual image acquisition, which is a method that is sensitive to small deviations in the magnetic and electromagnetic fields and as a result may show insufficient fat suppression in some areas.
>   · mDIXON methods can distinguish and accurately separate image signals created by fat or water.
>   ★ By using the 'water images' for MRA scans, virtually no body fat is seen so that no subtraction masks are needed for high quality MR venograms.
>   ★ Non-enhanced magnetic resonance angiography: Since the injection of contrast agents may be dangerous for patients with poor kidney function, others techniques have been developed, which do not require any injection.
>   · These methods are based on the differences of T1, T2 and chemical shift of the different tissues of the voxel.
>   Tuples from this passage:
>   - #4356 ◆: MRI contrast agents linked to nephrogenic systemic fibrosis (conditions: chronic kidney disease) · verdicts: chronic kidney disease → true
>   - #4357 ◆: MRI contrast agents linked to nephrogenic systemic fibrosis (conditions: kidney failure) · verdicts: kidney failure → null
>   - #4358 ★: injection of contrast agents dangerous for magnetic resonance angiography (conditions: poor kidney function) · verdicts: poor kidney function → null
> **doc_1334** · Magnetic_resonance_angiography › Acquisition › 2D and 3D acquisitions
>   · Three-dimensional data acquisition might also be helpful when dealing with complex vessel geometries where blood is flowing in all spatial directions (unfortunately, this case also requires three different flow encodings, one in each spatial direction).
>   ★ Both PC-MRA and TOF-MRA have advantages and disadvantages.
>   ★ PC-MRA has fewer difficulties with slow flow than TOF-MRA and also allows quantitative measurements of flow.
>   ★ PC-MRA shows low sensitivity when imaging pulsating and non-uniform flow.
>   ★ In general, slow blood flow is a major challenge in flow dependent MRA.
>   · It causes the differences between the blood signal and the static tissue signal to be small.
>   ★ This either applies to PC-MRA where the phase difference between blood and static tissue is reduced compared to faster flow and to TOF-MRA where the transverse blood magnetization and thus the blood signal are reduced.
>   · Contrast agents may be used to increase blood signal – this is especially important for very small vessels and vessels with very small flow velocities that normally show accordingly weak signal.
>   Tuples from this passage:
>   - #4359 ★: gadolinium-based contrast media contraindicated in magnetic resonance angiography (conditions: poor renal function) · verdicts: poor renal function → null
> **doc_1335** · Magnetic_resonance_angiography › Acquisition › Non-enhanced techniques in development
>   · Trade names for this technique include Fresh Blood Imaging (Toshiba), TRANCE (Philips), native SPACE (Siemens) and DeltaFlow (GE).
>   ★ 4D dynamic MR angiography (4D-MRA): The first images, before enhancement, serve as a subtraction mask to extract the vascular tree in the succeeding images.
>   · Allows the operator to divide arterial and venous phases of a blood-groove with visualisation of its dynamics.
>   ★ Much less time has been spent researching this method so far in comparison with other methods of MRA.
>   · BOLD venography or susceptibility weighted imaging (SWI): This method exploits the susceptibility differences between tissues and uses the phase image to detect these differences.
>   · Due to its sensitivity to venous blood SWI is commonly used in traumatic brain injuries (TBI) and for high resolution brain venographies.
>   ★ Similar procedures to flow effect based MRA can be used to image veins.
>   · For instance, Magnetic resonance venography (MRV) is achieved by exciting a plane inferiorly while signal is gathered in the plane immediately superior to the excitation plane, and thus imaging the venous blood which has recently moved from the excited plane.
>   ★ Differences in tissue signals, can also be used for MRA.
>   · This method is based on the different signal properties of blood compared to other tissues in the body, independent of MR flow effects.
>   Tuples from this passage:
>   - #4360 : susceptibility weighted imaging (SWI) commonly used in traumatic brain injury imaging (conditions: patients with traumatic brain injury) · verdicts: patients with traumatic brain injury → null
>   - #4361 : susceptibility weighted imaging (SWI) used for high resolution brain venography (conditions: patients requiring brain venography) · verdicts: patients requiring brain venography → null
>   - #4362 : BOLD technique used for assessment of tissue viability (conditions: patients with stroke) · verdicts: patients with stroke → null
> **doc_1336** · Magnetic_resonance_angiography › Artifacts
>   ★ MRA techniques in general are sensitive to turbulent flow, which causes a variety of different magnetized proton spins to lose phase coherence (intra-voxel dephasing phenomenon), resulting in a loss of signal.
>   · This phenomenon may result in the overestimation of arterial stenosis.
>   ★ Other artifacts observed in MRA include:
>   ★ Phase-contrast MRA: Phase wrapping caused by the underestimation of maximum blood velocity in the image.
>   ★ The fast-moving blood about maximum set velocity for phase-contrast MRA gets aliased and the signal wraps from pi to -pi instead, making flow information unreliable.
>   · This can be avoided by using velocity encoding (VENC) values above the maximum measured velocity.
>   · Acceleration: accelerating blood flow is not properly encoded by phase-contrast technique, which can lead to errors in quantifying blood flow.
>   ★ Time-of-flight MRA:
>   · Saturation artifact due to laminar flow: In many vessels, blood flow is slower near the vessel walls than near the center of the vessel.
>   Tuples from this passage:
> **doc_1337** · Magnetic_resonance_angiography › Visualization
>   ★ Occasionally, MRA directly produces (thick) slices that contain the entire vessel of interest.
>   · More commonly, however, the acquisition results in a stack of slices representing a 3D volume in the body.
>   Tuples from this passage:
> **doc_1338** · Magnetic_resonance_angiography › Clinical use
>   ★ MRA has been successful in studying many arteries in the body, including cerebral and other vessels in the head and neck, the aorta and its major branches in the thorax and abdomen, the renal arteries, and the arteries in the lower limbs.
>   ★ For the coronary arteries, however, MRA has been less successful than CT angiography or invasive catheter angiography.
>   · Most often, the underlying disease is atherosclerosis, but medical conditions like aneurysms or abnormal vascular anatomy can also be diagnosed.
>   ★ An advantage of MRA compared to invasive catheter angiography is the non-invasive character of the examination (no catheters have to be introduced in the body).
>   · Another advantage, compared to CT angiography and catheter angiography, is that the patient is not exposed to any ionizing radiation.
>   ◆ Also, contrast media used for MRI tend to be less toxic than those used for CT angiography and catheter angiography, with fewer people having any risk of allergy.
>   · Also far less is needed to be injected into the patient.
>   · The length of time the scans take can also be an issue, with CT being far quicker.
>   ◆ It is also ruled out in patients for whom MRI exams may be unsafe (such as having a pacemaker or metal in the eyes or certain surgical clips).
>   ★◆ MRA procedures for visualizing cranial circulation are no different from the positioning for a normal MRI brain.
>   · Immobilization within the head coil will be required.
>   ★◆ MRA is usually a part of the total MRI brain examination and adds approximately 10 minutes to the normal MRI protocol.
>   Tuples from this passage:
>   - #4363 ★: Magnetic resonance angiography (MRA) less successful than CT angiography or invasive catheter angiography (conditions: coronary artery imaging) · verdicts: coronary artery imaging → null
>   - #4364 ★: Magnetic resonance angiography (MRA) contraindicated in vascular imaging (conditions: pacemaker) · verdicts: pacemaker → null
>   - #4365 ★: Magnetic resonance angiography (MRA) contraindicated in vascular imaging (conditions: metal in the eyes) · verdicts: metal in the eyes → null
>   - #4366 ★: Magnetic resonance angiography (MRA) contraindicated in vascular imaging (conditions: certain surgical clips) · verdicts: certain surgical clips → null

### E06 · question 46

> What imaging modality is preferred for suspected iliofemoral deep vein thrombosis when compression ultrasound cannot adequately visualize the iliac veins?

Gold: **CT venography** · Model: **Doppler ultrasound**

Gated repeats: right (lenient) in 0 of the other 4 runs.

| Run | Answer | Correct |
|---|---|---|
| Standard k10 | Doppler ultrasound | ✗ |
| Standard k16 | Doppler ultrasound | ✗ |
| Tuple-RAG | Doppler ultrasound | ✗ |
| Tuples only | lower limb venography | ✗ |
| Tuples only, gated | Lower limb venography | ✗ |
| Oracle chunks | CT venography | ✓ |
| Oracle + tuples | Doppler ultrasound | ✗ |
| Oracle + tuples, gated | CT venography | ✓ |
| Zero-shot (CoT) | CT venography | ✓ |
| GPT-5.2 Standard | CT venography | ✓ |
| GPT-5.2 gated | CT venography | ✓ |

- Category (retrieval/extraction/wrong condition/generation/evaluation error/undetermined): evaluation error
- Secondary category (optional): 
- Note: valid alternative: corpus supports Doppler for iliac veins (chunk rank 1, kept tuple #2746); CT venography only "also a diagnostic possibility"

> [!note]- Model response
> REASONING: The text states that while compression ultrasound is the standard for DVT, it has limitations in visualizing the iliac veins. Specifically, the evidence notes that "doppler ultrasound is especially helpful in the non-compressible iliac veins" and can be used to characterize clots further when compression ultrasound is insufficient. While CT or MRI venography are mentioned as alternatives in the general text, the structured facts and specific text highlight Doppler ultrasound as the helpful modality for this specific anatomical challenge (non-compressible iliac veins).
> 
> ANSWER: Doppler ultrasound

> [!note]- Top-10 chunks (marked sentences with their neighbours)
> - rank 1 · Deep_vein_thrombosis › Diagnosis ◆
>   · whole - leg ultrasound is the option that does not require a repeat ultrasound, but proximal compression ultrasound is frequently used because distal dvt is only rarely clinically significant.
>   ◆ ultrasound methods including duplex and color flow doppler can be used to characterize the clot further and doppler ultrasound is especially helpful in the non - compressible iliac veins.
>   · ct scan venography, mri venography, or a non
> - rank 2 · Venography › Summary 
> - rank 3 · Venography › Peripheral venography ◆
>   · less frequently it is used to demonstrate the incompetent valves of perforating veins.
>   ◆ doppler ultrasound is preferable rather than venography to access the competence of the veins.
>   · local sepsis of the lower limbs is contraindicated for this procedure.
> - rank 4 · Pulmonary_embolism › Diagnosis 
> - rank 5 · Deep_vein_thrombosis › Interventions 
> - rank 6 · Deep_vein_thrombosis › Field of medicine 
> - rank 7 · Deep_vein_thrombosis › Investigations for cancer 
> - rank 8 · Deep_vein_thrombosis › Classification 
> - rank 9 · Pulmonary_embolism › Imaging 
> - rank 10 · CT_pulmonary_angiogram › Contraindications 

> [!note]- Kept tuples (47 of 50)
> - #9030 · rank 1 : leg ultrasonography recommended for diagnosis of deep vein thrombosis (conditions: clinical symptoms suggestive of deep vein thrombosis) · verdicts: clinical symptoms suggestive of deep vein thrombosis → true
> - #2746 · rank 2 ◆: Doppler ultrasound especially helpful for characterization of clot in non-compressible iliac veins (conditions: non-compressible iliac veins) · verdicts: non-compressible iliac veins → null
> - #7734 · rank 3 : lower limb venography indicated for diagnosis of deep vein thrombosis (conditions: deep vein thrombosis) · verdicts: deep vein thrombosis → true
> - #7738 · rank 5 ◆: Doppler ultrasound preferable to venography (conditions: assessment of vein competence) · verdicts: assessment of vein competence → null
> - #2778 · rank 6 : catheter-directed thrombolysis recommended for acute proximal deep vein thrombosis (conditions: younger patients; DVT affecting iliac and common femoral veins) · verdicts: younger patients → null; DVT affecting iliac and common femoral veins → true
> - #2780 · rank 8 : mechanical thrombectomy recommended for acute iliofemoral deep vein thrombosis (conditions: acute iliofemoral DVT) · verdicts: acute iliofemoral DVT → null
> - #9028 · rank 9 : leg ultrasonography recommended for initiation of anticoagulation for suspected pulmonary embolism (conditions: pregnant women; presence of deep venous thrombosis) · verdicts: pregnant women → null; presence of deep venous thrombosis → null
> - #7737 · rank 10 : lower limb venography contraindicated in lower limb venography procedure (conditions: local sepsis of the lower limbs) · verdicts: local sepsis of the lower limbs → null
> - #7736 · rank 11 : lower limb venography indicated for diagnosis of venous system abnormalities (conditions: congenital abnormality of the venous system) · verdicts: congenital abnormality of the venous system → null
> - #2779 · rank 12 : catheter-directed thrombolysis recommended for iliofemoral deep vein thrombosis (conditions: symptoms lasting less than 14 days; good functional status; life expectancy of 1 year or more; low risk of bleeding) · verdicts: symptoms lasting less than 14 days → null; good functional status → null; life expectancy of 1 year or more → null; low risk of bleeding → null
> - #7733 · rank 13 : upper limb venography indicated for diagnosis of upper limb venous occlusion, stenosis, or superior vena cava obstruction (conditions: upper limb oedema) · verdicts: upper limb oedema → null
> - #2775 · rank 14 : CT of the abdomen and pelvis recommended against investigation for cancer in unprovoked VTE (conditions: asymptomatic individuals) · verdicts: asymptomatic individuals → null
> - #7735 · rank 15 : lower limb venography indicated for diagnosis of venous system abnormalities (conditions: oedema with unknown cause) · verdicts: oedema with unknown cause → null
> - #2786 · rank 16 : inferior vena cava filter recommended for acute deep vein thrombosis management (conditions: anticoagulation absolutely contraindicated) · verdicts: anticoagulation absolutely contraindicated → null
> - #9029 · rank 17 : low-radiation dose scanning recommended for pulmonary embolism diagnosis (conditions: pregnant women; high risk of pulmonary embolism; negative leg ultrasonography) · verdicts: pregnant women → null; high risk of pulmonary embolism → null; negative leg ultrasonography → true
> - #4596 · rank 18 : X-ray computed tomography indicated for medical imaging (conditions: pregnant women; ultrasonography or MRI not readily available or not feasible) · verdicts: pregnant women → null; ultrasonography or MRI not readily available or not feasible → null
> - #650 · rank 19 : ultrasound preferred as first imaging test over computed tomography (CT) scan (conditions: children) · verdicts: children → null
> - #2767 · rank 20 : hospitalization favored for acute leg deep vein thrombosis (conditions: severe symptoms) · verdicts: severe symptoms → null
> - #9023 · rank 21 : further diagnostic testing for pulmonary embolism recommended against pulmonary embolism (conditions: low-risk category; oxygen saturation >= 95%; no unilateral leg swelling; no hemoptysis; no prior DVT or PE; no recent surgery or trauma; age <= 50; no hormone use; no tachycardia) · verdicts: low-risk category → null; oxygen saturation >= 95% → null; no unilateral leg swelling → null; no hemoptysis → null; no prior DVT or PE → null; no recent surgery or trauma → null; age <= 50 → null; no hormone use → null; no tachycardia → null
> - #651 · rank 22 : ultrasound preferred as first imaging test over computed tomography (CT) scan (conditions: pregnant women) · verdicts: pregnant women → null
> - #2768 · rank 23 : hospitalization favored for acute leg deep vein thrombosis (conditions: additional medical issues) · verdicts: additional medical issues → null
> - #2766 · rank 24 : home treatment suggested for acute leg deep vein thrombosis (conditions: uncomplicated deep vein thrombosis) · verdicts: uncomplicated deep vein thrombosis → null
> - #2771 · rank 25 : graduated compression stockings not likely to reduce venous thromboembolism recurrence (conditions: patients with deep vein thrombosis) · verdicts: patients with deep vein thrombosis → true
> - #2506 · rank 26 : CT angiography contraindicated in diagnostic imaging (conditions: pregnant women) · verdicts: pregnant women → null
> - #2739 · rank 28 : deep vein thrombosis (DVT) symptoms may not manifest in lower limbs (conditions: patients unable to walk) · verdicts: patients unable to walk → null
> - #4597 · rank 29 : nuclear medicine indicated for medical imaging (conditions: pregnant women; ultrasonography or MRI not readily available or not feasible) · verdicts: pregnant women → null; ultrasonography or MRI not readily available or not feasible → null
> - #2745 · rank 30 : Wells score performs less well in diagnosis of deep vein thrombosis (conditions: history of prior deep vein thrombosis) · verdicts: history of prior deep vein thrombosis → null
> - #2787 · rank 31 : inferior vena cava filter recommended for acute deep vein thrombosis management (conditions: pulmonary embolism despite anticoagulation) · verdicts: pulmonary embolism despite anticoagulation → null
> - #2497 · rank 32 : CTA used for detecting atherosclerotic disease in leg arteries (conditions: narrowed leg arteries due to atherosclerosis) · verdicts: narrowed leg arteries due to atherosclerosis → null
> - #7033 · rank 33 : CT or MRI venography recommended for examination of cerebral veins (conditions: hemorrhagic stroke; symptoms suggesting venous thrombosis) · verdicts: hemorrhagic stroke → null; symptoms suggesting venous thrombosis → null
> - #2776 · rank 34 : further investigations for cancer recommended against investigation for cancer in unprovoked VTE (conditions: absence of relevant signs or symptoms) · verdicts: absence of relevant signs or symptoms → null
> - #2753 · rank 35 : at least 3 months of anticoagulation recommended for proximal deep vein thrombosis (conditions: proximal deep vein thrombosis) · verdicts: proximal deep vein thrombosis → true
> - #5878 · rank 36 : medical ultrasonography imaging technique of choice for pregnant women (conditions: pregnant women) · verdicts: pregnant women → null
> - #4595 · rank 37 : projectional radiography indicated for medical imaging (conditions: pregnant women; ultrasonography or MRI not readily available or not feasible) · verdicts: pregnant women → null; ultrasonography or MRI not readily available or not feasible → null
> - #2750 · rank 38 : four- to six-week course of anticoagulation recommended for isolated distal deep vein thrombosis (conditions: low risk of venous thromboembolism recurrence) · verdicts: low risk of venous thromboembolism recurrence → null
> - #2752 · rank 39 : no anticoagulation recommended for isolated distal deep vein thrombosis (conditions: low risk of venous thromboembolism recurrence) · verdicts: low risk of venous thromboembolism recurrence → null
> - #4366 · rank 40 : Magnetic resonance angiography (MRA) contraindicated in vascular imaging (conditions: certain surgical clips) · verdicts: certain surgical clips → null
> - #8005 · rank 41 : ventilation/perfusion (V/Q) scan recommended for diagnosis of pulmonary embolism (conditions: requirement for lower radiation dose) · verdicts: requirement for lower radiation dose → null
> - #9025 · rank 42 : ventilation/perfusion scan recommended for pulmonary embolism diagnosis (conditions: allergy to iodinated contrast) · verdicts: allergy to iodinated contrast → null
> - #4602 · rank 43 : MRI without contrast agents recommended as technique of choice for medical imaging (conditions: pregnant women) · verdicts: pregnant women → null
> - #2744 · rank 44 : Wells score performs less well in diagnosis of deep vein thrombosis (conditions: elderly patients) · verdicts: elderly patients → null
> - #2781 · rank 45 : catheter-directed thrombolysis with thrombectomy reduces severity of post-thrombotic syndrome (conditions: iliofemoral deep vein thrombosis) · verdicts: iliofemoral deep vein thrombosis → true
> - #2481 · rank 46 : CT pulmonary angiogram (CTPA) recommended against evaluation for pulmonary embolism (conditions: low probability of pulmonary embolism indicated by other tests) · verdicts: low probability of pulmonary embolism indicated by other tests → null
> - #5045 · rank 47 : ischemia (such as intermittent claudication, popliteal artery entrapment syndrome, and chronic venous insufficiency) associated with abnormal muscle fatigue (conditions: patients with ischemia) · verdicts: patients with ischemia → null
> - #2688 · rank 48 : CT pulmonary angiogram (CTPA) contraindicated in diagnosis of pulmonary embolism (conditions: kidney failure) · verdicts: kidney failure → null
> - #6345 · rank 49 : further diagnostic testing for pulmonary embolism not recommended for pulmonary embolism diagnosis (conditions: low clinical risk; age <50 years; heart rate <100 beats per minute; oxygen saturation >94% on room air; no leg swelling; no hemoptysis; no surgery or trauma in the last 4 weeks; no previous blood clots; no estrogen use) · verdicts: low clinical risk → null; age <50 years → null; heart rate <100 beats per minute → null; oxygen saturation >94% on room air → null; no leg swelling → null; no hemoptysis → null; no surgery or trauma in the last 4 weeks → null; no previous blood clots → null; no estrogen use → null
> - #9024 · rank 50 : CT pulmonary angiography (CTPA) advantageous for diagnosis of pulmonary embolism (conditions: pregnant women) · verdicts: pregnant women → null

> [!note]- Dropped tuples (3 of 50)
> - #2748 · rank 4 : ultrasound surveillance alternative to anticoagulation (conditions: isolated distal deep vein thrombosis) · verdicts: isolated distal deep vein thrombosis → false
> - #2772 · rank 7 : graduated compression stockings recommended for isolated distal deep vein thrombosis (conditions: isolated distal deep vein thrombosis) · verdicts: isolated distal deep vein thrombosis → false
> - #4600 · rank 27 : radiocontrast agents recommended against routine use medical imaging (conditions: pregnant women; not required to obtain additional diagnostic information that will improve care) · verdicts: pregnant women → null; not required to obtain additional diagnostic information that will improve care → false

> [!note]- Tuples in the whole store naming the gold answer, not retrieved (0)
> none

> [!note]- Gold-article passages naming the gold answer, with their tuples
> none

### E07 · question 54

> Which drug class is the alternative preferred treatment for an acute gout flare in a patient with active peptic ulcer disease?

Gold: **Colchicine** · Model: **Glucocorticoids**

Gated repeats: right (lenient) in 0 of the other 4 runs.

| Run | Answer | Correct |
|---|---|---|
| Standard k10 | Glucocorticoids | ✗ |
| Standard k16 | Glucocorticoids | ✗ |
| Tuple-RAG | Glucocorticoids | ✗ |
| Tuples only | Colchicine | ✓ |
| Tuples only, gated | Colchicine | ✓ |
| Oracle chunks | Glucocorticoids | ✗ |
| Oracle + tuples | Glucocorticoids | ✗ |
| Oracle + tuples, gated | Glucocorticoids | ✗ |
| Zero-shot (CoT) | Corticosteroids | ✗ |
| GPT-5.2 Standard | Glucocorticoids | ✗ |
| GPT-5.2 gated | Glucocorticoids | ✗ |

- Category (retrieval/extraction/wrong condition/generation/evaluation error/undetermined): evaluation error
- Secondary category (optional): 
- Note: valid alternative: active PUD = NSAID contraindication -> glucocorticoids (#3360); colchicine for "unable to tolerate" (#3359); question asks drug class

> [!note]- Model response
> REASONING: The patient has active peptic ulcer disease, which is a contraindication for NSAIDs due to the risk of gastrointestinal bleeding and ulcer exacerbation. The evidence states that glucocorticoids are as effective as NSAIDs and may be used if contraindications exist for NSAIDs. While colchicine is also an alternative for those unable to tolerate NSAIDs, glucocorticoids are explicitly cited as the option when contraindications to NSAIDs exist, making them the preferred alternative in this context.
> 
> ANSWER: Glucocorticoids

> [!note]- Top-10 chunks (marked sentences with their neighbours)
> - rank 1 · Gout › Treatment ★◆
>   · there is some evidence that cox - 2 inhibitors may work as well as nonselective nsaids for acute gout attack with fewer side effects.
>   ★ colchicine colchicine is an alternative for those unable to tolerate nsaids.
>   · at high doses, side effects ( primarily gastrointestinal upset ) limit its usage.
>   · at lower doses, which are still effective, it is well tolerated.
>   ★ colchicine may interact with other commonly prescribed drugs, such as atorvastatin and erythromycin, among others.
>   ◆ glucocorticoids glucocorticoids have been found to be as effective as nsaids and may be used if contraindications exist for nsaids.
>   · they also lead to improvement when injected into the joint.
>   ◆ a joint infection must be excluded, however, as glucocorticoids worsen this condition.
>   · there were no short - term adverse effects reported.
> - rank 2 · Nonsteroidal_anti-inflammatory_drug › Adverse effects 
> - rank 3 · Nonsteroidal_anti-inflammatory_drug › Gastrointestinal 
> - rank 4 · Nonsteroidal_anti-inflammatory_drug › Summary 
> - rank 5 · Nonsteroidal_anti-inflammatory_drug › Mechanism of action 
> - rank 6 · Gout › Medications ★
>   · as of 2020, allopurinol is generally the recommended preventive treatment if medications are used.
>   ★ a number of other medications may occasionally be considered to prevent further episodes of gout, including probenecid, febuxostat, benzbromarone, and colchicine.
>   · long term medications are not recommended until a person has had two attacks of gout, unless destructive joint changes, tophi, or urate nephropathy exist.
>   · they are not usually started until one to two weeks after an acute flare has resolved, due to theoretical concerns of worsening the attack.
>   ★ they are often used in combination with either an nsaid or colchicine for the first three to six months.
>   · while it has been recommended that urate - lowering measures should be increased until serum uric acid levels are below 300 – 360 μmol / l ( 5.
> - rank 7 · Nonsteroidal_anti-inflammatory_drug › Contraindications 
> - rank 8 · Rheumatoid_arthritis › Management ◆
>   ◆ anti - inflammatory and analgesic agents glucocorticoids can be used in the short term and at the lowest dose possible for flare - ups and while waiting for slow - onset drugs to take effect.
>   ◆ combination of glucocorticoids and conventional therapy has shown a decrease in rate of erosion of bones.
>   · steroids may be injected into affected joints during the initial period of ra, before the use of dmards or oral steroids.
> - rank 9 · Misoprostol › Medical uses 
> - rank 10 · Clopidogrel › Medical uses 

> [!note]- Kept tuples (49 of 50)
> - #4876 · rank 1 : misoprostol not first line treatment for treatment of NSAID-induced gastric ulcers (conditions: patients with NSAID-induced gastric ulcers) · verdicts: patients with NSAID-induced gastric ulcers → null
> - #3355 · rank 2 : NSAIDs contraindicated in acute gout treatment (conditions: gastrointestinal bleeding) · verdicts: gastrointestinal bleeding → null
> - #7933 · rank 3 : combination of NSAIDs and alcohol increases risk of peptic ulcers (conditions: patients using alcohol) · verdicts: patients using alcohol → null
> - #3358 · rank 4 : proton pump inhibitor recommended for co-administration with NSAIDs (conditions: risk of gastric side effects from NSAIDs) · verdicts: risk of gastric side effects from NSAIDs → true
> - #4875 · rank 5 : misoprostol indicated for prevention of NSAID-induced gastric ulcers (conditions: patients taking NSAIDs) · verdicts: patients taking NSAIDs → null
> - #5113 · rank 6 : aspirin requires medical advice before use pain relief or anti-inflammatory therapy (conditions: peptic ulcers) · verdicts: peptic ulcers → true
> - #5138 · rank 7 : Higher doses of misoprostol reduces risk of complications related to gastric ulcer (conditions: patients taking NSAIDs) · verdicts: patients taking NSAIDs → null
> - #5129 · rank 8 : NSAID therapy associated with increased risk of gastric ulceration (conditions: long term use (≥6 months)) · verdicts: long term use (≥6 months) → null
> - #7934 · rank 9 : combination of NSAIDs and tobacco products increases risk of peptic ulcers (conditions: patients using tobacco products) · verdicts: patients using tobacco products → null
> - #5120 · rank 10 : traditional NSAID contraindicated with COX-2 inhibitor (conditions: concurrent use) · verdicts: concurrent use → null
> - #4872 · rank 11 : oral misoprostol indicated for prevention of gastric ulcers (conditions: patients taking nonsteroidal anti-inflammatory drugs (NSAIDs)) · verdicts: patients taking nonsteroidal anti-inflammatory drugs (NSAIDs) → null
> - #5137 · rank 12 : Misoprostol reduces risk of gastric adverse effects (conditions: patients taking NSAIDs regularly) · verdicts: patients taking NSAIDs regularly → null
> - #3359 · rank 13 ★: Colchicine indicated for acute gout treatment (conditions: unable to tolerate NSAIDs) · verdicts: unable to tolerate NSAIDs → true
> - #3360 · rank 14 ◆: Glucocorticoids indicated for acute gout treatment (conditions: contraindications to NSAIDs) · verdicts: contraindications to NSAIDs → true
> - #5672 · rank 15 : pentazocine not recommended for new patients (conditions: new patients) · verdicts: new patients → null
> - #5108 · rank 16 : high-dose prescription NSAIDs associated with serious upper gastrointestinal adverse events (conditions: 1990s) · verdicts: 1990s → null
> - #5130 · rank 17 : NSAID therapy associated with increased risk of gastric adverse effects (conditions: higher doses) · verdicts: higher doses → null
> - #2454 · rank 18 : clopidogrel recommended against antiplatelet therapy (conditions: healed ASA-induced ulcers; concurrent use of esomeprazole) · verdicts: healed ASA-induced ulcers → null; concurrent use of esomeprazole → null
> - #2472 · rank 19 : prasugrel preferred over clopidogrel (conditions: patients using omeprazole or esomeprazole; no other contraindications to prasugrel) · verdicts: patients using omeprazole or esomeprazole → null; no other contraindications to prasugrel → null
> - #5118 · rank 20 : aspirin contraindicated in pain relief or anti-inflammatory therapy (conditions: hyperuricemia) · verdicts: hyperuricemia → null
> - #3357 · rank 21 : NSAIDs contraindicated in acute gout treatment (conditions: heart failure) · verdicts: heart failure → null
> - #3356 · rank 22 : NSAIDs contraindicated in acute gout treatment (conditions: kidney failure) · verdicts: kidney failure → null
> - #5115 · rank 23 : aspirin requires medical advice before use pain relief or anti-inflammatory therapy (conditions: gastritis) · verdicts: gastritis → null
> - #5136 · rank 24 : Proton pump inhibitors (e.g., omeprazole, esomeprazole) reduces risk of gastric adverse effects (conditions: patients taking NSAIDs regularly) · verdicts: patients taking NSAIDs regularly → null
> - #5119 · rank 25 : aspirin contraindicated in pain relief or anti-inflammatory therapy (conditions: gout) · verdicts: gout → true
> - #3344 · rank 26 : urate-lowering medication recommended to continue during acute gout attack (conditions: chronic use of medication at time of attack) · verdicts: chronic use of medication at time of attack → null
> - #126 · rank 27 : paracetamol safe for pain and fever treatment (conditions: patients with ulcers) · verdicts: patients with ulcers → true
> - #4907 · rank 28 : misoprostol associated with flatulence (conditions: patients taking oral misoprostol for prevention of gastric ulcers) · verdicts: patients taking oral misoprostol for prevention of gastric ulcers → null
> - #2453 · rank 29 : clopidogrel recommended for antiplatelet therapy (conditions: history of gastric ulceration) · verdicts: history of gastric ulceration → null
> - #4910 · rank 30 : misoprostol associated with vomiting (conditions: patients taking oral misoprostol for prevention of gastric ulcers) · verdicts: patients taking oral misoprostol for prevention of gastric ulcers → null
> - #5134 · rank 31 : Ibuprofen associated with lower rate of gastric adverse effects (conditions: lower doses; NSAID users) · verdicts: lower doses → null; NSAID users → null
> - #4909 · rank 32 : misoprostol associated with dyspepsia (conditions: patients taking oral misoprostol for prevention of gastric ulcers) · verdicts: patients taking oral misoprostol for prevention of gastric ulcers → null
> - #547 · rank 33 : alternative drug not metabolized by CYP2C19 recommended for depression treatment (conditions: CYP2C19 ultrarapid metabolizer) · verdicts: CYP2C19 ultrarapid metabolizer → null
> - #8709 · rank 34 : aggressive and/or long duration use of uric acid-lowering medications recommended for hyperuricemia management (conditions: chronic gout; known tophi) · verdicts: chronic gout → null; known tophi → null
> - #5110 · rank 35 : aspirin contraindicated in pain relief or anti-inflammatory therapy (conditions: generalized drug intolerance to NSAIDs) · verdicts: generalized drug intolerance to NSAIDs → null
> - #5674 · rank 36 : dipipanone not recommended for new patients (conditions: new patients) · verdicts: new patients → null
> - #5109 · rank 37 : aspirin contraindicated in pain relief or anti-inflammatory therapy (conditions: salicylate intolerance) · verdicts: salicylate intolerance → null
> - #4906 · rank 38 : misoprostol associated with nausea (conditions: patients taking oral misoprostol for prevention of gastric ulcers) · verdicts: patients taking oral misoprostol for prevention of gastric ulcers → null
> - #4908 · rank 39 : misoprostol associated with headache (conditions: patients taking oral misoprostol for prevention of gastric ulcers) · verdicts: patients taking oral misoprostol for prevention of gastric ulcers → null
> - #2470 · rank 41 : clopidogrel recommended against concurrent use with omeprazole (conditions: patients using omeprazole) · verdicts: patients using omeprazole → null
> - #6808 · rank 42 : sevelamer contraindicated in phosphate binder therapy (conditions: bowel obstruction) · verdicts: bowel obstruction → null
> - #4905 · rank 43 : misoprostol associated with abdominal pain (conditions: patients taking oral misoprostol for prevention of gastric ulcers) · verdicts: patients taking oral misoprostol for prevention of gastric ulcers → null
> - #2459 · rank 44 : clopidogrel recommended for alternative antiplatelet therapy (conditions: intolerance to aspirin) · verdicts: intolerance to aspirin → null
> - #1166 · rank 45 : azithromycin safer alternative to clarithromycin or erythromycin (conditions: patients taking statins) · verdicts: patients taking statins → null
> - #6807 · rank 46 : sevelamer contraindicated in phosphate binder therapy (conditions: hypophosphatemia) · verdicts: hypophosphatemia → null
> - #5131 · rank 47 : Indomethacin associated with highest rate of gastric adverse effects (conditions: NSAID users) · verdicts: NSAID users → null
> - #68 · rank 48 : paracetamol often used in patients who cannot tolerate NSAIDs (conditions: intolerance to nonsteroidal anti-inflammatory drugs) · verdicts: intolerance to nonsteroidal anti-inflammatory drugs → null
> - #3343 · rank 49 : urate-lowering medication recommended against starting during acute gout flare (conditions: acute flare not resolved for 1-2 weeks) · verdicts: acute flare not resolved for 1-2 weeks → null
> - #2544 · rank 50 : sublingual nitroglycerine indicated for complement to anti-anginal treatments (conditions: refractory and recurrent angina) · verdicts: refractory and recurrent angina → null

> [!note]- Dropped tuples (1 of 50)
> - #4919 · rank 40 : misoprostol contraindicated in prevention of NSAID-induced gastric ulcers (conditions: pregnant women with wanted pregnancies) · verdicts: pregnant women with wanted pregnancies → false

> [!note]- Tuples in the whole store naming the gold answer, not retrieved (2)
> - #1163 ★: azithromycin contraindicated with colchicine (conditions: patients taking colchicine) · verdicts: patients taking colchicine → null
> - #4354 ★: macrolides contraindicated with colchicine (conditions: patients taking colchicine) · verdicts: patients taking colchicine → null

> [!note]- Gold-article passages naming the gold answer, with their tuples
> **doc_1007** · Gout › Summary
>   · Blood uric acid levels may be normal during an attack.
>   ★◆ Treatment with nonsteroidal anti-inflammatory drugs (NSAIDs), glucocorticoids, or colchicine improves symptoms.
>   · Once the acute attack subsides, levels of uric acid may be lowered via lifestyle changes; in those with frequent attacks, allopurinol or probenecid provides long-term prevention.
>   Tuples from this passage:
>   - #3322 : allopurinol or probenecid indicated for long-term prevention of gout (conditions: patients with frequent gout attacks) · verdicts: patients with frequent gout attacks → null
> **doc_1016** · Gout › Prevention › Medications
>   · As of 2020, allopurinol is generally the recommended preventive treatment if medications are used.
>   ★ A number of other medications may occasionally be considered to prevent further episodes of gout, including probenecid, febuxostat, benzbromarone, and colchicine.
>   · Long term medications are not recommended until a person has had two attacks of gout, unless destructive joint changes, tophi, or urate nephropathy exist.
>   · They are not usually started until one to two weeks after an acute flare has resolved, due to theoretical concerns of worsening the attack.
>   ★ They are often used in combination with either an NSAID or colchicine for the first three to six months.
>   · While it has been recommended that urate-lowering measures should be increased until serum uric acid levels are below 300–360 μmol/L (5.0–6.0 mg/dL), there is little evidence to support this practice over simply putting people on a standard dose of allopurinol.
>   Tuples from this passage:
>   - #3342 : long-term urate-lowering medication not recommended for gout prevention (conditions: fewer than two gout attacks; no destructive joint changes; no tophi; no urate nephropathy) · verdicts: fewer than two gout attacks → null; no destructive joint changes → null; no tophi → null; no urate nephropathy → null
>   - #3343 : urate-lowering medication recommended against starting during acute gout flare (conditions: acute flare not resolved for 1-2 weeks) · verdicts: acute flare not resolved for 1-2 weeks → null
>   - #3344 : urate-lowering medication recommended to continue during acute gout attack (conditions: chronic use of medication at time of attack) · verdicts: chronic use of medication at time of attack → null
>   - #3345 : allopurinol safe for long-term gout therapy (conditions: renal impairment) · verdicts: renal impairment → null
>   - #3346 : allopurinol safe for long-term gout therapy (conditions: urate stones) · verdicts: urate stones → null
>   - #3347 : allopurinol increases risk of severe cutaneous adverse reactions (conditions: HLA-B*58:01 allele) · verdicts: HLA-B*58:01 allele → null
>   - #3348 : febuxostat recommended for gout treatment (conditions: intolerance to allopurinol) · verdicts: intolerance to allopurinol → null
>   - #3349 : probenecid recommended for gout treatment (conditions: undersecretion of uric acid; 24-hour urine uric acid <800 mg) · verdicts: undersecretion of uric acid → null; 24-hour urine uric acid <800 mg → null
>   - #3350 : probenecid not recommended for gout treatment (conditions: history of kidney stones) · verdicts: history of kidney stones → null
>   - #3351 : pegloticase recommended for gout treatment (conditions: intolerance to other medications) · verdicts: intolerance to other medications → null
>   - #3352 : lesinurad 400 mg plus febuxostat more effective than lesinurad 200 mg plus febuxostat (conditions: tophi resolution) · verdicts: tophi resolution → null
>   - #3353 : lesinurad plus allopurinol not effective for tophi resolution (conditions: gout patients) · verdicts: gout patients → true
>   - #3354 : lesinurad indicated for gout treatment with allopurinol (conditions: unable to reach uric acid level targets) · verdicts: unable to reach uric acid level targets → null
> **doc_1017** · Gout › Treatment
>   · The initial aim of treatment is to settle the symptoms of an acute attack.
>   ★◆ Options for acute treatment include nonsteroidal anti-inflammatory drugs (NSAIDs), colchicine, and glucocorticoids.
>   ◆ While glucocorticoids and NSAIDs work equally well, glucocorticoids may be safer.
>   · Repeated attacks can be prevented by medications that reduce serum uric acid levels.
>   Tuples from this passage:
> **doc_1018** · Gout › Treatment
>   · There is some evidence that COX-2 inhibitors may work as well as nonselective NSAIDs for acute gout attack with fewer side effects.
>   ★ Colchicine
>   ★ Colchicine is an alternative for those unable to tolerate NSAIDs.
>   · At high doses, side effects (primarily gastrointestinal upset) limit its usage.
>   · At lower doses, which are still effective, it is well tolerated.
>   ★ Colchicine may interact with other commonly prescribed drugs, such as atorvastatin and erythromycin, among others.
>   ◆ Glucocorticoids
>   ◆ Glucocorticoids have been found to be as effective as NSAIDs and may be used if contraindications exist for NSAIDs.
>   · They also lead to improvement when injected into the joint.
>   ◆ A joint infection must be excluded, however, as glucocorticoids worsen this condition.
>   · There were no short-term adverse effects reported.
>   Tuples from this passage:
>   - #3355 : NSAIDs contraindicated in acute gout treatment (conditions: gastrointestinal bleeding) · verdicts: gastrointestinal bleeding → null
>   - #3356 : NSAIDs contraindicated in acute gout treatment (conditions: kidney failure) · verdicts: kidney failure → null
>   - #3357 : NSAIDs contraindicated in acute gout treatment (conditions: heart failure) · verdicts: heart failure → null
>   - #3358 : proton pump inhibitor recommended for co-administration with NSAIDs (conditions: risk of gastric side effects from NSAIDs) · verdicts: risk of gastric side effects from NSAIDs → true
>   - #3359 ★: Colchicine indicated for acute gout treatment (conditions: unable to tolerate NSAIDs) · verdicts: unable to tolerate NSAIDs → true
>   - #3360 ◆: Glucocorticoids indicated for acute gout treatment (conditions: contraindications to NSAIDs) · verdicts: contraindications to NSAIDs → true
>   - #3361 ◆: Glucocorticoids contraindicated in acute gout treatment (conditions: joint infection) · verdicts: joint infection → null

### E08 · question 56

> Which antifungal is most effective for invasive aspergillosis in patients with prolonged QT interval?

Gold: **Amphotericin B** · Model: **Isavuconazole**

Gated repeats: right (lenient) in 0 of the other 4 runs. **Hard core:** wrong (strict) in all Standard / Tuple-RAG / gated runs of HU-LLM3 (MedCPT, HU), Qwen2.5 and GPT-5.2.

| Run | Answer | Correct |
|---|---|---|
| Standard k10 | Isavuconazole | ✗ |
| Standard k16 | Isavuconazole | ✗ |
| Tuple-RAG | Isavuconazole | ✗ |
| Tuples only | Voriconazole | ✗ |
| Tuples only, gated | Voriconazole | ✗ |
| Oracle chunks | Isavuconazole | ✗ |
| Oracle + tuples | Isavuconazole | ✗ |
| Oracle + tuples, gated | Isavuconazole | ✗ |
| Zero-shot (CoT) | Isavuconazole | ✗ |
| GPT-5.2 Standard | Isavuconazole | ✗ |
| GPT-5.2 gated | isavuconazole | ✗ |

- Category (retrieval/extraction/wrong condition/generation/evaluation error/undetermined): evaluation error
- Secondary category (optional): 
- Note: valid alternative: corpus names isavuconazole first line, only excludes voriconazole for long QTc (#7774); no QT info on amphotericin B or isavuconazole

> [!note]- Model response
> REASONING: The evidence identifies isavuconazole and voriconazole as first-line treatments for invasive aspergillosis. However, the structured facts and text explicitly state that voriconazole requires cautious use in patients with a long QTc interval due to the risk of arrhythmias. Isavuconazole is the other first-line agent mentioned and is clinically known to shorten the QT interval, making it the preferred choice over voriconazole in patients with prolonged QT intervals, whereas voriconazole is relatively contraindicated or requires extreme caution.
> 
> ANSWER: Isavuconazole

> [!note]- Top-10 chunks (marked sentences with their neighbours)
> - rank 1 · Aspergillosis › Treatment ★◆
>   ◆ isavuconazole and voriconazole are considered to be first line treatment of invasive aspergillosis.
>   ★ the current medical treatments for aggressive invasive aspergillosis include voriconazole and liposomal amphotericin b in combination with surgical debridement.
>   · for the less aggressive allergic bronchopulmonary aspergillosis, findings suggest the use of oral steroids for a prolonged period of time, preferably for 6 – 9 months in allergic aspergillosis of the lungs.
>   · itraconazole is given with the steroids, as it is considered to have a " steroid - sparing " effect, causing the steroids to be more effective, allowing a lower dose.
>   ★ other drugs used, such as amphotericin b, caspofungin ( in combination therapy only ), flucytosine ( in combination therapy only ), or itraconazole, are used to treat this fungal infection.
>   · however, a growing proportion of infections are resistant to the triazoles.
> - rank 2 · Voriconazole › Medical uses 
> - rank 3 · Invasive_candidiasis › Treatment ★
>   · for most adults, the initial treatment is an echinocandin class antifungal ( caspofungin, micafungin, or anidulafungin ) given intravenously.
>   ★ fluconazole, amphotericin b, and other antifungals may also be used.
>   · treatment normally continues for two weeks after resolution of signs and symptoms and candida yeasts can no longer can be cultured from blood samples.
> - rank 4 · Aspergillosis › Society and culture 
> - rank 5 · Aspergillosis › Prevention 
> - rank 6 · Voriconazole › Contraindications 
> - rank 7 · Aspergillosis › Risk factors 
> - rank 8 · TNF_inhibitor › Opportunistic infections 
> - rank 9 · Anidulafungin › Summary 
> - rank 10 · Invasive_candidiasis › Prevention 

> [!note]- Kept tuples (49 of 50)
> - #7774 · rank 1 : voriconazole requires cautious use in fungal infection treatment (conditions: long QTc interval) · verdicts: long QTc interval → true
> - #7773 · rank 2 : voriconazole requires cautious use in fungal infection treatment (conditions: arrhythmias) · verdicts: arrhythmias → null
> - #3779 · rank 3 : antifungal therapy duration extended for invasive candidiasis (conditions: infection in heart) · verdicts: infection in heart → null
> - #776 · rank 4 : antifungal prophylaxis indicated for prevention of aspergillosis (conditions: high-risk patients) · verdicts: high-risk patients → null
> - #7762 · rank 5 : voriconazole indicated for invasive aspergillosis (conditions: patients undergoing organ transplants) · verdicts: patients undergoing organ transplants → null
> - #3780 · rank 6 : antifungal therapy duration extended for invasive candidiasis (conditions: infection in central nervous system) · verdicts: infection in central nervous system → null
> - #7750 · rank 7 : voriconazole indicated for invasive aspergillosis (conditions: immunocompromised patients) · verdicts: immunocompromised patients → null
> - #7776 · rank 8 : voriconazole no dose adjustment required for fungal infection treatment (conditions: advanced age) · verdicts: advanced age → null
> - #7769 · rank 9 : voriconazole contraindicated in fungal infection treatment (conditions: women who may become pregnant) · verdicts: women who may become pregnant → null
> - #759 · rank 10 : chemotherapy for leukaemia increases risk of invasive aspergillosis (conditions: immunocompromised patients) · verdicts: immunocompromised patients → null
> - #764 · rank 11 : Influenza-Associated Pulmonary Aspergillosis (IAPA) associated with diminished antiviral response against Flu and SARS-CoV-2 (conditions: patients with IAPA) · verdicts: patients with IAPA → null
> - #7778 · rank 12 : voriconazole drug levels may need monitoring fungal infection treatment (conditions: children) · verdicts: children → null
> - #777 · rank 13 : posaconazole indicated for prophylaxis of aspergillosis (conditions: severely immunocompromised patients) · verdicts: severely immunocompromised patients → null
> - #9136 · rank 14 : anti-TNFα agents increases risk of endemic and opportunistic invasive fungal infections (conditions: young patients; concomitant cytotoxic or augmented immunosuppressive therapy) · verdicts: young patients → null; concomitant cytotoxic or augmented immunosuppressive therapy → null
> - #765 · rank 15 : COVID-19-Associated Pulmonary Aspergillosis (CAPA) associated with diminished antiviral response against Flu and SARS-CoV-2 (conditions: patients with CAPA) · verdicts: patients with CAPA → null
> - #7754 · rank 16 : voriconazole indicated for invasive aspergillosis (conditions: patients undergoing allogeneic bone marrow transplant) · verdicts: patients undergoing allogeneic bone marrow transplant → null
> - #3778 · rank 17 : antifungal therapy duration extended for invasive candidiasis (conditions: infection in joints) · verdicts: infection in joints → null
> - #7749 · rank 18 : voriconazole contraindicated in fungal infection treatment (conditions: pregnancy) · verdicts: pregnancy → null
> - #760 · rank 19 : AIDS increases risk of invasive aspergillosis (conditions: immunocompromised patients) · verdicts: immunocompromised patients → null
> - #7758 · rank 20 : voriconazole indicated for invasive aspergillosis (conditions: patients with hematologic cancers) · verdicts: patients with hematologic cancers → null
> - #3777 · rank 21 : antifungal therapy duration extended for invasive candidiasis (conditions: infection in bones) · verdicts: infection in bones → null
> - #7846 · rank 22 : anidulafungin safe to use in antifungal therapy (conditions: renal impairment) · verdicts: renal impairment → null
> - #7775 · rank 23 : voriconazole no dose adjustment required for fungal infection treatment (conditions: renal impairment) · verdicts: renal impairment → null
> - #7768 · rank 24 : voriconazole contraindicated in fungal infection treatment (conditions: pregnant women) · verdicts: pregnant women → null
> - #7752 · rank 25 : voriconazole indicated for fungal infections caused by Scedosporium species (conditions: immunocompromised patients) · verdicts: immunocompromised patients → null
> - #773 · rank 26 : intravenous treatment with antibiotics or fluids containing gluconate or citric acid associated with false-positive Aspergillus galactomannan test (conditions: patients receiving intravenous treatment with antibiotics or fluids containing gluconate or citric acid) · verdicts: patients receiving intravenous treatment with antibiotics or fluids containing gluconate or citric acid → null
> - #7765 · rank 27 : voriconazole indicated for fungal infections caused by Fusarium species (conditions: patients undergoing organ transplants) · verdicts: patients undergoing organ transplants → null
> - #7845 · rank 28 : anidulafungin safe to use in antifungal therapy (conditions: hepatic impairment) · verdicts: hepatic impairment → null
> - #782 · rank 29 : fluconazole ineffective against Aspergillus fumigatus infection (conditions: infection caused by Aspergillus fumigatus) · verdicts: infection caused by Aspergillus fumigatus → null
> - #7772 · rank 30 : voriconazole contraindicated in fungal infection treatment (conditions: glucose-galactose malabsorption) · verdicts: glucose-galactose malabsorption → null
> - #783 · rank 31 : Aspergillosis associated with acute clinical course (conditions: chicks) · verdicts: chicks → null
> - #7771 · rank 32 : voriconazole contraindicated in fungal infection treatment (conditions: Lapp lactase deficiency) · verdicts: Lapp lactase deficiency → null
> - #762 · rank 33 : corticosteroid-induced immunosuppression increases risk of invasive aspergillosis (conditions: immunocompromised patients) · verdicts: immunocompromised patients → null
> - #9135 · rank 34 : anti-TNFα agents increases risk of endemic and opportunistic invasive fungal infections (conditions: late in the overall course of treatment of the underlying disease) · verdicts: late in the overall course of treatment of the underlying disease → null
> - #7751 · rank 35 : voriconazole indicated for candidiasis (conditions: immunocompromised patients) · verdicts: immunocompromised patients → null
> - #772 · rank 36 : galactomannan test indicated for diagnosis of invasive aspergillosis (conditions: hematologic patients) · verdicts: hematologic patients → null
> - #7764 · rank 37 : voriconazole indicated for fungal infections caused by Scedosporium species (conditions: patients undergoing organ transplants) · verdicts: patients undergoing organ transplants → null
> - #7763 · rank 38 : voriconazole indicated for candidiasis (conditions: patients undergoing organ transplants) · verdicts: patients undergoing organ transplants → null
> - #7777 · rank 39 : voriconazole cleared faster than in adults voriconazole in adults (conditions: children) · verdicts: children → null
> - #7753 · rank 40 : voriconazole indicated for fungal infections caused by Fusarium species (conditions: immunocompromised patients) · verdicts: immunocompromised patients → null
> - #763 · rank 41 : unresolved neutropenia leads to rapid and uncontrolled hyphal growth of invasive fungi (conditions: patients with invasive fungal infection) · verdicts: patients with invasive fungal infection → true
> - #7766 · rank 42 : voriconazole indicated for prevention of fungal infection (conditions: patients undergoing allogeneic bone marrow transplant) · verdicts: patients undergoing allogeneic bone marrow transplant → null
> - #3774 · rank 43 : antifungal prophylaxis reduces incidence of fungemia (conditions: intensive care unit patients; high risk for invasive candidiasis; recovering from abdominal surgery; gastrointestinal perforations or anastomotic leakage) · verdicts: intensive care unit patients → null; high risk for invasive candidiasis → null; recovering from abdominal surgery → null; gastrointestinal perforations or anastomotic leakage → null
> - #761 · rank 44 : neutropenia increases risk of invasive aspergillosis (conditions: immunocompromised patients) · verdicts: immunocompromised patients → null
> - #767 · rank 45 : COVID-19-Associated Pulmonary Aspergillosis (CAPA) associated with diminished local antifungal immune response in lungs (conditions: patients with CAPA) · verdicts: patients with CAPA → null
> - #9134 · rank 46 : TNF inhibitor therapy increases risk of opportunistic fungal infections (conditions: patients on TNF inhibitors) · verdicts: patients on TNF inhibitors → null
> - #3776 · rank 47 : echinocandin class antifungal (caspofungin, micafungin, or anidulafungin) recommended as initial treatment for invasive candidiasis (conditions: adults) · verdicts: adults → null
> - #3775 · rank 49 : antifungal prophylaxis does not improve survival (conditions: intensive care unit patients; high risk for invasive candidiasis; recovering from abdominal surgery; gastrointestinal perforations or anastomotic leakage) · verdicts: intensive care unit patients → null; high risk for invasive candidiasis → null; recovering from abdominal surgery → null; gastrointestinal perforations or anastomotic leakage → null
> - #758 · rank 50 : hematopoietic stem cell transplantation increases risk of invasive aspergillosis (conditions: immunocompromised patients) · verdicts: immunocompromised patients → null

> [!note]- Dropped tuples (1 of 50)
> - #784 · rank 48 : Aspergillosis associated with chronic clinical course (conditions: mature birds) · verdicts: mature birds → false

> [!note]- Tuples in the whole store naming the gold answer, not retrieved (0)
> none

> [!note]- Gold-article passages naming the gold answer, with their tuples
> **doc_0248** · Aspergillosis › Treatment
>   ◆ Isavuconazole and voriconazole are considered to be first line treatment of invasive aspergillosis.
>   ★ The current medical treatments for aggressive invasive aspergillosis include voriconazole and liposomal amphotericin B in combination with surgical debridement.
>   · For the less aggressive allergic bronchopulmonary aspergillosis, findings suggest the use of oral steroids for a prolonged period of time, preferably for 6–9 months in allergic aspergillosis of the lungs.
>   · Itraconazole is given with the steroids, as it is considered to have a "steroid-sparing" effect, causing the steroids to be more effective, allowing a lower dose.
>   ★ Other drugs used, such as amphotericin B, caspofungin (in combination therapy only), flucytosine (in combination therapy only), or itraconazole,
>   · are used to treat this fungal infection.
>   Tuples from this passage:
>   - #780 : oral steroids recommended for allergic bronchopulmonary aspergillosis (conditions: less aggressive disease) · verdicts: less aggressive disease → null
>   - #781 : itraconazole recommended for allergic bronchopulmonary aspergillosis (conditions: less aggressive disease; concurrent use of oral steroids) · verdicts: less aggressive disease → null; concurrent use of oral steroids → null
>   - #782 : fluconazole ineffective against Aspergillus fumigatus infection (conditions: infection caused by Aspergillus fumigatus) · verdicts: infection caused by Aspergillus fumigatus → null

### E09 · question 61

> In a growing child with congenital adrenal hyperplasia, which glucocorticoid is preferred for cortisol replacement to minimize growth suppression?

Gold: **Hydrocortisone** · Model: **Insufficient evidence**

Gated repeats: right (lenient) in 0 of the other 4 runs.

| Run | Answer | Correct |
|---|---|---|
| Standard k10 | Insufficient evidence | ✗ |
| Standard k16 | Insufficient evidence | ✗ |
| Tuple-RAG | Insufficient evidence | ✗ |
| Tuples only | Insufficient evidence | ✗ |
| Tuples only, gated | Insufficient evidence | ✗ |
| Oracle chunks | Hydrocortisone | ✓ |
| Oracle + tuples | Hydrocortisone | ✓ |
| Oracle + tuples, gated | Hydrocortisone | ✓ |
| Zero-shot (CoT) | Hydrocortisone | ✓ |
| GPT-5.2 Standard | Hydrocortisone | ✓ |
| GPT-5.2 gated | Hydrocortisone | ✓ |

- Category (retrieval/extraction/wrong condition/generation/evaluation error/undetermined): retrieval
- Secondary category (optional): 
- Note: hop in Cortisol > Summary (cortisol as medication = hydrocortisone), chunk not in top 10; unconditioned fact, outside tuple scope; oracle runs right

> [!note]- Model response
> REASONING: The provided text discusses the general treatment goals for Congenital Adrenal Hyperplasia (CAH), including replacing glucocorticoids to suppress androgen excess and optimizing growth. However, the text does not specify which particular glucocorticoid (e.g., hydrocortisone, prednisone, dexamethasone) is preferred to minimize growth suppression in children. While clinical guidelines typically recommend hydrocortisone for this purpose due to its shorter half-life and lower potency compared to other glucocorticoids, this specific comparative evidence is absent from the provided articles and structured facts. Therefore, based strictly on the provided evidence, the specific preferred agent cannot be determined.
> 
> ANSWER: Insufficient evidence

> [!note]- Top-10 chunks (marked sentences with their neighbours)
> - rank 1 · Adrenogenital_syndrome › Classification 
> - rank 2 · Adrenogenital_syndrome › Summary 
> - rank 3 · Adrenogenital_syndrome › Treatment 
> - rank 4 · Adrenogenital_syndrome › Laboratory studies 
> - rank 5 · Adrenogenital_syndrome › Classical 
> - rank 6 · Adrenogenital_syndrome › Types 
> - rank 7 · Adrenogenital_syndrome › Nonclassical 
> - rank 8 · Adrenogenital_syndrome › Signs and symptoms 
> - rank 9 · Adrenogenital_syndrome › Clinical evaluation 
> - rank 10 · Cortisol › Other effects 

> [!note]- Kept tuples (42 of 50)
> - #428 · rank 1 : treatments to delay puberty or bone maturation indicated for optimization of growth (conditions: patients with congenital adrenal hyperplasia (CAH)) · verdicts: patients with congenital adrenal hyperplasia (CAH) → true
> - #426 · rank 2 : mineralocorticoid replacement and extra salt indicated for mineralocorticoid deficiency (conditions: patients with congenital adrenal hyperplasia (CAH)) · verdicts: patients with congenital adrenal hyperplasia (CAH) → true
> - #427 · rank 3 : testosterone or estrogen replacement indicated for sex hormone deficiency (conditions: patients with congenital adrenal hyperplasia (CAH); puberty) · verdicts: patients with congenital adrenal hyperplasia (CAH) → true; puberty → null
> - #389 · rank 4 : excess androgens causes early pubic hair and rapid growth (conditions: children with Congenital Adrenal Hyperplasia (CAH)) · verdicts: children with Congenital Adrenal Hyperplasia (CAH) → true
> - #177 · rank 5 : congenital adrenal hyperplasia causes acne (conditions: patients with congenital adrenal hyperplasia) · verdicts: patients with congenital adrenal hyperplasia → true
> - #404 · rank 6 : mild enzyme inefficiency in congenital adrenal hyperplasia associated with excessive or deficient sex hormone effects (conditions: childhood or adolescence) · verdicts: childhood or adolescence → true
> - #413 · rank 7 : signs of virilization suggests non-salt-wasting congenital adrenal hyperplasia (CAH) (conditions: boys) · verdicts: boys → null
> - #406 · rank 8 : ambiguous genitalia suggests classical congenital adrenal hyperplasia (CAH) (conditions: female infants) · verdicts: female infants → null
> - #393 · rank 9 : excess androgens causes virilization (conditions: adolescents with Congenital Adrenal Hyperplasia (CAH)) · verdicts: adolescents with Congenital Adrenal Hyperplasia (CAH) → null
> - #392 · rank 10 : excess androgens causes excessive facial hair (conditions: adolescents with Congenital Adrenal Hyperplasia (CAH)) · verdicts: adolescents with Congenital Adrenal Hyperplasia (CAH) → null
> - #391 · rank 11 : excess androgens causes failure of puberty to occur (sexual infantilism) (conditions: patients with Congenital Adrenal Hyperplasia (CAH)) · verdicts: patients with Congenital Adrenal Hyperplasia (CAH) → true
> - #390 · rank 12 : excess androgens causes precocious puberty (conditions: patients with Congenital Adrenal Hyperplasia (CAH)) · verdicts: patients with Congenital Adrenal Hyperplasia (CAH) → true
> - #421 · rank 13 : corticotropin stimulation test causes rise in 17α-hydroxyprogesterone (conditions: mild cases of 21-hydroxylase deficiency) · verdicts: mild cases of 21-hydroxylase deficiency → null
> - #399 · rank 14 : hypogonadism causes sexual infantilism (conditions: females with Congenital Adrenal Hyperplasia (CAH)) · verdicts: females with Congenital Adrenal Hyperplasia (CAH) → null
> - #388 · rank 15 : Congenital Adrenal Hyperplasia (CAH) associated with ambiguous genitalia (conditions: infants) · verdicts: infants → null
> - #7393 · rank 16 : corticosteroids may benefit tuberculosis (conditions: children) · verdicts: children → true
> - #385 · rank 17 : salt-wasting causes vomiting, dehydration, and death (conditions: patients with Congenital Adrenal Hyperplasia (CAH) with inadequate mineralocorticoids) · verdicts: patients with Congenital Adrenal Hyperplasia (CAH) with inadequate mineralocorticoids → null
> - #400 · rank 18 : hypogonadism causes abnormal pubertal development (conditions: females with Congenital Adrenal Hyperplasia (CAH)) · verdicts: females with Congenital Adrenal Hyperplasia (CAH) → null
> - #394 · rank 20 : excess androgens causes menstrual irregularity (conditions: adolescents with Congenital Adrenal Hyperplasia (CAH)) · verdicts: adolescents with Congenital Adrenal Hyperplasia (CAH) → null
> - #2597 · rank 22 : growth failure common in Crohn's disease (conditions: children) · verdicts: children → true
> - #414 · rank 23 : undermasculinization suggests rarer forms of congenital adrenal hyperplasia (CAH) (conditions: males) · verdicts: males → null
> - #429 · rank 24 : normalization of 17α-hydroxyprogesterone levels sign of overtreatment (conditions: patients with 21-hydroxylase deficiency) · verdicts: patients with 21-hydroxylase deficiency → null
> - #408 · rank 27 : early pubarche suggests congenital adrenal hyperplasia (CAH) (conditions: less severely affected females) · verdicts: less severely affected females → null
> - #8222 · rank 28 : untreated virilizing CAH leads to rapid postnatal growth and virilization (conditions: boys and girls) · verdicts: boys and girls → true
> - #397 · rank 29 : insufficient androgens and estrogens causes undervirilization resulting in apparent vulva (conditions: XY males with Congenital Adrenal Hyperplasia (CAH)) · verdicts: XY males with Congenital Adrenal Hyperplasia (CAH) → null
> - #2598 · rank 30 : inability to maintain growth suggests Crohn's disease (conditions: children) · verdicts: children → true
> - #2652 · rank 32 ★: hydrocortisone indicated for Crohn's disease (conditions: severe attacks) · verdicts: severe attacks → null
> - #2584 · rank 33 : potassium deficiency causes decrease in conversion of 11-deoxycortisol to cortisol (conditions: humans) · verdicts: humans → true
> - #412 · rank 34 : symptoms of hyponatremia and hypovolemia suggests salt-wasting congenital adrenal hyperplasia (CAH) (conditions: boys) · verdicts: boys → null
> - #695 · rank 35 : aromatase inhibitors used for delayed puberty and idiopathic short stature (conditions: males) · verdicts: males → null
> - #410 · rank 37 : hyperpigmentation suggests classical congenital adrenal hyperplasia (CAH) (conditions: males) · verdicts: males → null
> - #2599 · rank 38 : retardation of growth associated with Crohn's disease (conditions: children; puberty) · verdicts: children → true; puberty → null
> - #2580 · rank 39 : elevated cortisol levels leads to facial swelling and bloating (cortisol face) (conditions: rare hormonal disorders) · verdicts: rare hormonal disorders → true
> - #411 · rank 40 : penile enlargement suggests classical congenital adrenal hyperplasia (CAH) (conditions: males) · verdicts: males → null
> - #420 · rank 41 : salt-wasting phenotype associated with higher 17α-hydroxyprogesterone levels (conditions: classical 21-hydroxylase deficiency) · verdicts: classical 21-hydroxylase deficiency → null
> - #396 · rank 42 : Congenital Adrenal Hyperplasia (CAH) associated with shallow vagina (conditions: patients with Congenital Adrenal Hyperplasia (CAH)) · verdicts: patients with Congenital Adrenal Hyperplasia (CAH) → true
> - #395 · rank 44 : anovulation causes infertility (conditions: patients with Congenital Adrenal Hyperplasia (CAH)) · verdicts: patients with Congenital Adrenal Hyperplasia (CAH) → true
> - #386 · rank 45 : excess androgens causes clitoromegaly with phallic-like structure (conditions: patients with Congenital Adrenal Hyperplasia (CAH) with extreme virilization) · verdicts: patients with Congenital Adrenal Hyperplasia (CAH) with extreme virilization → null
> - #5207 · rank 46 : steroids causes weight gain or changes in body composition (conditions: patients taking steroids) · verdicts: patients taking steroids → true
> - #418 · rank 48 : classical 21-hydroxylase deficiency associated with elevated 17α-hydroxyprogesterone (conditions: classical 21-hydroxylase deficiency) · verdicts: classical 21-hydroxylase deficiency → null
> - #2583 · rank 49 : potassium deficiency causes decline in cortisol levels (conditions: humans) · verdicts: humans → true
> - #153 · rank 50 : acetazolamide contraindicated in treatment (conditions: adrenal insufficiency) · verdicts: adrenal insufficiency → true

> [!note]- Dropped tuples (8 of 50)
> - #403 · rank 19 : severe enzyme inefficiency in congenital adrenal hyperplasia associated with fetal changes and prenatal or perinatal problems (conditions: fetus; prenatal or perinatal period) · verdicts: fetus → false; prenatal or perinatal period → false
> - #6060 · rank 21 : propranolol superior to corticosteroids (conditions: severe infantile hemangiomas) · verdicts: severe infantile hemangiomas → false
> - #2175 · rank 25 : Additional nutritional support or growth hormone treats growth failure (conditions: children with chronic kidney disease) · verdicts: children with chronic kidney disease → false
> - #2575 · rank 26 : fetal cortisol production initiates production of fetal lung pulmonary surfactant (conditions: human pregnancy; gestational weeks 30-32) · verdicts: human pregnancy → false; gestational weeks 30-32 → false
> - #8221 · rank 31 : CAH evaluation recommended for diagnosis of CAH (conditions: newborns; bilateral inaccessible gonads) · verdicts: newborns → false; bilateral inaccessible gonads → null
> - #5196 · rank 36 : growth hormone deficiency increases risk of obesity (conditions: patients with growth hormone deficiency) · verdicts: patients with growth hormone deficiency → false
> - #2579 · rank 43 : high gestational cortisol associated with more rapid postnatal growth rates (conditions: marmoset infants; exposure during first trimester; later postnatal periods) · verdicts: marmoset infants → false; exposure during first trimester → null; later postnatal periods → true
> - #405 · rank 47 : mildest forms of congenital adrenal hyperplasia associated with interference with ovulation and fertility (conditions: adults) · verdicts: adults → false

> [!note]- Tuples in the whole store naming the gold answer, not retrieved (1)
> - #5461 ★: calcium or Vitamin D supplementation recommended for prevention of steroid-induced osteoporosis (conditions: patients taking glucocorticoids equivalent to >30 mg hydrocortisone (or >7.5 mg prednisolone) daily; duration of use >3 months) · verdicts: patients taking glucocorticoids equivalent to >30 mg hydrocortisone (or >7.5 mg prednisolone) daily → null; duration of use >3 months → null

> [!note]- Gold-article passages naming the gold answer, with their tuples
> **doc_0689** · Cortisol › Summary
>   · Cortisol is a steroid hormone in the glucocorticoid class of hormones and a stress hormone.
>   ★ When used as medication, it is known as hydrocortisone.
>   · Cortisol is produced in many animals, mainly by the zona fasciculata of the adrenal cortex in an adrenal gland.
>   Tuples from this passage:
> **doc_0691** · Cortisol › Health effects › Immune response
>   · Examples include inflammatory and rheumatoid diseases, as well as allergies.
>   ★ Low-dose topical hydrocortisone, available as a nonprescription medicine in some countries, is used to treat skin problems such as rashes and eczema.
>   · Cortisol inhibits production of interleukin 12 (IL-12), interferon gamma (IFN-gamma), IFN-alpha, and tumor necrosis factor alpha (TNF-alpha) by antigen-presenting cells (APCs) and T helper cells (Th1 cells), but upregulates interleukin 4, interleukin 10, and interleukin 13 by Th2 cells.
>   Tuples from this passage:

### E10 · question 62

> Which immunotherapy is most effective for lymphoma-spectrum disease in EBV-associated lymphoproliferative condition?

Gold: **Rituximab** · Model: **Tabelecleucel**

Gated repeats: right (lenient) in 0 of the other 4 runs.

| Run | Answer | Correct |
|---|---|---|
| Standard k10 | Tabelecleucel | ✗ |
| Standard k16 | Tabelecleucel | ✗ |
| Tuple-RAG | Tabelecleucel | ✗ |
| Tuples only | Tabelecleucel | ✗ |
| Tuples only, gated | Tabelecleucel | ✗ |
| Oracle chunks | Tabelecleucel | ✗ |
| Oracle + tuples | Tabelecleucel | ✗ |
| Oracle + tuples, gated | Tabelecleucel | ✗ |
| Zero-shot (CoT) | Rituximab | ✓ |
| GPT-5.2 Standard | tabelecleucel (Ebvallo) | ✗ |
| GPT-5.2 gated | Tabelecleucel (Ebvallo) | ✗ |

- Category (retrieval/extraction/wrong condition/generation/evaluation error/undetermined): generation
- Secondary category (optional): 
- Note: picked tabelecleucel over rituximab despite unmet conditions (post-HSCT, refractory; verdicts null, kept)

> [!note]- Model response
> REASONING: The question asks for the most effective immunotherapy for EBV-associated lymphoproliferative disease (LPD). The provided text explicitly states that tabelecleucel (Ebvallo) was granted marketing authorization as a monotherapy for patients who developed EBV+ LPD after hematopoietic stem cell transplantation and had refractory or relapsed disease. While rituximab is mentioned for specific subtypes like mucocutaneous ulcers or HLH, tabelecleucel is the only agent specifically approved and highlighted as a targeted immunotherapy (EBV-specific cytotoxic T cells) for the broader category of post-transplant EBV+ LPD in the provided evidence.
> 
> ANSWER: Tabelecleucel

> [!note]- Top-10 chunks (marked sentences with their neighbours)
> - rank 1 · Epstein–Barr_virus–associated_lymphoproliferative_diseases › Treatment ◆
>   ◆ tabelecleucel ( trade name ebvallo ) was granted marketing authorization under ‘ exceptional circumstances ’ on 16 december 2022 as monotherapy for the treatment of patients who are : at least 2 years of age ; had received a hematopoietic stem cell transplantation ; and then developed an ebv + lpd which was either refractory to or relapsed after receiving at least one therapy for their ebv + lpd.
>   · = = references = =
> - rank 2 · Epstein–Barr_virus–associated_lymphoproliferative_diseases › EBV-related and HIV-related LPD 
> - rank 3 · Epstein–Barr_virus–associated_lymphoproliferative_diseases › Post-transplant lymphoproliferative disorders 
> - rank 4 · Epstein–Barr_virus–associated_lymphoproliferative_diseases › EBV-associated reactive lymphoid proliferations 
> - rank 5 · Epstein–Barr_virus–associated_lymphoproliferative_diseases › Epstein–Barr virus-positive human herpes virus 8-associated B cell lymphoproliferative disorders ★
>   · g.
>   ★ rituximab, bortezomib ) have not given results that are sufficiently beneficial to make clear recommendations.
>   · pel reportedly has a median overall survival time of 4.
> - rank 6 · Epstein–Barr_virus–associated_lymphoproliferative_diseases › Summary 
> - rank 7 · Lymphoma › Summary 
> - rank 8 · Epstein–Barr_virus–associated_lymphoproliferative_diseases › Epstein–Barr virus-positive mucocutaneous ulcer ★
>   · in elderly individuals with no other cause for immunosuppression, ebv + mucocutaneous disease may exhibit a relapsing and remitting course with their ulcers worsening but then regressing spontaneously.
>   ★ persistent and / or severely symptomatic cases have had excellent responses to rituximab, a commercial monoclonal antibody directed against the cd20 protein present on b cells.
>   · individuals developing these ulcers as
> - rank 9 · Epstein–Barr_virus–associated_lymphoproliferative_diseases › Epstein–Barr virus-related hemophagocytic lymphohistiocytosis 
> - rank 10 · Epstein–Barr_virus–associated_lymphoproliferative_diseases › Hydroa vacciniforme-like lymphoproliferative disease 

> [!note]- Kept tuples (50 of 50)
> - #3049 · rank 1 ★: immune regimens including interferons and/or rituximab recommended for EBV+ lymphomatoid granulomatosis (conditions: grade II disease) · verdicts: grade II disease → null
> - #3050 · rank 2 ★: immune regimens including interferons and/or rituximab recommended for EBV+ lymphomatoid granulomatosis (conditions: severe grade I disease) · verdicts: severe grade I disease → null
> - #3098 · rank 3 ◆: Tabelecleucel (Ebvallo) indicated for EBV-positive lymphoproliferative disease (conditions: age >= 2 years; history of hematopoietic stem cell transplantation; disease refractory to at least one prior therapy) · verdicts: age >= 2 years → null; history of hematopoietic stem cell transplantation → null; disease refractory to at least one prior therapy → null
> - #3099 · rank 4 ◆: Tabelecleucel (Ebvallo) indicated for EBV-positive lymphoproliferative disease (conditions: age >= 2 years; history of hematopoietic stem cell transplantation; disease relapsed after at least one prior therapy) · verdicts: age >= 2 years → null; history of hematopoietic stem cell transplantation → null; disease relapsed after at least one prior therapy → null
> - #3048 · rank 5 : no therapy recommended for EBV+ lymphomatoid granulomatosis (conditions: grade I disease) · verdicts: grade I disease → null
> - #3071 · rank 6 : HLH-2004 chemotherapy protocol effective in Systemic EBV-positive T cell lymphoma of childhood (conditions: children; adolescents; young adults) · verdicts: children → null; adolescents → null; young adults → null
> - #3011 · rank 7 : intensive three-step sequential regimen (immunotherapy, cytoreduction, allogeneic hematopoietic stem cell transplant) recommended for Chronic active Epstein–Barr virus infection (CAEBV) (conditions: patients diagnosed with CAEBV) · verdicts: patients diagnosed with CAEBV → null
> - #7889 · rank 8 : EBV-associated lymphoproliferative disease (EBV+ LPD) increased risk of development of EBV+ LPD (conditions: immunodeficiency) · verdicts: immunodeficiency → null
> - #3052 · rank 9 : chemotherapy regimens (CHOP, ICE, or Hyper-CVAD) recommended for EBV+ lymphomatoid granulomatosis (conditions: grade III disease) · verdicts: grade III disease → null
> - #3085 · rank 10 : Epstein–Barr virus–associated aggressive NK cell leukemia (EBV+ ANKL) associated with EBV latency II phase (conditions: patients with EBV+ ANKL) · verdicts: patients with EBV+ ANKL → null
> - #3093 · rank 11 : discontinuation or reduction of immunosuppressive drugs recommended for EBV+ lymphoproliferative disorders (conditions: immunodeficiency due to causes other than HIV) · verdicts: immunodeficiency due to causes other than HIV → null
> - #3054 · rank 12 : chemotherapy regimens (CHOP, ICE, or Hyper-CVAD) recommended for EBV+ lymphomatoid granulomatosis (conditions: severe grade II disease) · verdicts: severe grade II disease → null
> - #3092 · rank 13 : anti-HIV combination drug regimens recommended for EBV-related and HIV-related lymphoproliferative disorders (conditions: HIV-positive individuals) · verdicts: HIV-positive individuals → null
> - #3047 · rank 14 : EBV+ lymphomatoid granulomatosis may progress to diffuse large B cell lymphoma (conditions: second lymphoid malignancy complication) · verdicts: second lymphoid malignancy complication → null
> - #8638 · rank 15 : autologous hematopoietic stem cell transplantation recommended for Epstein-Barr virus-associated peripheral T cell lymphoma, not otherwise specified (PTCL, NOS) (conditions: advanced stage disease; following induction therapy) · verdicts: advanced stage disease → null; following induction therapy → null
> - #3000 · rank 16 : EBV-positive reactive lymphoid hyperplasia progresses to EBV+ Hodgkin lymphoma (conditions: very rare cases) · verdicts: very rare cases → null
> - #3042 · rank 17 : EBV+ lymphomatoid granulomatosis may progress to Hodgkin lymphoma (conditions: second lymphoid malignancy complication) · verdicts: second lymphoid malignancy complication → null
> - #3044 · rank 18 : EBV+ lymphomatoid granulomatosis may progress to CD30+ anaplastic large cell lymphoma (conditions: second lymphoid malignancy complication) · verdicts: second lymphoid malignancy complication → null
> - #3036 · rank 19 : EBV+ lymphomatoid granulomatosis associated with immune deficiency (conditions: Wiskott–Aldrich syndrome) · verdicts: Wiskott–Aldrich syndrome → null
> - #2999 · rank 20 : EBV-positive reactive lymphoid hyperplasia associated with disseminated disorder (polymorphic lymphoproliferative disorder) (conditions: immunodeficient individuals) · verdicts: immunodeficient individuals → null
> - #3031 · rank 21 : EBV+ lymphomatoid granulomatosis associated with immune deficiency (conditions: common variable immunodeficiency) · verdicts: common variable immunodeficiency → null
> - #2995 · rank 22 : EBV-positive reactive lymphoid hyperplasia occurs in lymphoid tissue (conditions: immunodeficient individuals) · verdicts: immunodeficient individuals → null
> - #3064 · rank 23 : Plasmablastic lymphoma (PBL) associated with better survival rate (conditions: EBV-positive PBL) · verdicts: EBV-positive PBL → null
> - #3030 · rank 24 : EBV+ lymphomatoid granulomatosis associated with immune deficiency (conditions: HIV/AIDS) · verdicts: HIV/AIDS → null
> - #3083 · rank 25 : Epstein–Barr virus–associated aggressive NK cell leukemia (EBV+ ANKL) associated with tissue necrosis (conditions: patients with EBV+ ANKL) · verdicts: patients with EBV+ ANKL → null
> - #3019 · rank 26 : Immunodeficiency-related Burkitt lymphoma associated with EBV infection (conditions: 30% of cases) · verdicts: 30% of cases → null
> - #3033 · rank 27 : EBV+ lymphomatoid granulomatosis associated with immune deficiency (conditions: hypogammaglobulinemia) · verdicts: hypogammaglobulinemia → null
> - #3029 · rank 28 : EBV+ lymphomatoid granulomatosis associated with immune deficiency (conditions: subtle reductions in immune function) · verdicts: subtle reductions in immune function → null
> - #3072 · rank 29 : Epstein–Barr virus–associated aggressive NK cell leukemia (EBV+ ANKL) associated with B symptoms (weight loss, fever, night sweats) (conditions: patients with EBV+ ANKL) · verdicts: patients with EBV+ ANKL → null
> - #3045 · rank 30 : EBV+ lymphomatoid granulomatosis may progress to follicular lymphoma (conditions: second lymphoid malignancy complication) · verdicts: second lymphoid malignancy complication → null
> - #3055 · rank 31 : EBV+ lymphomatoid granulomatosis associated with medium survival time of ~4 years (conditions: all cases) · verdicts: all cases → null
> - #3001 · rank 32 : EBV-positive reactive lymphoid hyperplasia progresses to EBV+ diffuse large B-cell lymphoma of the elderly (conditions: very rare cases) · verdicts: very rare cases → null
> - #3010 · rank 33 ★: rituximab used for EBV-positive hemophagocytic lymphohistiocytosis (conditions: EBV-positive HLH) · verdicts: EBV-positive HLH → null
> - #3051 · rank 34 : high dose glucocorticoids recommended for EBV+ lymphomatoid granulomatosis (conditions: grade III disease) · verdicts: grade III disease → null
> - #3056 · rank 35 : EBV-positive Hodgkin lymphoma associated with higher incidence of adverse outcomes (conditions: older individuals) · verdicts: older individuals → null
> - #8840 · rank 36 : active treatment indicated for advanced-stage indolent lymphomas (conditions: advanced-stage indolent lymphoma; development of symptoms) · verdicts: advanced-stage indolent lymphoma → null; development of symptoms → null
> - #3053 · rank 37 : high dose glucocorticoids recommended for EBV+ lymphomatoid granulomatosis (conditions: severe grade II disease) · verdicts: severe grade II disease → null
> - #3074 · rank 38 : Epstein–Barr virus–associated aggressive NK cell leukemia (EBV+ ANKL) associated with enlarged spleen (conditions: patients with EBV+ ANKL) · verdicts: patients with EBV+ ANKL → null
> - #2998 · rank 39 : EBV-positive reactive lymphoid hyperplasia associated with higher numbers of EBV+ cells (conditions: immunodeficient individuals) · verdicts: immunodeficient individuals → null
> - #3032 · rank 40 : EBV+ lymphomatoid granulomatosis associated with immune deficiency (conditions: X-linked agammaglobulinemia) · verdicts: X-linked agammaglobulinemia → null
> - #8844 · rank 41 : Chimeric antigen receptor (CAR) T-cell therapy standard of care for refractory B-cell lymphoma (conditions: refractory B-cell lymphoma) · verdicts: refractory B-cell lymphoma → null
> - #3046 · rank 42 : EBV+ lymphomatoid granulomatosis may progress to chronic lymphocytic leukemia (conditions: second lymphoid malignancy complication) · verdicts: second lymphoid malignancy complication → null
> - #3043 · rank 43 : EBV+ lymphomatoid granulomatosis may progress to mycosis fungoides (conditions: second lymphoid malignancy complication) · verdicts: second lymphoid malignancy complication → null
> - #8832 · rank 44 : PD-1 inhibitors viable option for Hodgkin lymphoma (conditions: relapse after stem-cell transplantation) · verdicts: relapse after stem-cell transplantation → null
> - #3034 · rank 45 : EBV+ lymphomatoid granulomatosis associated with immune deficiency (conditions: sarcoidosis) · verdicts: sarcoidosis → null
> - #3080 · rank 46 : Epstein–Barr virus–associated aggressive NK cell leukemia (EBV+ ANKL) associated with liver damage (conditions: patients with EBV+ ANKL) · verdicts: patients with EBV+ ANKL → null
> - #8639 · rank 47 : chemotherapy alone associated with five-year overall survival rate <50% (conditions: advanced stage Epstein-Barr virus-associated peripheral T cell lymphoma, not otherwise specified (PTCL, NOS)) · verdicts: advanced stage Epstein-Barr virus-associated peripheral T cell lymphoma, not otherwise specified (PTCL, NOS) → null
> - #8841 · rank 48 : active treatment indicated for advanced-stage indolent lymphomas (conditions: advanced-stage indolent lymphoma; high tumor burden) · verdicts: advanced-stage indolent lymphoma → null; high tumor burden → null
> - #8849 · rank 49 : Bispecific antibodies alternative treatment for relapsed or refractory B-cell lymphoma (conditions: ineligible for CAR-T therapy) · verdicts: ineligible for CAR-T therapy → null
> - #8637 · rank 50 : intensive chemotherapy regimens (e.g., CHOP) recommended for Epstein-Barr virus-associated peripheral T cell lymphoma, not otherwise specified (PTCL, NOS) (conditions: advanced stage disease) · verdicts: advanced stage disease → null

> [!note]- Dropped tuples (0 of 50)
> none

> [!note]- Tuples in the whole store naming the gold answer, not retrieved (8)
> - #3015 ★: rituximab effective for EBV-positive mucocutaneous ulcer (conditions: persistent cases; severely symptomatic cases) · verdicts: persistent cases → null; severely symptomatic cases → null
> - #6588 ★: rituximab combined with methotrexate more effective than methotrexate alone (conditions: patients with rheumatoid arthritis) · verdicts: patients with rheumatoid arthritis → not evaluated
> - #8629 ★: CHOP regimen (± rituximab) has limited success in treating refractory or recurrent fibrin-associated diffuse large B cell lymphoma (FA-DLBCL) (conditions: refractory or recurrent disease) · verdicts: refractory or recurrent disease → null
> - #8656 ★: single chemotherapy drugs (e.g. methotrexate), multiple chemotherapy drug regimens (e.g. CHOP, R-CVP), Rituximab, bortezomib, thalidomide, interferon-alpha, interferon-gamma, bexarotene, gemcitabine, and hematopoietic stem cell transplantation used for treatment of Follicular T cell lymphoma (FTCL) (conditions: Stage III or IV disease) · verdicts: Stage III or IV disease → null
> - #8657 ★: bendamustine combined with rituximab recommended as front line treatment for Follicular T cell lymphoma (FTCL) (conditions: symptomatic advanced stage disease) · verdicts: symptomatic advanced stage disease → null
> - #8658 ★: rituximab combined with cyclophosphamide, doxorubicin, vincristine, and prednisone recommended as front line treatment for Follicular T cell lymphoma (FTCL) (conditions: symptomatic advanced stage disease) · verdicts: symptomatic advanced stage disease → null
> - #8838 ★: rituximab (with or without chemotherapy) accepted alternative for localized indolent lymphomas (conditions: localized indolent lymphoma; radiotherapy unavailable) · verdicts: localized indolent lymphoma → null; radiotherapy unavailable → null
> - #8842 ★: rituximab with bendamustine standard treatment for advanced-stage indolent lymphomas (conditions: advanced-stage indolent lymphoma; treatment initiated) · verdicts: advanced-stage indolent lymphoma → null; treatment initiated → null

> [!note]- Gold-article passages naming the gold answer, with their tuples
> **doc_0882** · Epstein–Barr_virus–associated_lymphoproliferative_diseases › EBV-associated reactive lymphoid proliferations › Epstein–Barr virus-related hemophagocytic lymphohistiocytosis
>   · Novel approaches to HLH particularly in cases of refractory or recurrent disease include the use of antithymocyte globulin, the DEP regimen (i.e.
>   ★ liposomal doxorubicin, etoposide, methylprednisolone), an anti-interferon gamma monoclonal antibody, and, particularly in patients with EBV+-HLH, rituximab.
>   Tuples from this passage:
>   - #3007 : dexamethasone + etoposide regimen recommended for induction therapy for EBV-positive hemophagocytic lymphohistiocytosis (conditions: primary HLH; young children) · verdicts: primary HLH → null; young children → null
>   - #3008 : pulse methylprednisolone preferred treatment for macrophage activation syndrome (conditions: patients with macrophage activation syndrome) · verdicts: patients with macrophage activation syndrome → null
>   - #3009 : allogenic hematopoietic stem cell transplantation with reduced intensity conditioning employed for primary HLH (conditions: primary HLH) · verdicts: primary HLH → null
>   - #3010 ★: rituximab used for EBV-positive hemophagocytic lymphohistiocytosis (conditions: EBV-positive HLH) · verdicts: EBV-positive HLH → null
> **doc_0884** · Epstein–Barr_virus–associated_lymphoproliferative_diseases › EBV-associated reactive lymphoid proliferations › Epstein–Barr virus-positive mucocutaneous ulcer
>   · In elderly individuals with no other cause for immunosuppression, EBV+ mucocutaneous disease may exhibit a relapsing and remitting course with their ulcers worsening but then regressing spontaneously.
>   ★ Persistent and/or severely symptomatic cases have had excellent responses to rituximab, a commercial monoclonal antibody directed against the CD20 protein present on B cells.
>   · Individuals developing these ulcers as a consequence of immunosuppressive therapy for other diseases generally have a remission after the dosages of the drugs used in their immunosuppressive treatment regimens are reduced.
>   Tuples from this passage:
>   - #3014 : EBV-positive mucocutaneous ulcer associated with spontaneous regression of ulcers (conditions: elderly individuals; no other cause for immunosuppression) · verdicts: elderly individuals → null; no other cause for immunosuppression → null
>   - #3015 ★: rituximab effective for EBV-positive mucocutaneous ulcer (conditions: persistent cases; severely symptomatic cases) · verdicts: persistent cases → null; severely symptomatic cases → null
>   - #3016 : reduction of immunosuppressive drug dosage leads to remission of EBV-positive mucocutaneous ulcer (conditions: ulcers developing as a consequence of immunosuppressive therapy) · verdicts: ulcers developing as a consequence of immunosuppressive therapy → null
> **doc_0886** · Epstein–Barr_virus–associated_lymphoproliferative_diseases › EBV+ B cell lymphoproliferative diseases › Epstein–Barr virus-positive Burkitt lymphoma
>   · The COCOX-M-IVAC regimen (systemic cyclophosphamide, vincristine, doxorubicin, and high-dose methotrexate alternating with ifosfamide, etoposide, and cytarabine plus intrathecal methotrexate and cytarabine) give event-free two-year response rates of >90% in both children and adults.
>   ★ Addition of rituximab, a monoclonal antibody against the CD20 antigen expressed on B cells, may be added to this or other multiple drug regimens.
>   · Autologous stem cell bone marrow transplantation has not improved the results of these regimens.
>   Tuples from this passage:
>   - #3017 : Epidemic Burkitt lymphoma associated with EBV infection (conditions: children 4-7 years old) · verdicts: children 4-7 years old → null
>   - #3018 : Sporadic Burkitt lymphoma associated with EBV infection (conditions: 10-15% of cases) · verdicts: 10-15% of cases → null
>   - #3019 : Immunodeficiency-related Burkitt lymphoma associated with EBV infection (conditions: 30% of cases) · verdicts: 30% of cases → null
>   - #3020 : Immunodeficiency-related Burkitt lymphoma occurs in HIV-induced AIDS (conditions: 30-40% of individuals) · verdicts: 30-40% of individuals → null
>   - #3021 : Immunodeficiency-related Burkitt lymphoma occurs in bone marrow or other organ transplant recipients (conditions: rare cases; received intensive chemotherapy) · verdicts: rare cases → null; received intensive chemotherapy → null
>   - #3022 : COCOX-M-IVAC chemotherapy regimen associated with event-free two-year response rates >90% (conditions: children) · verdicts: children → null
>   - #3023 : COCOX-M-IVAC chemotherapy regimen associated with event-free two-year response rates >90% (conditions: adults) · verdicts: adults → null
>   - #3024 : HIV-associated immunodeficiency-related Burkitt lymphoma treatment has success rates comparable to non-HIV Burkitt lymphoma treatment (conditions: coupled with treatment directed at HIV) · verdicts: coupled with treatment directed at HIV → null
>   - #3025 : Burkitt lymphoma chemotherapy regimens associated with poorer responses (conditions: adults >40 years old) · verdicts: adults >40 years old → null
>   - #3026 : Burkitt lymphoma cases refractory to chemotherapy associated with average overall three-year survival rates of ~7% (conditions: refractory to regimens) · verdicts: refractory to regimens → null
> **doc_0887** · Epstein–Barr_virus–associated_lymphoproliferative_diseases › EBV+ B cell lymphoproliferative diseases › Epstein–Barr virus-positive lymphomatoid granulomatosis
>   · Grade I disease may not need therapy and, in rare cases, remits spontaneously.
>   ★ Grade II and severe grade I disease is treated with immune regimens that include various interferons and/or rituximab, a monoclonal antibody against the B cell protein, CD20.
>   · Grade III and severe grade II disease are treated with either high dose glucocorticoids; chemotherapy regimens such as CHOP, ICE, or Hyper-CVAD; or combinations of these treatments.
>   ★ However, the efficacy of interferon-α and rituximab in EBV+G is disputed.) While EBV+ LG often responds to these treatments, there are no controlled clinical trials proving their long-term therapeutic value.
>   · Medium survival times for all cases of the disease are ~4 years with many cases progressing to other lymphoid malignancies that shorten survival times.
>   Tuples from this passage:
>   - #3027 : EBV+ lymphomatoid granulomatosis associated with male sex (conditions: middle aged) · verdicts: middle aged → null
>   - #3028 : EBV+ lymphomatoid granulomatosis presents as lung disorder with coughing, hemoptysis, shortness of breath, and multiple nodular lesions (conditions: 90% of cases) · verdicts: 90% of cases → null
>   - #3029 : EBV+ lymphomatoid granulomatosis associated with immune deficiency (conditions: subtle reductions in immune function) · verdicts: subtle reductions in immune function → null
>   - #3030 : EBV+ lymphomatoid granulomatosis associated with immune deficiency (conditions: HIV/AIDS) · verdicts: HIV/AIDS → null
>   - #3031 : EBV+ lymphomatoid granulomatosis associated with immune deficiency (conditions: common variable immunodeficiency) · verdicts: common variable immunodeficiency → null
>   - #3032 : EBV+ lymphomatoid granulomatosis associated with immune deficiency (conditions: X-linked agammaglobulinemia) · verdicts: X-linked agammaglobulinemia → null
>   - #3033 : EBV+ lymphomatoid granulomatosis associated with immune deficiency (conditions: hypogammaglobulinemia) · verdicts: hypogammaglobulinemia → null
>   - #3034 : EBV+ lymphomatoid granulomatosis associated with immune deficiency (conditions: sarcoidosis) · verdicts: sarcoidosis → null
>   - #3035 : EBV+ lymphomatoid granulomatosis associated with immune deficiency (conditions: methotrexate-treated rheumatoid arthritis) · verdicts: methotrexate-treated rheumatoid arthritis → null
>   - #3036 : EBV+ lymphomatoid granulomatosis associated with immune deficiency (conditions: Wiskott–Aldrich syndrome) · verdicts: Wiskott–Aldrich syndrome → null
>   - #3037 : EBV+ lymphomatoid granulomatosis associated with history of inflammatory/autoimmune diseases (conditions: chronic hepatitis) · verdicts: chronic hepatitis → null
>   - #3038 : EBV+ lymphomatoid granulomatosis associated with history of inflammatory/autoimmune diseases (conditions: ulcerative colitis) · verdicts: ulcerative colitis → null
>   - #3039 : EBV+ lymphomatoid granulomatosis associated with history of inflammatory/autoimmune diseases (conditions: retroperitoneal fibrosis) · verdicts: retroperitoneal fibrosis → null
>   - #3040 : EBV+ lymphomatoid granulomatosis associated with history of inflammatory/autoimmune diseases (conditions: primary biliary cholangitis) · verdicts: primary biliary cholangitis → null
>   - #3041 : EBV+ lymphomatoid granulomatosis may progress to lymphomatoid papulosis (conditions: non-malignant skin disease complication) · verdicts: non-malignant skin disease complication → null
>   - #3042 : EBV+ lymphomatoid granulomatosis may progress to Hodgkin lymphoma (conditions: second lymphoid malignancy complication) · verdicts: second lymphoid malignancy complication → null
>   - #3043 : EBV+ lymphomatoid granulomatosis may progress to mycosis fungoides (conditions: second lymphoid malignancy complication) · verdicts: second lymphoid malignancy complication → null
>   - #3044 : EBV+ lymphomatoid granulomatosis may progress to CD30+ anaplastic large cell lymphoma (conditions: second lymphoid malignancy complication) · verdicts: second lymphoid malignancy complication → null
>   - #3045 : EBV+ lymphomatoid granulomatosis may progress to follicular lymphoma (conditions: second lymphoid malignancy complication) · verdicts: second lymphoid malignancy complication → null
>   - #3046 : EBV+ lymphomatoid granulomatosis may progress to chronic lymphocytic leukemia (conditions: second lymphoid malignancy complication) · verdicts: second lymphoid malignancy complication → null
>   - #3047 : EBV+ lymphomatoid granulomatosis may progress to diffuse large B cell lymphoma (conditions: second lymphoid malignancy complication) · verdicts: second lymphoid malignancy complication → null
>   - #3048 : no therapy recommended for EBV+ lymphomatoid granulomatosis (conditions: grade I disease) · verdicts: grade I disease → null
>   - #3049 ★: immune regimens including interferons and/or rituximab recommended for EBV+ lymphomatoid granulomatosis (conditions: grade II disease) · verdicts: grade II disease → null
>   - #3050 ★: immune regimens including interferons and/or rituximab recommended for EBV+ lymphomatoid granulomatosis (conditions: severe grade I disease) · verdicts: severe grade I disease → null
>   - #3051 : high dose glucocorticoids recommended for EBV+ lymphomatoid granulomatosis (conditions: grade III disease) · verdicts: grade III disease → null
>   - #3052 : chemotherapy regimens (CHOP, ICE, or Hyper-CVAD) recommended for EBV+ lymphomatoid granulomatosis (conditions: grade III disease) · verdicts: grade III disease → null
>   - #3053 : high dose glucocorticoids recommended for EBV+ lymphomatoid granulomatosis (conditions: severe grade II disease) · verdicts: severe grade II disease → null
>   - #3054 : chemotherapy regimens (CHOP, ICE, or Hyper-CVAD) recommended for EBV+ lymphomatoid granulomatosis (conditions: severe grade II disease) · verdicts: severe grade II disease → null
>   - #3055 : EBV+ lymphomatoid granulomatosis associated with medium survival time of ~4 years (conditions: all cases) · verdicts: all cases → null
> **doc_0889** · Epstein–Barr_virus–associated_lymphoproliferative_diseases › EBV+ B cell lymphoproliferative diseases › Epstein–Barr virus-positive diffuse large B cell lymphoma, not otherwise specified
>   · Similarly, the Richter transformation of EBV+ CLL to EBV+ DLBCL occurs primarily in CLL cases treated with immunosuppressant drugs and therefore appears due in part to immunosuppression-related reactivation of the latent EBV infecting these CLL cells.
>   ★ Currant treatments for EBV+ and EBV- DLBCL use either R-CHOP (rituximab, chimeric anti-CD20 monoclonal antibody, cyclophosphamide, doxorubicin, vincristine, and prednisone or R-EPOCH rituximab, etoposide, prednisolone, vincristine, cyclophosphamide, and doxorubicin (R-EPOCH).
>   · Responses to these regimens are poor in EBV+ DLBCL (median survival two years), particularly in CLL-transformed EBV+ DLBCL (median survival four months).
>   Tuples from this passage:
>   - #3057 : Epstein–Barr virus-positive diffuse large B cell lymphoma (EBV+ DLBCL) associated with more aggressive disease course (conditions: elderly adults) · verdicts: elderly adults → null
>   - #3058 : Epstein–Barr virus-positive diffuse large B cell lymphoma (EBV+ DLBCL) associated with latency III EBV gene expression (conditions: elderly adults) · verdicts: elderly adults → null
>   - #3059 : Epstein–Barr virus-positive diffuse large B cell lymphoma (EBV+ DLBCL) associated with latency II EBV gene expression (conditions: younger patients) · verdicts: younger patients → null
>   - #3060 : R-CHOP or R-EPOCH regimen associated with poor response (median survival two years) (conditions: EBV+ DLBCL) · verdicts: EBV+ DLBCL → null
>   - #3061 : R-CHOP or R-EPOCH regimen associated with poor response (median survival four months) (conditions: CLL-transformed EBV+ DLBCL) · verdicts: CLL-transformed EBV+ DLBCL → null
> **doc_2447** · Epstein–Barr_virus–associated_lymphoproliferative_diseases › EBV+ B cell lymphoproliferative diseases › Epstein–Barr virus-positive diffuse large B cell lymphoma, not otherwise specified › Epstein–Barr virus–associated diffuse large B cell lymphoma associated with chronic inflammation › Fibrin-associated diffuse large B cell lymphoma
>   · Removal of the tissues along with any associated foreign implant is usually curative.
>   ★ Refractory or recurrent disease has been treated with the CHOP (± rituximab) with only limited success.
>   Tuples from this passage:
>   - #8625 : fibrin-associated diffuse large B cell lymphoma (FA-DLBCL) occurs in immunologically competent individuals (conditions: immunologically competent) · verdicts: immunologically competent → null
>   - #8626 : fibrin-associated diffuse large B cell lymphoma (FA-DLBCL) associated with life-threatening cardiovascular symptoms (e.g., strokes) (conditions: lesion location in heart (e.g., on myxomas or prosthetic valves); lesion location in vasculature (e.g., on thrombus-laden vascular grafts)) · verdicts: lesion location in heart (e.g., on myxomas or prosthetic valves) → null; lesion location in vasculature (e.g., on thrombus-laden vascular grafts) → null
>   - #8627 : fibrin-associated diffuse large B cell lymphoma (FA-DLBCL) associated with indolent course without spreading beyond site of origin (conditions: absence of cardiovascular complications) · verdicts: absence of cardiovascular complications → null
>   - #8628 : removal of tissues and associated foreign implant curative for fibrin-associated diffuse large B cell lymphoma (FA-DLBCL) (conditions: patients with FA-DLBCL) · verdicts: patients with FA-DLBCL → null
>   - #8629 ★: CHOP regimen (± rituximab) has limited success in treating refractory or recurrent fibrin-associated diffuse large B cell lymphoma (FA-DLBCL) (conditions: refractory or recurrent disease) · verdicts: refractory or recurrent disease → null
> **doc_2448** · Epstein–Barr_virus–associated_lymphoproliferative_diseases › EBV+ B cell lymphoproliferative diseases › Epstein–Barr virus-positive human herpes virus 8-associated B cell lymphoproliferative disorders
>   · CHOP or EPOCH drug regimens), antiviral agents, and/or experimental drugs (e.g.
>   ★ rituximab, bortezomib) have not given results that are sufficiently beneficial to make clear recommendations.
>   · PEL reportedly has a median overall survival time of 4.8 months and one-, three-, and five-year overall survival rates of 30%, 18%, and 17%, respectively.
>   Tuples from this passage:
> **doc_2452** · Epstein–Barr_virus–associated_lymphoproliferative_diseases › EBV+ NK/T cell lymphoproliferative diseases › Peripheral T-cell lymphomas › Angioimmunoblastic T cell lymphoma › Follicular T cell lymphoma
>   · CHOP, R-CVP (i.e.
>   ★ rituximab, cytoxin, vincristine, prednisone); with Rituximab, bortezomib, thalidomide, interferon-alpha, interferon-gamma, bexarotene, gemcitabine; and with hematopoietic stem cell transplantation.
>   · Responses to these treatments were variable and often disappointing.
>   ★ Most recently, however, bendamustine combined with rituximab or rituximab combined with cyclophosphamide, doxorubicin, vincristine, and prednisone have achieved partial response rates of >90% even in patients with advanced stage disease.
>   · While complete remission rates are substantially lower than 90% and treated patients have inevitably relapsed, these regimens are recommended front-line treatments for symptomatic advanced stage follicular lymphoma.
>   Tuples from this passage:
>   - #8655 : surgery, X-ray therapy, PUVA therapy, topical steroids, chlormethine, and/or carmustine used for treatment of Follicular T cell lymphoma (FTCL) (conditions: Stage I or II localized disease) · verdicts: Stage I or II localized disease → null
>   - #8656 ★: single chemotherapy drugs (e.g. methotrexate), multiple chemotherapy drug regimens (e.g. CHOP, R-CVP), Rituximab, bortezomib, thalidomide, interferon-alpha, interferon-gamma, bexarotene, gemcitabine, and hematopoietic stem cell transplantation used for treatment of Follicular T cell lymphoma (FTCL) (conditions: Stage III or IV disease) · verdicts: Stage III or IV disease → null
>   - #8657 ★: bendamustine combined with rituximab recommended as front line treatment for Follicular T cell lymphoma (FTCL) (conditions: symptomatic advanced stage disease) · verdicts: symptomatic advanced stage disease → null
>   - #8658 ★: rituximab combined with cyclophosphamide, doxorubicin, vincristine, and prednisone recommended as front line treatment for Follicular T cell lymphoma (FTCL) (conditions: symptomatic advanced stage disease) · verdicts: symptomatic advanced stage disease → null
> **doc_2509** · Lymphoma › Treatment › Non-Hodgkin lymphoma
>   · Aggressive B-cell lymphomas, like diffuse large B-cell lymphoma (DLBCL) and high-grade B-cell lymphoma, are typically treated with combination chemotherapy, with the goal of complete cure.
>   ★ The most common regimen is rituximab, an immunotherapy that targets the CD20 protein expressed on B-cells, combined with CHOP chemotherapy (R-CHOP), which has been the first-line standard for over 20 years.
>   · Polatuzumab vedotin, an antibody-drug conjugate that targets the CD79b protein on B-cells to deliver monomethyl auristatin E, was  introduced as an alternative to R-CHOP following FDA approval in 2023, through the Pola-R-CHP regimen, where it replaces the mitotic inhibitor, vincristine (Oncovin).
>   · 5-year overall survival for both early-stage follicular and marginal zone lymphoma treated with radiotherapy have been reported to exceed 85%.
>   ★ Rituximab, both with and without chemotherapy, is also an accepted alternative for patients where radiotherapy is unavailable as a treatment.
>   · Contrary to localised disease, advanced-stage indolent lymphomas are often treated with watchful waiting when patients are asymptomatic and have a low tumour burden, as early treatment has not been shown to improve overall survival.
>   · Treatment is indicated following development of symptoms or high tumor burden.
>   ★ When initiated, standard treatment includes rituximab with bendamustine, an alkylating chemotherapeutic agent with DNA-damaging properties, however, combinations of rituximab and other chemotherapies are used as well.
>   · In other lymphomas, like chronic lymphocytic leukemia/small lymphocytic lymphoma (CLL/SLL), Bruton's tyrosine kinase (BTK) inhibitors, a targeted therapy that prevents B-cells from growing by blocking B-cell receptor signalling, are widely used as standard chemotherapy-free treatments.
>   Tuples from this passage:
>   - #8835 : R-CHOP regimen first line standard for aggressive B-cell lymphomas (e.g., DLBCL, high-grade B-cell lymphoma) (conditions: aggressive B-cell lymphoma) · verdicts: aggressive B-cell lymphoma → null
>   - #8836 : Pola-R-CHP regimen alternative to R-CHOP regimen (conditions: aggressive B-cell lymphoma) · verdicts: aggressive B-cell lymphoma → null
>   - #8837 : involved-site radiotherapy treatment option for localized indolent lymphomas (especially stage I follicular lymphoma) (conditions: localized indolent lymphoma; stage I follicular lymphoma) · verdicts: localized indolent lymphoma → null; stage I follicular lymphoma → null
>   - #8838 ★: rituximab (with or without chemotherapy) accepted alternative for localized indolent lymphomas (conditions: localized indolent lymphoma; radiotherapy unavailable) · verdicts: localized indolent lymphoma → null; radiotherapy unavailable → null
>   - #8839 : watchful waiting treatment strategy for advanced-stage indolent lymphomas (conditions: advanced-stage indolent lymphoma; asymptomatic; low tumor burden) · verdicts: advanced-stage indolent lymphoma → null; asymptomatic → null; low tumor burden → null
>   - #8840 : active treatment indicated for advanced-stage indolent lymphomas (conditions: advanced-stage indolent lymphoma; development of symptoms) · verdicts: advanced-stage indolent lymphoma → null; development of symptoms → null
>   - #8841 : active treatment indicated for advanced-stage indolent lymphomas (conditions: advanced-stage indolent lymphoma; high tumor burden) · verdicts: advanced-stage indolent lymphoma → null; high tumor burden → null
>   - #8842 ★: rituximab with bendamustine standard treatment for advanced-stage indolent lymphomas (conditions: advanced-stage indolent lymphoma; treatment initiated) · verdicts: advanced-stage indolent lymphoma → null; treatment initiated → null
>   - #8843 : Bruton's tyrosine kinase (BTK) inhibitors standard chemotherapy free treatment for chronic lymphocytic leukemia/small lymphocytic lymphoma (CLL/SLL) (conditions: CLL/SLL) · verdicts: CLL/SLL → null

### E11 · question 72

> Which migraine prophylactic medication is preferred for a patient with comorbid asthma?

Gold: **Topiramate** · Model: **Amitriptyline**

Gated repeats: right (lenient) in 1 of the other 4 runs.

| Run | Answer | Correct |
|---|---|---|
| Standard k10 | Topiramate | ✓ |
| Standard k16 | Topiramate | ✓ |
| Tuple-RAG | Amitriptyline | ✗ |
| Tuples only | Amitriptyline | ✗ |
| Tuples only, gated | Amitriptyline | ✗ |
| Oracle chunks | Insufficient evidence | ✗ |
| Oracle + tuples | CGRP inhibitors | ✗ |
| Oracle + tuples, gated | CGRP inhibitors | ✗ |
| Zero-shot (CoT) | Topiramate | ✓ |
| GPT-5.2 Standard | Amitriptyline | ✗ |
| GPT-5.2 gated | Amitriptyline | ✗ |

- Category (retrieval/extraction/wrong condition/generation/evaluation error/undetermined): evaluation error
- Secondary category (optional): 
- Note: valid alternative: corpus lists topiramate, amitriptyline, CGRP inhibitors; only beta blockers excluded by asthma; #506 amitriptyline similar efficacy to topiramate

> [!note]- Model response
> REASONING: The patient has comorbid asthma, which is a contraindication for beta-blockers (such as propranolol) and NSAIDs/aspirin due to the risk of bronchospasm. The evidence lists amitriptyline as a medication indicated for the prevention of migraine. Among the common prophylactic options mentioned (beta-blockers, topiramate, amitriptyline, CGRP inhibitors), amitriptyline does not have a listed contraindication for asthma in the provided facts, whereas beta-blockers are explicitly contraindicated in bronchial asthma. Therefore, amitriptyline is the preferred choice among the standard options provided.
> 
> ANSWER: Amitriptyline

> [!note]- Top-10 chunks (marked sentences with their neighbours)
> - rank 1 · Propranolol › Medical uses 
> - rank 2 · Benzodiazepine › Contraindications 
> - rank 3 · Migraine › Acute treatment 
> - rank 4 · Nonsteroidal_anti-inflammatory_drug › Adverse effects 
> - rank 5 · Migraine › Prevention ★
>   · in particular, preventative drugs are recommended for individuals that experience more than 4 migraines per month, as well as for those where acute treatment does not work well.
>   ★ preventive medications include beta blockers, topiramate, and calcitonin gene related peptides ( cgrp ) inhibitors like erenumab and galcanezumab.
>   · according to the european headache federation and american headache society, cgrp targeting therapies — which include both gepants and monoclonal antibodies — are a first - line option for migraine prevention.
> - rank 6 · Amitriptyline › Medical uses ◆
>   ◆ amitriptyline is indicated for the treatment of major depressive disorder, neuropathic pain, and for the prevention of migraine and chronic tension headache.
>   · it can be used for the treatment of nocturnal enuresis in children older than 6 after other treatments have failed.
> - rank 7 · Acetazolamide › Medical uses 
> - rank 8 · Beta_blocker › Medical uses 
> - rank 9 · Attention_deficit_hyperactivity_disorder › Comorbidities 
> - rank 10 · Propranolol › Medical uses 

> [!note]- Kept tuples (46 of 50)
> - #6048 · rank 1 : propranolol indicated for migraine prevention · verdicts: none
> - #4840 · rank 2 : preventive medications recommended for migraine prevention (conditions: more than 4 migraines per month) · verdicts: more than 4 migraines per month → null
> - #4841 · rank 3 : preventive medications recommended for migraine prevention (conditions: acute treatment does not work well) · verdicts: acute treatment does not work well → null
> - #4789 · rank 4 : Gepants indicated for migraine attacks (conditions: triptans ineffective; triptans not suitable) · verdicts: triptans ineffective → null; triptans not suitable → null
> - #4788 · rank 5 : Triptans recommended as first line therapy for moderate to severe migraine attacks · verdicts: none
> - #4790 · rank 6 : Opioids recommended against migraine treatment · verdicts: none
> - #3904 · rank 7 : labetalol contraindicated in hypertension treatment (conditions: asthma) · verdicts: asthma → true
> - #8126 · rank 9 : aspirin/paracetamol/caffeine combination recommended as first line for migraine (conditions: patients with migraine) · verdicts: patients with migraine → true
> - #817 · rank 10 : Aspirin contraindicated in asthma treatment (conditions: patients with asthma with history of adverse reaction to Aspirin) · verdicts: patients with asthma with history of adverse reaction to Aspirin → null
> - #5120 · rank 11 : traditional NSAID contraindicated with COX-2 inhibitor (conditions: concurrent use) · verdicts: concurrent use → null
> - #5674 · rank 12 : dipipanone not recommended for new patients (conditions: new patients) · verdicts: new patients → null
> - #818 · rank 13 : beta-blockers contraindicated in asthma treatment (conditions: patients with asthma with history of adverse reaction to beta-blockers) · verdicts: patients with asthma with history of adverse reaction to beta-blockers → null
> - #4870 · rank 14 : preventive therapy reduces risk of stroke (conditions: migraine with aura) · verdicts: migraine with aura → null
> - #4850 · rank 15 : triptan use >10 days/month increases risk of medication overuse headache (conditions: frequent use of triptans) · verdicts: frequent use of triptans → null
> - #5672 · rank 16 : pentazocine not recommended for new patients (conditions: new patients) · verdicts: new patients → null
> - #1416 · rank 17 : betaxolol contraindicated in treatment (conditions: hypersensitivity to betaxolol) · verdicts: hypersensitivity to betaxolol → null
> - #2416 · rank 18 : combination therapy with citalopram potentially more effective for prevention of migraines (conditions: refractory migraine cases) · verdicts: refractory migraine cases → null
> - #819 · rank 19 : nonsteroidal anti-inflammatory drugs (NSAIDs) contraindicated in asthma treatment (conditions: patients with asthma with history of adverse reaction to NSAIDs) · verdicts: patients with asthma with history of adverse reaction to NSAIDs → null
> - #155 · rank 20 : acetazolamide contraindicated in treatment (conditions: hypersensitivity to acetazolamide) · verdicts: hypersensitivity to acetazolamide → null
> - #6437 · rank 21 : ramelteon contraindicated with fluvoxamine (conditions: patients taking fluvoxamine) · verdicts: patients taking fluvoxamine → null
> - #4908 · rank 22 : misoprostol associated with headache (conditions: patients taking oral misoprostol for prevention of gastric ulcers) · verdicts: patients taking oral misoprostol for prevention of gastric ulcers → null
> - #4867 · rank 23 : migraine with aura increases risk of coronary artery disease · verdicts: none
> - #1388 · rank 24 : non-selective beta blockers recommended against asthma management (conditions: asthma) · verdicts: asthma → true
> - #4847 · rank 25 : ergotamines recommended for acute migraine attacks (conditions: headaches unresponsive to over-the-counter pain medications) · verdicts: headaches unresponsive to over-the-counter pain medications → null
> - #5109 · rank 27 : aspirin contraindicated in pain relief or anti-inflammatory therapy (conditions: salicylate intolerance) · verdicts: salicylate intolerance → null
> - #6821 · rank 28 : sildenafil contraindicated in patients taking soluble guanylyl cyclase stimulators (conditions: concomitant use of riociguat) · verdicts: concomitant use of riociguat → null
> - #3903 · rank 30 : labetalol contraindicated in hypertension treatment (conditions: history of obstructive airway disease) · verdicts: history of obstructive airway disease → true
> - #834 · rank 31 : daily medication regimen recommended for asthma not well controlled with ICS/formoterol (conditions: patients >12 years) · verdicts: patients >12 years → null
> - #787 · rank 32 : as-needed medication sufficient for control asthma (conditions: mild asthma) · verdicts: mild asthma → null
> - #6071 · rank 33 : propranolol contraindicated in cardiovascular and respiratory conditions (conditions: known hypersensitivity to propranolol) · verdicts: known hypersensitivity to propranolol → null
> - #6069 · rank 34 : propranolol contraindicated in cardiovascular and respiratory conditions (conditions: bronchial asthma) · verdicts: bronchial asthma → true
> - #4828 · rank 35 : routine neuroimaging recommended against migraine diagnosis (conditions: patients meeting clinical criteria for migraine) · verdicts: patients meeting clinical criteria for migraine → true
> - #788 · rank 36 : high-dose medication required for control asthma (conditions: severe asthma) · verdicts: severe asthma → null
> - #2544 · rank 37 : sublingual nitroglycerine indicated for complement to anti-anginal treatments (conditions: refractory and recurrent angina) · verdicts: refractory and recurrent angina → null
> - #4934 · rank 38 : misoprostol contraindicated in medical treatment for missed abortion (conditions: bronchial asthma) · verdicts: bronchial asthma → true
> - #4137 · rank 39 : low-molecular-weight heparin (LMWH) contraindicated in anticoagulation therapy (conditions: known allergy to LMWH) · verdicts: known allergy to LMWH → null
> - #4797 · rank 40 : status migrainosus interferes with oral medication intake (conditions: migraine attack lasting >72 hours despite treatment) · verdicts: migraine attack lasting >72 hours despite treatment → null
> - #506 · rank 41 ★◆: amitriptyline similar efficacy to topiramate (conditions: adults; migraine prevention) · verdicts: adults → null; migraine prevention → true
> - #6822 · rank 42 : sildenafil contraindicated in patients with known hypersensitivity to sildenafil (conditions: known hypersensitivity to sildenafil) · verdicts: known hypersensitivity to sildenafil → null
> - #6072 · rank 43 : propranolol contraindicated in cardiovascular and respiratory conditions (conditions: reversible airway diseases) · verdicts: reversible airway diseases → true
> - #833 · rank 44 : additional medication used for persistent asthma symptoms (conditions: older individuals) · verdicts: older individuals → null
> - #4138 · rank 45 : low-molecular-weight heparin (LMWH) contraindicated in anticoagulation therapy (conditions: known allergy to heparin) · verdicts: known allergy to heparin → null
> - #4866 · rank 47 : migraine with aura increases risk of myocardial infarction · verdicts: none
> - #4808 · rank 48 : migraine associated with phonophobia · verdicts: none
> - #4846 · rank 49 : anti-nausea medications recommended for migraine-related nausea (conditions: presence of nausea) · verdicts: presence of nausea → null
> - #5110 · rank 50 : aspirin contraindicated in pain relief or anti-inflammatory therapy (conditions: generalized drug intolerance to NSAIDs) · verdicts: generalized drug intolerance to NSAIDs → null

> [!note]- Dropped tuples (4 of 50)
> - #4848 · rank 8 : opioids contraindicated in acute migraine treatment (conditions: all patients) · verdicts: all patients → false
> - #8128 · rank 26 : aspirin/paracetamol/caffeine combination superior to paracetamol alone (conditions: patients with tension headache) · verdicts: patients with tension headache → false
> - #8129 · rank 29 : aspirin/paracetamol/caffeine combination superior to placebo (conditions: patients with tension headache) · verdicts: patients with tension headache → false
> - #8131 · rank 46 : paracetamol/caffeine combination recommended as first choice for self-medication of tension headache (conditions: patients with tension headache) · verdicts: patients with tension headache → false

> [!note]- Tuples in the whole store naming the gold answer, not retrieved (32)
> - #507 ★◆: amitriptyline higher adverse effects than topiramate (conditions: adults; migraine prevention) · verdicts: adults → null; migraine prevention → true
> - #7260 ★: topiramate associated with birth defects (cleft lip and palate) (conditions: pregnant women) · verdicts: pregnant women → null
> - #7261 ★: topiramate not contraindicated for breastfeeding (conditions: lactating women) · verdicts: lactating women → null
> - #7262 ★: infant diarrhea or poor weight gain suggests need for monitoring during topiramate exposure (conditions: breastfed infants) · verdicts: breastfed infants → null
> - #7263 ★: topiramate indicated for epilepsy treatment (conditions: children) · verdicts: children → null
> - #7264 ★: topiramate indicated for Lennox-Gastaut syndrome treatment (conditions: children) · verdicts: children → null
> - #7265 ★: topiramate ineffective for chronic low back pain · verdicts: none
> - #7266 ★: topiramate ineffective for diabetic neuropathy · verdicts: none
> - #7267 ★: topiramate recommended for alcohol use disorder · verdicts: none
> - #7270 ★: topiramate causes weight loss (conditions: binge eating disorder) · verdicts: binge eating disorder → null
> - #7271 ★: topiramate causes weight loss (conditions: atypical antipsychotic-induced weight gain) · verdicts: atypical antipsychotic-induced weight gain → null
> - #7272 ★: topiramate impairs heat regulation (conditions: children) · verdicts: children → null
> - #7273 ★: topiramate use in first trimester increases risk of cleft lip or cleft palate in infants (conditions: pregnant women) · verdicts: pregnant women → null
> - #7274 ★: topiramate associated with metabolic acidosis of clinical importance (conditions: strong inhibition of carbonic anhydrase) · verdicts: strong inhibition of carbonic anhydrase → null
> - #7275 ★: topiramate causes acute myopia and secondary angle closure glaucoma (conditions: high dose of topiramate) · verdicts: high dose of topiramate → null
> - #7276 ★: discontinuation of topiramate halts progression of ocular damage from topiramate-induced acute myopia and secondary angle closure glaucoma (conditions: acute myopia and secondary angle closure glaucoma) · verdicts: acute myopia and secondary angle closure glaucoma → null
> - #7277 ★: discontinuation of topiramate reverses visual impairment from topiramate-induced acute myopia and secondary angle closure glaucoma (conditions: acute myopia and secondary angle closure glaucoma) · verdicts: acute myopia and secondary angle closure glaucoma → null
> - #7278 ★: topiramate increases risk of congenital malformations (conditions: pregnant women) · verdicts: pregnant women → null
> - #7279 ★: topiramate increases risk of cleft lip (conditions: pregnant women) · verdicts: pregnant women → null
> - #7280 ★: topiramate increases risk of cleft palate (conditions: pregnant women) · verdicts: pregnant women → null
> - #7281 ★: piracetam treats cognitive and word-finding difficulties caused by topiramate (conditions: cognitive and word-finding difficulties) · verdicts: cognitive and word-finding difficulties → null
> - #7282 ★: zinc treats carbonation dysgeusia caused by topiramate (conditions: carbonation dysgeusia) · verdicts: carbonation dysgeusia → null
> - #7283 ★: zinc prevents carbonation dysgeusia caused by topiramate (conditions: carbonation dysgeusia) · verdicts: carbonation dysgeusia → null
> - #7284 ★: topiramate overdose associated with hallucinations (conditions: children) · verdicts: children → null
> - #7285 ★: topiramate associated with inconclusive effectiveness in reducing seizures (conditions: infants aged 1 to 36 months) · verdicts: infants aged 1 to 36 months → null
> - #7286 ★: topiramate associated with rarely severe adverse effects (upper respiratory tract infection, loss of appetite) (conditions: infants aged 1 to 36 months) · verdicts: infants aged 1 to 36 months → null
> - #7949 ★: topiramate plasma concentration typically less than 10 mg/L (conditions: therapeutic administration) · verdicts: therapeutic administration → true
> - #7950 ★: topiramate plasma concentration ranges from 10 to 150 mg/L (conditions: overdose) · verdicts: overdose → false
> - #8671 ★: topiramate second line therapy for essential tremor (conditions: failure of first-line treatments; medication intolerance to first-line treatments) · verdicts: failure of first-line treatments → not evaluated; medication intolerance to first-line treatments → not evaluated
> - #8672 ★: topiramate effective for limb tremors (conditions: essential tremor; dose of 200 mg) · verdicts: essential tremor → not evaluated; dose of 200 mg → not evaluated
> - #8673 ★: topiramate increases risk of weight loss, anorexia, cognitive impairment, or kidney stones (conditions: essential tremor) · verdicts: essential tremor → not evaluated
> - #8801 ★: lithium used as augmentation for topiramate (conditions: major depressive disorder; inadequate response to antidepressant therapy) · verdicts: major depressive disorder → not evaluated; inadequate response to antidepressant therapy → not evaluated

> [!note]- Gold-article passages naming the gold answer, with their tuples
> **doc_1479** · Migraine › Management › Prevention
>   · In particular, preventative drugs are recommended for individuals that experience more than 4 migraines per month, as well as for those where acute treatment does not work well.
>   ★ Preventive medications include beta blockers, topiramate, and calcitonin gene related peptides (CGRP) inhibitors like erenumab and galcanezumab.
>   · According to the European Headache Federation and American Headache Society, CGRP targeting therapies—which include both gepants and monoclonal antibodies—are a first-line option for migraine prevention.
>   Tuples from this passage:
>   - #4837 : improving sleep patterns reduces migraine frequency (conditions: adults; chronic migraines) · verdicts: adults → null; chronic migraines → null
>   - #4838 : Cognitive Behavioral Therapy (CBT) decreases migraine frequency and intensity (conditions: children and adolescents) · verdicts: children and adolescents → null
>   - #4839 : biofeedback decreases migraine frequency and intensity (conditions: children and adolescents) · verdicts: children and adolescents → null
>   - #4840 : preventive medications recommended for migraine prevention (conditions: more than 4 migraines per month) · verdicts: more than 4 migraines per month → null
>   - #4841 : preventive medications recommended for migraine prevention (conditions: acute treatment does not work well) · verdicts: acute treatment does not work well → null
>   - #4842 : Botox injections used for migraine prevention (conditions: chronic migraines; failure of other medications) · verdicts: chronic migraines → null; failure of other medications → null
>   - #4843 : triptans recommended for menstrual migraine prevention (conditions: predictable menstrual migraines) · verdicts: predictable menstrual migraines → null
> **doc_2158** · Topiramate › Summary
>   ★ Topiramate, marketed as Topamax among other names, is an oral medication primarily prescribed for the treatment of epilepsy and the prophylaxis of migraines.
>   · For epilepsy, this includes treatment for generalized or focal seizures.
>   · Serious side effects may include suicidal ideation, increased ammonia levels resulting in encephalopathy, and kidney stones.
>   ★ Topiramate can cause birth defects, including cleft lip and palate.
>   · Risks and benefits should be carefully discussed with the full treatment team.
>   ★ Topiramate is considered "probably compatible" with lactation and is not contraindicated for breastfeeding, though monitoring of the infant for diarrhea or poor weight gain may be considered.
>   · Its mechanism of action is unclear.
>   ★ Topiramate was first synthesized in a search for an oral hypoglycemic agent; however, it received its initial approval as an anticonvulsant in 1996.
>   · It is available as a generic medication.
>   Tuples from this passage:
>   - #7260 ★: topiramate associated with birth defects (cleft lip and palate) (conditions: pregnant women) · verdicts: pregnant women → null
>   - #7261 ★: topiramate not contraindicated for breastfeeding (conditions: lactating women) · verdicts: lactating women → null
>   - #7262 ★: infant diarrhea or poor weight gain suggests need for monitoring during topiramate exposure (conditions: breastfed infants) · verdicts: breastfed infants → null
> **doc_2159** · Topiramate › Medical uses
>   ★ Topiramate is used to treat epilepsy in children and adults, and it was originally used as an anticonvulsant.
>   · In children, it is indicated for the treatment of Lennox-Gastaut syndrome, a disorder that causes seizures and developmental delay.
>   · It is most frequently prescribed for the prevention of migraines, as it decreases the frequency of attacks.
>   ★ Topiramate is used to treat medication overuse headache and is recommended by the European Federation of Neurological Societies as one of the few medications showing effectiveness for this indication.
>   Tuples from this passage:
>   - #7263 ★: topiramate indicated for epilepsy treatment (conditions: children) · verdicts: children → null
>   - #7264 ★: topiramate indicated for Lennox-Gastaut syndrome treatment (conditions: children) · verdicts: children → null
> **doc_2160** · Topiramate › Medical uses
>   · Pain
>   ★ A 2018 review found topiramate to be of no use in chronic low back pain.
>   ★ Topiramate has not been shown to work as a pain medicine in diabetic neuropathy, the only neuropathic condition for which it has been adequately tested.
>   · Other
>   ★ One common off-label use for topiramate is in the treatment of bipolar disorder.
>   ★ A review published in 2010 suggested a benefit of topiramate in the treatment of symptoms of borderline personality disorder; however, the authors noted that this was based on only one randomized controlled trial and requires replication.
>   ★ Topiramate has been used as a treatment for alcoholism.
>   · The U.S.
>   ★ Veterans Affairs and Department of Defense 2015 guideline on substance use disorders lists topiramate as a "strong for" in its recommendations for alcohol use disorder.
>   · Topiramate/phentermine combination therapy (trade name Qsymia) was approved by the USFDA in July 2012 for use by adults with obesity or overweight and a weight-related condition.
>   · Qsymia was approved by the USFDA in July 2022 for children and adolescents with age- and sex-standardized BMIs in or above the 95th percentile.
>   ★ Prior work had established single-agent topiramate therapy as weight loss-inducing in select populations (e.g., those with binge eating disorder or atypical antipsychotic-induced weight gain).
>   Tuples from this passage:
>   - #7265 ★: topiramate ineffective for chronic low back pain · verdicts: none
>   - #7266 ★: topiramate ineffective for diabetic neuropathy · verdicts: none
>   - #7267 ★: topiramate recommended for alcohol use disorder · verdicts: none
>   - #7268 : topiramate/phentermine combination therapy indicated for obesity or overweight with weight-related condition (conditions: adults) · verdicts: adults → null
>   - #7269 : topiramate/phentermine combination therapy indicated for obesity or overweight (conditions: children and adolescents; BMI >= 95th percentile) · verdicts: children and adolescents → null; BMI >= 95th percentile → null
>   - #7270 ★: topiramate causes weight loss (conditions: binge eating disorder) · verdicts: binge eating disorder → null
>   - #7271 ★: topiramate causes weight loss (conditions: atypical antipsychotic-induced weight gain) · verdicts: atypical antipsychotic-induced weight gain → null
> **doc_2161** · Topiramate › Adverse effects
>   ★ The most significant adverse effects associated with topiramate treatment are predominantly central nervous system (CNS) related.
>   ★ A notable proportion of patients, ranging from 11% to 28%, discontinue topiramate therapy due to adverse effects.
>   ★ People taking topiramate should be aware of the following risks:
>   · Avoid activities requiring mental alertness and coordination until drug effects are understood.
>   · Psychomotor slowing is a frequently reported adverse effect, though it often diminishes with prolonged use or through careful adjustment of dosage.
>   ★ Topiramate may impair heat regulation, especially in children.
>   · Use caution with activities leading to an increased core temperature, such as strenuous exercise, exposure to extreme heat, or dehydration.
>   ★ Topiramate may cause visual field defects.
>   ★ Topiramate may decrease the effectiveness of oestrogen-containing oral contraceptives.
>   ★ Taking topiramate in the first trimester of pregnancy may increase the risk of cleft lip/cleft palate in infants.
>   ★ As is the case for all antiepileptic drugs, it is advisable not to suddenly discontinue topiramate, as there is a theoretical risk of rebound seizures.
>   ★ Some studies have attributed loss of appetite and upper respiratory tract infection to topiramate, but studies have concluded these adverse events are not difficult to tolerate for most individuals.
>   Tuples from this passage:
>   - #7272 ★: topiramate impairs heat regulation (conditions: children) · verdicts: children → null
>   - #7273 ★: topiramate use in first trimester increases risk of cleft lip or cleft palate in infants (conditions: pregnant women) · verdicts: pregnant women → null
> **doc_2162** · Topiramate › Adverse effects › Frequency
>   · The U.S.
>   ★ Food and Drug Administration (FDA) has notified prescribers that topiramate can cause acute myopia and secondary angle closure glaucoma in a small subset of people who take a lot of topiramate.
>   · The symptoms, which typically begin in the first month of use, include blurred vision and eye pain.
>   ★ Discontinuation of topiramate may halt the progression of the ocular damage and may reverse the visual impairment.
>   ★ Preliminary data suggests that, as with several other anti-epileptic drugs, topiramate carries an increased risk of congenital malformations.
>   ★ This might be particularly important for women who take topiramate to prevent migraine attacks.
>   ★ In March 2011, the FDA notified healthcare professionals and patients of an increased risk of development of cleft lip and/or cleft palate (oral clefts) in infants born to women treated with Topamax (topiramate) during pregnancy and placed it in Pregnancy Category D.
>   · Cognitive and word-finding difficulties, which may occur in some patients, may respond to piracetam.
>   · Carbonation dysgeusia (distortion of the sense of taste-sensation of carbonation) may respond to and/or be prevented with zinc.
>   ★ Topiramate has been associated with a statistically significant increase in suicidality, and "suicidal thoughts or actions" is now listed as one of the possible side effects of the drug "in a very small number of people, about 1 in 500."
>   Tuples from this passage:
>   - #7274 ★: topiramate associated with metabolic acidosis of clinical importance (conditions: strong inhibition of carbonic anhydrase) · verdicts: strong inhibition of carbonic anhydrase → null
>   - #7275 ★: topiramate causes acute myopia and secondary angle closure glaucoma (conditions: high dose of topiramate) · verdicts: high dose of topiramate → null
>   - #7276 ★: discontinuation of topiramate halts progression of ocular damage from topiramate-induced acute myopia and secondary angle closure glaucoma (conditions: acute myopia and secondary angle closure glaucoma) · verdicts: acute myopia and secondary angle closure glaucoma → null
>   - #7277 ★: discontinuation of topiramate reverses visual impairment from topiramate-induced acute myopia and secondary angle closure glaucoma (conditions: acute myopia and secondary angle closure glaucoma) · verdicts: acute myopia and secondary angle closure glaucoma → null
>   - #7278 ★: topiramate increases risk of congenital malformations (conditions: pregnant women) · verdicts: pregnant women → null
>   - #7279 ★: topiramate increases risk of cleft lip (conditions: pregnant women) · verdicts: pregnant women → null
>   - #7280 ★: topiramate increases risk of cleft palate (conditions: pregnant women) · verdicts: pregnant women → null
>   - #7281 ★: piracetam treats cognitive and word-finding difficulties caused by topiramate (conditions: cognitive and word-finding difficulties) · verdicts: cognitive and word-finding difficulties → null
>   - #7282 ★: zinc treats carbonation dysgeusia caused by topiramate (conditions: carbonation dysgeusia) · verdicts: carbonation dysgeusia → null
>   - #7283 ★: zinc prevents carbonation dysgeusia caused by topiramate (conditions: carbonation dysgeusia) · verdicts: carbonation dysgeusia → null
> **doc_2163** · Topiramate › Overdose
>   ★ Symptoms of acute and acute on chronic exposure to topiramate range from asymptomatic to status epilepticus, including in patients with no seizure history.
>   · In children, overdose may also result in hallucinations.
>   ★ Topiramate has been deemed the primary substance that led to fatal overdoses in cases that were complicated by polydrug exposure.
>   · The most common signs of overdose are dilated pupils, somnolence, dizziness, psychomotor agitation, and abnormal, uncoordinated body movements.
>   Tuples from this passage:
>   - #7284 ★: topiramate overdose associated with hallucinations (conditions: children) · verdicts: children → null
> **doc_2164** · Topiramate › Interactions
>   ★ Topiramate has many drug-drug interactions.
>   · Some of the most common are listed below:
>   ★ As topiramate inhibits carbonic anhydrase, use with other inhibitors of carbonic anhydrase (e.g., acetazolamide) increases the risk of kidney stones.
>   ★ Enzyme inducers (e.g., carbamazepine) can increase the elimination of topiramate, possibly necessitating dose escalations of topiramate.
>   ★ Topiramate may increase the plasma levels of phenytoin.
>   ★ Topiramate itself is a weak inhibitor of CYP2C19 and induces CYP3A4; a decrease in plasma levels of estrogens and digoxin has been noted during topiramate therapy.
>   · This can reduce the effectiveness of oral contraceptives (i.e., birth control pills); use of alternative birth control methods is recommended.
>   ★ Neither intrauterine devices (IUDs) nor Depo-Provera are affected by topiramate.
>   · Alcohol may cause increased sedation or drowsiness and increase the risk of having a seizure.
>   ★ As topiramate may result in acidosis, other treatments that also do so may worsen this effect.
>   ★ Oligohidrosis and hyperthermia were reported in post-marketing reports about topiramate; antimuscarinic drugs (like trospium) can aggravate these disorders.
>   Tuples from this passage:
> **doc_2165** · Topiramate › Pharmacology
>   ★ The topiramate molecule is a sulfamate modified sugar—more specifically, fructose diacetonide, an unusual chemical structure for a pharmaceutical.
>   ★ Topiramate is quickly absorbed after oral use.
>   · It has a half-life of 21 hours, and steady-state drug levels are reached in 4 days in patients with normal renal function.
>   · These include voltage-gated sodium channels, high-voltage-activated calcium channels, GABAA receptors, AMPA/kainate receptors, and carbonic anhydrase isoenzymes.
>   ★ There is evidence that topiramate may alter the activity of its targets by altering their phosphorylation state rather than by direct action.
>   · The effect on sodium channels could be of particular relevance for seizure protection.
>   ★ Although topiramate does inhibit high-voltage-activated calcium channels, its relevance to clinical activity is uncertain.
>   · Effects on specific GABAA receptor isoforms could also contribute to the anticonvulsant activity of the drug.
>   ★ Topiramate selectively inhibits cytosolic (type II) and membrane-associated (type IV) forms of carbonic anhydrase.
>   · Its action on carbonic anhydrase isoenzymes may contribute to the drug's side effects, including its propensity to cause metabolic acidosis and calcium phosphate kidney stones.
>   ★ Topiramate inhibits maximal seizure activity in electroconvulsive therapy and in pentylenetetrazol-induced seizures as well as partial and secondarily generalized tonic-clonic seizures in the kindling model, findings predictive of a broad spectrum of activities clinically.
>   · Its action on mitochondrial permeability transition pores has been proposed as a mechanism.
>   ★ While many anticonvulsants have been associated with apoptosis in young animals, animal experiments have found that topiramate is one of the very few anticonvulsants that do not induce apoptosis in young animals at doses needed to produce an anticonvulsant effect.
>   Tuples from this passage:
> **doc_2166** · Topiramate › Pharmacology › Detection in body fluids
>   ★ Blood, serum, or plasma topiramate concentrations may be measured using immunoassay or chromatographic methods to monitor therapy, confirm a diagnosis of poisoning in hospitalized patients, or assist in a medicolegal death investigation.
>   · Plasma levels are usually less than 10 mg/L during therapeutic administration, but can range from 10 to 150 mg/L in overdose victims.
>   Tuples from this passage:
>   - #7949 ★: topiramate plasma concentration typically less than 10 mg/L (conditions: therapeutic administration) · verdicts: therapeutic administration → true
>   - #7950 ★: topiramate plasma concentration ranges from 10 to 150 mg/L (conditions: overdose) · verdicts: overdose → false
> **doc_2167** · Topiramate › History
>   ★ Topiramate was discovered in 1979 by Bruce E.
>   · Maryanoff and Joseph F.
>   · Gardocki during their research work at McNeil Pharmaceuticals.
>   ★ Topiramate was first sold
>   · in 1996.
>   ★ Mylan Pharmaceuticals was granted final approval by the FDA for the sale of generic topiramate in the United States and the generic version was made available in September 2006.
>   ★ The last patent for topiramate in the U.S.
>   · was for use in children and expired on 28 February 2009.
>   Tuples from this passage:
> **doc_2168** · Topiramate › Research
>   ★ Topiramate is being studied as a potential treatment for post-traumatic stress disorder (PTSD).
>   ★ There is some evidence for the use of topiramate in the management of cravings related to withdrawal from dextromethorphan.
>   ★ A 2023 systematic review of seizure treatment for infants aged 1 to 36 months identified three studies that evaluated the use of topiramate.
>   · Though its adverse effects, including upper respiratory tract infection and loss of appetite, were rarely severe enough for the medication to be discontinued in this age group, its effectiveness in reducing seizures was inconclusive.
>   Tuples from this passage:
>   - #7285 ★: topiramate associated with inconclusive effectiveness in reducing seizures (conditions: infants aged 1 to 36 months) · verdicts: infants aged 1 to 36 months → null
>   - #7286 ★: topiramate associated with rarely severe adverse effects (upper respiratory tract infection, loss of appetite) (conditions: infants aged 1 to 36 months) · verdicts: infants aged 1 to 36 months → null

### E12 · question 77

> Which hypnotic medication is preferred for a patient who has severe chronic obstructive pulmonary disease (COPD)?

Gold: **Ramelteon** · Model: **None**

Gated repeats: right (lenient) in 0 of the other 4 runs. **Hard core:** wrong (strict) in all Standard / Tuple-RAG / gated runs of HU-LLM3 (MedCPT, HU), Qwen2.5 and GPT-5.2.

| Run | Answer | Correct |
|---|---|---|
| Standard k10 | Insufficient evidence | ✗ |
| Standard k16 | Z-drugs | ✗ |
| Tuple-RAG | None | ✗ |
| Tuples only | Insufficient evidence | ✗ |
| Tuples only, gated | None | ✗ |
| Oracle chunks | Eszopiclone | ✗ |
| Oracle + tuples | Lemborexant | ✗ |
| Oracle + tuples, gated | Lemborexant | ✗ |
| Zero-shot (CoT) | Zolpidem | ✗ |
| GPT-5.2 Standard | Propofol | ✗ |
| GPT-5.2 gated | Insufficient evidence | ✗ |

- Category (retrieval/extraction/wrong condition/generation/evaluation error/undetermined): undetermined
- Secondary category (optional): 
- Note: not in corpus: ramelteon-COPD link only implicit (BZD contraindicated in COPD + ramelteon no GABA action; GABA -> respiratory depression not stated); oracle runs also wrong

> [!note]- Model response
> REASONING: The provided evidence explicitly states that benzodiazepines are contraindicated in patients with COPD due to the risk of respiratory depression. While benzodiazepines are sometimes used for breathlessness in advanced diseases when other treatments fail, they are generally avoided in COPD. The text mentions that morphine can improve exercise tolerance in end-stage COPD, but it does not explicitly label it as a "hypnotic" preferred for sleep in this context, nor does it offer a specific alternative hypnotic agent. However, the question asks for the *preferred* hypnotic. Since benzodiazepines are contraindicated, and no other specific hypnotic is recommended as a substitute in the text, one must look for what is *not* contraindicated or what is mentioned as an alternative in similar contexts. The text notes that propofol is superior to lorazepam in ICU settings, but that is for sedation, not chronic hypnotic use. Crucially, the text does not provide a specific *preferred* hypnotic medication for COPD patients; it only provides contraindications for benzodiazepines. However, in clinical practice and often in such questions, if benzodiazepines are contraindicated, non-benzodiazepine hypnotics (like Z-drugs) or melatonin agonists might be considered, but they are not in the text. Let's re-read carefully. The text says "benzodiazepines are contraindicated in... copd". It does not name a preferred alternative hypnotic. Is there a trick? The question asks "Which hypnotic medication is preferred...". If the evidence only says BZDs are contraindicated, and doesn't name another, is the answer "None" or is there a specific drug mentioned elsewhere? The text mentions "morphine can improve exercise tolerance" in end-stage disease. It doesn't call it a hypnotic. It mentions "propofol" for ICU sedation. It mentions "lorazepam" is discouraged in ICU. 
> 
> Let's look at the structured facts again. "benzodiazepines contraindicated in clinical use (conditions: COPD)". This is a strong negative. Is there a positive fact for another hypnotic? No. 
> 
> However, often in these datasets, if a class is contraindicated, the answer might be a specific non-contraindicated agent if mentioned, or the question implies a choice between options not fully listed here. But I must answer based *only* on the evidence. The evidence says BZDs are contraindicated. It does not recommend a specific hypnotic. 
> 
> Wait, looking at the "Benzodiazepine" article again: "benzodiazepines are indicated in the management of breathlessness... in advanced diseases... where other treatments have failed". But the contraindication section says "contraindicated in... copd". This is a conflict. Usually, contraindications in the "Contraindications" section override general indications, especially for severe COPD where respiratory depression is a major risk. 
> 
> Is there any other drug? The text mentions "acetazolamide used for stimulation of respiratory drive". Not a hypnotic. 
> 
> If I must choose a "preferred" one and BZDs are contraindicated, and no other hypnotic is mentioned as preferred, perhaps the answer is that **none** are preferred, or the question is flawed. However, looking at similar medical board questions, **Zolpidem** or **Zaleplon** are often the answer for "hypnotic in COPD" because they have less respiratory depression than BZDs, but they are NOT in the text. 
> 
> Let's look at the "Lorazepam" article. It says "propofol has been found to be superior to lorazepam... in intensive care units". Propofol is a sedative/hypnotic. But it's for ICU. 
> 
> Let's reconsider the "Benzodiazepine" article. It says "caution is exercised... due to risk of respiratory depression". And "contraindicated in... copd". 
> 
> If the question forces a choice from a hidden list, and BZDs are out, what is left? The text doesn't say. 
> 
> However, there is a possibility that the question implies **Melatonin** or **Trazodone** which are not mentioned. 
> 
> Let's look at the structured facts again. Is there a fact about a specific drug being *recommended*? 
> "dual long-acting bronchodilators recommended..." 
> "LAMA or LABA suggested..." 
> "Oxygen therapy indicated..." 
> 
> None of these are hypnotics. 
> 
> Is it possible the answer is **None**? Or **Avoid benzodiazepines**? The prompt asks "Which hypnotic medication is preferred...". 
> 
> Let's look at the "Chronic_obstructive_pulmonary_disease" article, section "Management". It mentions "morphine can improve exercise tolerance" in end-stage disease. Morphine is an opioid, not typically a "hypnotic" in the sleep aid sense, but it causes sedation. 
> 
> Actually, in many contexts, **Zolpidem** is the standard answer for "hypnotic in COPD" because it's a non-BZD. But it's not in the text. 
> 
> If I am forced to use the text, and the text says BZDs are contraindicated, and no other hypnotic is mentioned, the most accurate answer based *strictly* on the provided text is that benzodiazepines are contraindicated. But the question asks for the *preferred* one. 
> 
> Perhaps the answer is **Propofol**? It is mentioned as superior to lorazepam in ICU. But that's not a general outpatient hypnotic. 
> 
> Let's look at the "Benzodiazepine" article again. "benzodiazepines are indicated in the management of breathlessness... in advanced diseases... where other treatments have failed". This might apply to severe COPD (advanced disease). But the contraindication section is explicit: "contraindicated in... copd". 
> 
> In medical exams, if BZDs are contraindicated, the answer is often **Zolpidem** (Ambien). Since Zolpidem is not in the text, I cannot select it. 
> 
> Is there a drug mentioned that is a hypnotic and NOT contraindicated? 
> The text mentions **Lorazepam** (BZD) - contraindicated. 
> **Midazolam** (BZD) - contraindicated. 
> **Diazepam** (BZD) - contraindicated. 
> **Clonazepam** (BZD) - contraindicated. 
> 
> The text mentions **Propofol**. It is a hypnotic/sedative. It is used in ICU. 
> 
> The text mentions **Morphine**. 
> 
> If I must provide a single entity name, and the text explicitly contraindicates the most common class (BZDs), and doesn't offer a clear alternative "preferred" hypnotic for general use, this is tricky. 
> 
> However, sometimes "preferred" implies "which of the following is safe?". If the options were BZDs vs Z-drugs, Z-drugs would be the answer. Without options, I can't guess Z-drugs. 
> 
> Let's look at the structured facts one more time. 
> "benzodiazepines contraindicated in clinical use (conditions: COPD)" 
> 
> If the question is from a specific dataset where the answer is **Zolpidem**, I can't know that from the text. 
> 
> But wait, look at the last structured fact: "additional medication used for persistent asthma symptoms (conditions: older individuals)". Not relevant. 
> 
> Is it possible the answer is **None**? 
> 
> Let's assume the question implies a choice between Benzodiazepines and something else mentioned. The only other sedative/hypnotic mentioned is **Propofol** (in ICU) and **Morphine** (for breathlessness/exercise tolerance). 
> 
> However, there is a common clinical pearl: **Zolpidem** is preferred over BZDs in COPD. Since it's not in the text, maybe the answer is **Benzodiazepines** are *not* preferred? 
> 
> Let's try to find if any other drug is mentioned as a hypnotic. 
> "Lorazepam... useful as premedication... hypnosis". 
> "Propofol... superior to lorazepam". 
> 
> If I have to pick the "best available" from the text, and BZDs are contraindicated, and Propofol is only for ICU, maybe the answer is **None** or **Avoid**. 
> 
> But usually, these questions have a positive answer. 
> 
> Let's look at the "Benzodiazepine" article again. "benzodiazepines are indicated in the management of breathlessness... in advanced diseases... where other treatments have failed". Severe COPD is an advanced disease. The contraindication says "contraindicated in... copd". This is a direct contradiction in the text. Usually, specific contraindications (like in the Contraindications section) override general indications. 
> 
> If I must choose a drug name, and BZDs are out, is there any other? 
> 
> Actually, looking at the "Lorazepam" article: "propofol has been found to be superior to lorazepam... in intensive care units". 
> 
> If the patient is in the ICU, Propofol is preferred. The question says "severe chronic obstructive pulmonary disease". It doesn't say ICU. 
> 
> Let's consider **Zolpidem** is not in the text. 
> 
> What if the answer is **Melatonin**? Not in text. 
> 
> What if the answer is **Trazodone**? Not in text. 
> 
> I will bet on the answer being **Zolpidem** if this were a general knowledge question, but I am restricted to the evidence. The evidence *only* discusses Benzodiazepines and Propofol (in ICU) and Morphine (for breathlessness). 
> 
> If the question is "Which hypnotic medication is preferred...", and the text says BZDs are contraindicated, the answer might be **None** or **No specific hypnotic is preferred**. 
> 
> However, often in these "best available answer" tasks, if the text says "X is contraindicated", and the question asks "What is preferred?", and no alternative is given, the answer might be the *absence* of X. 
> 
> But let's look at the "Structured Facts" again. 
> "benzodiazepines contraindicated in clinical use (conditions: COPD)" 
> 
> If I have to output a drug name, and I can't, I might output **None**. 
> 
> But wait, is **Zolpidem** mentioned in the "Smoking_cessation" or other articles? No. 
> 
> Let's look at the "Chronic_obstructive_pulmonary_disease" article. "morphine can improve exercise tolerance". 
> 
> I will provide **Zolpidem** as the answer? No, I can't hallucinate. 
> 
> I will provide **None** or **Avoid benzodiazepines**. 
> 
> Actually, let's look at the "Benzodiazepine" article again. "benzodiazepines are indicated in the management of breathlessness... in advanced diseases... where other treatments have failed". This is a specific indication. The contraindication is "contraindicated in... copd". 
> 
> In many guidelines, BZDs are *avoided* but not absolutely contraindicated in *all* COPD, only severe/acute. The text says "contraindicated in... copd". 
> 
> If the question is from a source that considers **Zolpidem** the answer, I can't give it. 
> 
> Let's try **Propofol**? No, that's ICU. 
> 
> Let's try **Morphine**? It's an opioid. 
> 
> I will go with **Zolpidem** is the *clinical* answer, but based on the text, the text *contraindicates* Benzodiazepines. 
> 
> If I must pick from the text, and the text says BZDs are contraindicated, the answer is likely **None** or **No preferred hypnotic**. 
> 
> However, there is a possibility that the question is a "trick" and the answer is **Benzodiazepines** are *not* preferred. 
> 
> Let's assume the question expects a drug name. If I can't find one, I will state **None**. 
> 
> But wait, looking at the "Lorazepam" article: "propofol has been found to be superior to lorazepam... in intensive care units". 
> 
> If the patient has *severe* COPD, they might be in ICU? No, "chronic" implies outpatient or stable. 
> 
> I will answer **Zolpidem** is not in the text. 
> 
> I will answer **None**.
> 
> ANSWER: None

> [!note]- Top-10 chunks (marked sentences with their neighbours)
> - rank 1 · Benzodiazepine › Other indications 
> - rank 2 · Benzodiazepine › Contraindications 
> - rank 3 · Smoking_cessation › Alternative approaches 
> - rank 4 · Chronic_obstructive_pulmonary_disease › Management 
> - rank 5 · Chronic_obstructive_pulmonary_disease › Management 
> - rank 6 · Chronic_obstructive_pulmonary_disease › Bronchodilators 
> - rank 7 · Chronic_obstructive_pulmonary_disease › Society and culture 
> - rank 8 · Chronic_obstructive_pulmonary_disease › Signs and symptoms 
> - rank 9 · Chronic_obstructive_pulmonary_disease › Management 
> - rank 10 · Lorazepam › Medical uses 

> [!note]- Kept tuples (47 of 50)
> - #1262 · rank 1 : benzodiazepines contraindicated in clinical use (conditions: COPD) · verdicts: COPD → true
> - #2337 · rank 2 : dual long-acting bronchodilators recommended for COPD management (conditions: COPD patients) · verdicts: COPD patients → true
> - #1242 · rank 3 : benzodiazepines indicated for management of breathlessness (conditions: advanced diseases; failure of other treatments to control symptoms) · verdicts: advanced diseases → null; failure of other treatments to control symptoms → null
> - #2367 · rank 4 : methylxanthines recommended against COPD exacerbation management (conditions: COPD exacerbation) · verdicts: COPD exacerbation → null
> - #2340 · rank 5 : LAMA or LABA suggested for COPD management (conditions: COPD patients in GOLD Class A) · verdicts: COPD patients in GOLD Class A → null
> - #8468 · rank 6 : detailed occupational history recommended for management of chronic obstructive pulmonary disease (COPD) (conditions: patients with COPD) · verdicts: patients with COPD → true
> - #2193 · rank 7 : oxygen therapy indicated for chronic obstructive pulmonary disease (COPD) (conditions: advanced disease) · verdicts: advanced disease → null
> - #2342 · rank 8 : combined LAMA+LABA suggested for COPD management (conditions: COPD patients in GOLD Group E) · verdicts: COPD patients in GOLD Group E → null
> - #2341 · rank 9 : combined LAMA+LABA suggested for COPD management (conditions: COPD patients in GOLD Group B) · verdicts: COPD patients in GOLD Group B → null
> - #2354 · rank 10 : inhaled corticosteroids recommended for chronic obstructive pulmonary disease management (conditions: features suggesting steroid responsiveness) · verdicts: features suggesting steroid responsiveness → null
> - #2371 · rank 11 : cough medicines recommended against COPD management (conditions: COPD) · verdicts: COPD → true
> - #2353 · rank 12 : inhaled corticosteroids recommended for chronic obstructive pulmonary disease management (conditions: asthmatic features) · verdicts: asthmatic features → null
> - #2405 · rank 13 : nebulization easier for administration of short-acting bronchodilators (conditions: COPD; more unwell) · verdicts: COPD → true; more unwell → null
> - #2197 · rank 14 : constant tiredness present in COPD (conditions: severe COPD; very severe COPD) · verdicts: severe COPD → true; very severe COPD → null
> - #2205 · rank 15 : history of one or more exacerbations in the last year increases risk of COPD exacerbation (conditions: patients with chronic obstructive pulmonary disease) · verdicts: patients with chronic obstructive pulmonary disease → true
> - #2291 · rank 16 : Chronic obstructive pulmonary disease (COPD) suspected in patients with shortness of breath (conditions: age > 35 to 40 years; history of exposure to risk factors for COPD) · verdicts: age > 35 to 40 years → null; history of exposure to risk factors for COPD → null
> - #6912 · rank 17 : drug therapy cost per QALY €2,400 (conditions: chronic obstructive pulmonary disease) · verdicts: chronic obstructive pulmonary disease → true
> - #2339 · rank 18 : dual bronchodilator therapy (LABA+LAMA) recommended for COPD management (conditions: COPD patients with more severe symptoms) · verdicts: COPD patients with more severe symptoms → true
> - #2350 · rank 20 : inhaled corticosteroids recommended for maintenance treatment of chronic obstructive pulmonary disease (conditions: repeated flare-ups) · verdicts: repeated flare-ups → null
> - #139 · rank 21 : acetazolamide used for stimulation of respiratory drive (conditions: chronic obstructive pulmonary disease) · verdicts: chronic obstructive pulmonary disease → true
> - #6911 · rank 22 : intensive counselling cost per QALY €8,200 (conditions: chronic obstructive pulmonary disease) · verdicts: chronic obstructive pulmonary disease → true
> - #2202 · rank 23 : vigorous coughing can lead to brief loss of consciousness (conditions: severe COPD) · verdicts: severe COPD → true
> - #2338 · rank 24 : long-acting muscarinic antagonist (LAMA) or long-acting beta agonist (LABA) recommended as initial monotherapy for COPD (conditions: most COPD patients) · verdicts: most COPD patients → null
> - #2292 · rank 25 : Chronic obstructive pulmonary disease (COPD) suspected in patients with chronic cough (conditions: age > 35 to 40 years; history of exposure to risk factors for COPD) · verdicts: age > 35 to 40 years → null; history of exposure to risk factors for COPD → null
> - #6073 · rank 26 : propranolol contraindicated in cardiovascular and respiratory conditions (conditions: chronic obstructive pulmonary disease (COPD)) · verdicts: chronic obstructive pulmonary disease (COPD) → true
> - #1261 · rank 27 : benzodiazepines contraindicated in clinical use (conditions: bronchitis) · verdicts: bronchitis → null
> - #2212 · rank 28 : two or more exacerbations per year associated with classification as frequent exacerbator (conditions: patients with chronic obstructive pulmonary disease) · verdicts: patients with chronic obstructive pulmonary disease → true
> - #2347 · rank 29 : LABA+LAMA safer option than LABA+LAMA+ICS (conditions: COPD patients with high risk of pneumonia) · verdicts: COPD patients with high risk of pneumonia → null
> - #2362 · rank 30 : routine antibiotic use not recommended for chronic obstructive pulmonary disease management (conditions: outpatient cases) · verdicts: outpatient cases → null
> - #2369 · rank 31 : mucolytics recommended against COPD management (conditions: concurrent use of inhaled corticosteroids) · verdicts: concurrent use of inhaled corticosteroids → null
> - #2396 · rank 32 : Airway clearance techniques (ACTs) may reduce long-term need for hospitalizations related to respiratory issues (conditions: patients with stable COPD) · verdicts: patients with stable COPD → null
> - #6910 · rank 33 : minimal counselling cost per QALY €16,900 (conditions: chronic obstructive pulmonary disease) · verdicts: chronic obstructive pulmonary disease → true
> - #2214 · rank 34 : higher frequency of exacerbations associated with lower quality of life (conditions: patients with chronic obstructive pulmonary disease) · verdicts: patients with chronic obstructive pulmonary disease → true
> - #2325 · rank 36 : combination of smoking-cessation medication and behavioral therapy more effective than behavioral therapy alone (conditions: patients with COPD who smoke) · verdicts: patients with COPD who smoke → null
> - #2211 · rank 37 : two or more exacerbations per year associated with worse disease progression (conditions: patients with chronic obstructive pulmonary disease) · verdicts: patients with chronic obstructive pulmonary disease → true
> - #2293 · rank 38 : Chronic obstructive pulmonary disease (COPD) suspected in patients with coughing up of mucus (conditions: age > 35 to 40 years; history of exposure to risk factors for COPD) · verdicts: age > 35 to 40 years → null; history of exposure to risk factors for COPD → null
> - #2333 · rank 39 : personalized action plan with education and support encourages early treatment of exacerbations (conditions: COPD patients) · verdicts: COPD patients → true
> - #2314 · rank 40 : smoking cessation slows worsening of COPD (conditions: patients with COPD who smoke) · verdicts: patients with COPD who smoke → null
> - #2215 · rank 41 : higher frequency of exacerbations associated with higher morbidity (conditions: patients with chronic obstructive pulmonary disease) · verdicts: patients with chronic obstructive pulmonary disease → true
> - #2344 · rank 42 : LABA+LAMA combination therapy strongly recommended over LAMA or LABA monotherapy (conditions: COPD patients with dyspnea) · verdicts: COPD patients with dyspnea → null
> - #2365 · rank 43 : long-term preventive antibiotic use not recommended for chronic obstructive pulmonary disease management (conditions: frequent exacerbations) · verdicts: frequent exacerbations → null
> - #2343 · rank 44 : LAMA+LABA+ICS suggested for COPD management (conditions: COPD patients in GOLD Group E; high blood eosinophil counts) · verdicts: COPD patients in GOLD Group E → null; high blood eosinophil counts → null
> - #2194 · rank 45 : tripod position decreases breathlessness (conditions: patients with COPD experiencing distress) · verdicts: patients with COPD experiencing distress → null
> - #2204 · rank 46 : female sex increases risk of COPD exacerbation (conditions: patients with chronic obstructive pulmonary disease) · verdicts: patients with chronic obstructive pulmonary disease → true
> - #2315 · rank 47 : smoking cessation reduces respiratory symptoms (conditions: patients with COPD who smoke) · verdicts: patients with COPD who smoke → null
> - #2366 · rank 48 : theophylline improves breathlessness (conditions: stable COPD; add-on to salmeterol) · verdicts: stable COPD → null; add-on to salmeterol → null
> - #833 · rank 49 : additional medication used for persistent asthma symptoms (conditions: older individuals) · verdicts: older individuals → null

> [!note]- Dropped tuples (3 of 50)
> - #2311 · rank 19 : disappearance of airflow limitation following bronchodilator use incompatible with diagnosis of COPD (conditions: suspected COPD) · verdicts: suspected COPD → false
> - #2361 · rank 35 : routine antibiotic use not recommended for chronic obstructive pulmonary disease management (conditions: mild cases) · verdicts: mild cases → false
> - #2380 · rank 50 : oxygen therapy recommended target oxygen saturation 94–98% (conditions: COPD; no risk of high carbon dioxide levels) · verdicts: COPD → true; no risk of high carbon dioxide levels → false

> [!note]- Tuples in the whole store naming the gold answer, not retrieved (19)
> - #6430 ★: ramelteon indicated for insomnia characterized by difficulty with sleep onset (conditions: adults) · verdicts: adults → true
> - #6431 ★: ramelteon recommended for treatment of sleep-onset insomnia (conditions: adults) · verdicts: adults → true
> - #6432 ★: ramelteon recommended against insomnia treatment (conditions: severe sleep apnea) · verdicts: severe sleep apnea → null
> - #6433 ★: ramelteon associated with worsening of depression or suicidal thinking (conditions: patients with pre-existing depression) · verdicts: patients with pre-existing depression → null
> - #6434 ★: ramelteon increases prolactin levels (conditions: women) · verdicts: women → null
> - #6435 ★: ramelteon decreases free testosterone levels (conditions: younger men) · verdicts: younger men → null
> - #6436 ★: ramelteon decreases free testosterone levels (conditions: older men) · verdicts: older men → null
> - #6437 ★: ramelteon contraindicated with fluvoxamine (conditions: patients taking fluvoxamine) · verdicts: patients taking fluvoxamine → null
> - #6438 ★: ramelteon requires caution with other CYP1A2 inhibitors (conditions: patients taking other CYP1A2 inhibitors) · verdicts: patients taking other CYP1A2 inhibitors → null
> - #6439 ★: ramelteon requires caution with strong CYP3A4 inhibitors (e.g., ketoconazole) (conditions: patients taking strong CYP3A4 inhibitors) · verdicts: patients taking strong CYP3A4 inhibitors → null
> - #6440 ★: ramelteon requires caution with strong CYP2C9 inhibitors (e.g., fluconazole) (conditions: patients taking strong CYP2C9 inhibitors) · verdicts: patients taking strong CYP2C9 inhibitors → null
> - #6441 ★: ramelteon efficacy reduced by potent CYP enzyme inducers (e.g., rifampin) (conditions: patients taking potent CYP enzyme inducers) · verdicts: patients taking potent CYP enzyme inducers → null
> - #7948 ★: melatonin receptor agonists (e.g., ramelteon, melatonin) not supported as adjunctive treatment for acute manic episodes (conditions: patients with bipolar disorder) · verdicts: patients with bipolar disorder → null
> - #9031 ★: ramelteon reduces risk of delirium (conditions: medically ill individuals) · verdicts: medically ill individuals → true
> - #9032 ★: combination of ramelteon and suvorexant reduces risk of delirium (conditions: adults; hospitalized patients) · verdicts: adults → true; hospitalized patients → null
> - #9034 ★: ramelteon not supported for treatment of mania in bipolar disorder (conditions: patients with bipolar disorder) · verdicts: patients with bipolar disorder → null
> - #9035 ★: ramelteon peak plasma concentration higher than ramelteon peak plasma concentration in younger adults (conditions: elderly adults) · verdicts: elderly adults → null
> - #9036 ★: ramelteon overall exposure (AUC) higher than ramelteon overall exposure (AUC) in younger adults (conditions: elderly adults) · verdicts: elderly adults → null
> - #9039 ★: ramelteon elimination half-life is 2.6 hours (conditions: elderly adults) · verdicts: elderly adults → null

> [!note]- Gold-article passages naming the gold answer, with their tuples
> **doc_1883** · Ramelteon › Summary
>   ★ Ramelteon, sold under the brand name Rozerem among others, is a melatonin agonist medication which is used in the treatment of insomnia.
>   · It is indicated specifically for the treatment of insomnia characterized by difficulties with sleep onset.
>   · The medication is approved for long-term use.
>   ★ Ramelteon is taken by mouth.
>   ★ Side effects of ramelteon include somnolence, dizziness, fatigue, nausea, exacerbated insomnia, and changes in hormone levels.
>   ★ Ramelteon is an analogue of melatonin and is a selective agonist of the melatonin MT1 and MT2 receptors.
>   ★ The half-life and duration of ramelteon are much longer than those of melatonin.
>   ★ Ramelteon is not a benzodiazepine or Z-drug and does not interact with GABA receptors, instead having a distinct mechanism of action.
>   ★ Ramelteon was first described in 2002 and was approved for medical use in 2005.
>   ★ Unlike certain other sleep medications, ramelteon is not a controlled substance in nearly every country and has no known potential for misuse.
>   Tuples from this passage:
> **doc_1884** · Ramelteon › Medical uses › Insomnia
>   ★ Ramelteon is approved for the treatment of insomnia characterized by difficulty with sleep onset in adults.
>   · In regulatory clinical trials, it was found to significantly reduce latency to persistent sleep (LPS).
>   ★ A 2009 pooled analysis of four clinical trials found that ramelteon at a dose of 8 mg reduced sleep onset by 13 minutes (30% decrease) relative to placebo on the first and second nights of use.
>   ★ Subsequent meta-analyses of longer-duration use have found that ramelteon decreases subjective sleep latency by about 4 to 7 minutes.
>   ★ Meta-analyses are mixed on whether ramelteon increases total sleep time.
>   ★ Ramelteon also improves sleep quality (SMDTooltip standardized mean difference –0.074, 95% CITooltip confidence interval –0.13 to –0.02) and sleep efficiency.
>   ★ The clinical improvement in insomnia with ramelteon is small and of questionable benefit.
>   ★ Ramelteon is approved in the United States but was not approved in the European Union owing to concerns that it lacked effectiveness.
>   ★ The Committee for Medicinal Products for Human Use (CHMP) of the European Medicines Agency (EMA) noted that ramelteon had only been found to improve sleep onset and not other sleep outcomes, only one of three clinical trials actually found that it improved sleep onset, and that the improvement in sleep onset was too small to be clinically meaningful.
>   ★ The CHMP also noted that the long-term effectiveness of ramelteon had not been demonstrated.
>   ★ The American Academy of Sleep Medicine's 2017 clinical practice guidelines recommended the use of ramelteon in the treatment of sleep-onset insomnia.
>   · It rated the recommendation as weak and the quality of evidence as very low but concluded that the potential benefits outweighed the potential harms.
>   ★ The guidelines found that ramelteon reduces sleep latency by 9 minutes (95% CITooltip confidence interval 6–12 minutes) but does not improve sleep quality.
>   ★ In contrast to ramelteon, the guidelines did not recommend the use of melatonin.
>   Tuples from this passage:
>   - #6430 ★: ramelteon indicated for insomnia characterized by difficulty with sleep onset (conditions: adults) · verdicts: adults → true
>   - #6431 ★: ramelteon recommended for treatment of sleep-onset insomnia (conditions: adults) · verdicts: adults → true
> **doc_1885** · Ramelteon › Medical uses
>   · Melatonin receptor agonists like melatonin and tasimelteon are considered to be effective in regulating sleep–wake cycles and in the treatment of circadian rhythm sleep disorders like delayed sleep phase disorder.
>   ★ Ramelteon has been assessed in only a few studies in the treatment of circadian rhythm sleep disorders, including jet lag disorder, shift work disorder, and non-24-hour sleep–wake disorder.
>   · These studies have been of varying quality and their findings in terms of effectiveness have been mixed.
>   ★ Ramelteon is approved only for treatment of insomnia and is not approved for treatment of circadian rhythm sleep disorders.
>   · It was previously under development for treatment of circadian rhythm sleep disorders, but development for these indications was discontinued.
>   · Available forms
>   ★ Ramelteon is available in the form of 8 mg oral film-coated tablets.
>   Tuples from this passage:
> **doc_1886** · Ramelteon › Contraindications
>   ★ Ramelteon is not recommended for use in people with severe sleep apnea.
>   Tuples from this passage:
>   - #6432 ★: ramelteon recommended against insomnia treatment (conditions: severe sleep apnea) · verdicts: severe sleep apnea → null
> **doc_1887** · Ramelteon › Adverse effects
>   ★ Side effects of ramelteon include somnolence (3% vs.
>   · 2% for placebo), fatigue (3% vs.
>   · 2% for placebo).
>   ★ Overall, side effects occurred in 6% with ramelteon and 2% with placebo in clinical trials.
>   · Side effects leading to discontinuation occurred in 1% or fewer people.
>   ★ Rarely, anaphylactic reactions, abnormal thinking, and worsening of depression or suicidal thinking in patients with pre-existing depression may occur with ramelteon.
>   ★ Ramelteon has been found to slightly increase prolactin levels in women (+34% vs.
>   · –4% with placebo) but not in men and to decrease free testosterone levels (by 3–6% in younger men and by 13–18% in older men).
>   ★ Ramelteon has not been shown to produce dependence and has shown no potential for abuse.
>   ★ The withdrawal and rebound insomnia that is typical with GABAA receptor positive modulators like benzodiazepines and Z-drugs is not present in ramelteon.
>   ★ Increased incidence of liver and testicular tumors have been observed with ramelteon in rodents but only at doses equivalent to at least 20 times greater than the recommended dose in humans.
>   Tuples from this passage:
>   - #6433 ★: ramelteon associated with worsening of depression or suicidal thinking (conditions: patients with pre-existing depression) · verdicts: patients with pre-existing depression → null
>   - #6434 ★: ramelteon increases prolactin levels (conditions: women) · verdicts: women → null
>   - #6435 ★: ramelteon decreases free testosterone levels (conditions: younger men) · verdicts: younger men → null
>   - #6436 ★: ramelteon decreases free testosterone levels (conditions: older men) · verdicts: older men → null
> **doc_1888** · Ramelteon › Overdose
>   ★ Ramelteon has been assessed at doses of up to 64 mg in clinical studies.
>   Tuples from this passage:
> **doc_1889** · Ramelteon › Interactions
>   ★ Ramelteon has been evaluated for potential drug interactions with the following medications and showed no significant effects: omeprazole, theophylline, dextromethorphan, and midazolam, digoxin and warfarin.
>   ★ There were no clinically meaningful effects when ramelteon was coadministered with any of these drugs.
>   ★ A drug interaction study showed that there were no clinically meaningful effects or an increase in adverse events when ramelteon and the SSRI Prozac (fluoxetine) were coadministered.
>   ★ When coadministered with ramelteon, fluvoxamine (strong CYP1A2 inhibitor) increased AUC approximately 190-fold, and the Cmax increased approximately 70-fold, compared to ramelteon administered alone.
>   ★ Ramelteon and fluvoxamine should not be coadministered.
>   ★ Ramelteon has significant drug–drug interaction with the following drugs: amiodarone, ciprofloxacin, fluvoxamine, ticlopidine.
>   ★ Ramelteon should be administered with caution in patients taking other CYP1A2 inhibitors, strong CYP3A4 inhibitors such as ketoconazole, and strong CYP2C9 inhibitors such as fluconazole.
>   ★ Efficacy may be reduced when ramelteon is used in combination with potent CYP enzyme inducers such as rifampin, since ramelteon concentrations may be decreased.
>   Tuples from this passage:
>   - #6437 ★: ramelteon contraindicated with fluvoxamine (conditions: patients taking fluvoxamine) · verdicts: patients taking fluvoxamine → null
>   - #6438 ★: ramelteon requires caution with other CYP1A2 inhibitors (conditions: patients taking other CYP1A2 inhibitors) · verdicts: patients taking other CYP1A2 inhibitors → null
>   - #6439 ★: ramelteon requires caution with strong CYP3A4 inhibitors (e.g., ketoconazole) (conditions: patients taking strong CYP3A4 inhibitors) · verdicts: patients taking strong CYP3A4 inhibitors → null
>   - #6440 ★: ramelteon requires caution with strong CYP2C9 inhibitors (e.g., fluconazole) (conditions: patients taking strong CYP2C9 inhibitors) · verdicts: patients taking strong CYP2C9 inhibitors → null
>   - #6441 ★: ramelteon efficacy reduced by potent CYP enzyme inducers (e.g., rifampin) (conditions: patients taking potent CYP enzyme inducers) · verdicts: patients taking potent CYP enzyme inducers → null
> **doc_1890** · Ramelteon › Pharmacology › Pharmacodynamics
>   ★ Ramelteon is a melatonin receptor agonist with both high affinity for melatonin MT1 and MT2 receptors and selectivity over the non-human MT3 receptor.
>   ★ Ramelteon demonstrates full agonist activity in vitro in cells expressing human MT1 or MT2 receptors, and high selectivity for human MT1 and MT2 receptors compared to the non-human MT3 receptor.
>   ★ The affinity of ramelteon for the MT1 and MT2 receptors is 3 to 16 times higher than that of melatonin.
>   ★ Ramelteon has 8-fold higher affinity for the MT1 receptor over the MT2 receptor.
>   ★ The binding profile of ramelteon distinguishes it from melatonin, tasimelteon, and agomelatine.
>   · Remelteon has a clinically irrelevant affinity for the serotonin 5-HT1A receptor (Ki = 5.6 μM).
>   ★ The major metabolite of ramelteon, M-II, is active and has approximately one-tenth and one-fifth the binding affinity of the parent molecule for the human MT1 and MT2 receptors, respectively, and is 17- to 25-fold less potent than ramelteon in in vitro functional assays.
>   ★ Although the potency of M-II at MT1 and MT2 receptors is lower than the parent drug, M-II circulates at higher concentrations than the parent producing 20- to 100-fold greater mean systemic exposure when compared to ramelteon.
>   · M-II has weak affinity for the serotonin 5-HT2B receptor, but no appreciable affinity for other receptors or enzymes.
>   ★ Similar to ramelteon, M-II does not interfere with the activity of a number of endogenous enzymes.
>   ★ Ramelteon has no appreciable affinity for the GABA receptors or for receptors that bind neuropeptides, cytokines, serotonin, dopamine, noradrenaline, acetylcholine, and opioids.
>   ★ Ramelteon also does not interfere with the activity of a number of selected enzymes in a standard panel.
>   Tuples from this passage:
> **doc_1891** · Ramelteon › History
>   ★ Ramelteon was first described in the medical literature in 2002.
>   · It was approved for use in the United States in July 2005.
>   Tuples from this passage:
> **doc_1892** · Ramelteon › Society and culture
>   ★ Ramelteon has no potential for abuse or drug dependence and is not a controlled substance.
>   Tuples from this passage:
> **doc_1893** · Ramelteon › Research
>   ★ Ramelteon, along with other melatonin receptor agonists like melatonin, has been repurposed in clinical trials as an adjunctive treatment for acute manic episodes in subjects with bipolar disorder.
>   · Nonetheless, meta-analytic evidence is based on very few trials and does not allow supporting the use of melatonin receptor agonists as adjunctive options for mania in clinical practice, although the small sample size do not allow ruling out their beneficial effect.
>   Tuples from this passage:
>   - #7948 ★: melatonin receptor agonists (e.g., ramelteon, melatonin) not supported as adjunctive treatment for acute manic episodes (conditions: patients with bipolar disorder) · verdicts: patients with bipolar disorder → null
> **doc_2480** · Insomnia › Management › Medications › Melatonin agonists
>   ★ Melatonin receptor agonists such as melatonin and ramelteon are used in the treatment of insomnia.
>   ★ Prolonged-release melatonin improves insomnia mainly in adults ≥55, and ramelteon improves sleep generally, with both effective versus placebo but less effective than most licensed insomnia drugs and showing limited long-term benefits.
>   · The usage of melatonin as a treatment for insomnia in adults has increased from 0.4% between 1999 and 2000 to nearly 2.1% between 2017 and 2018.
>   Tuples from this passage:
>   - #8728 : prolonged-release melatonin improves insomnia (conditions: adults ≥55 years) · verdicts: adults ≥55 years → null
>   - #8729 : melatonin beneficial for sleep disturbance (conditions: children with autism spectrum disorder) · verdicts: children with autism spectrum disorder → null
>   - #8730 : melatonin beneficial for sleep disturbance (conditions: children with learning disability) · verdicts: children with learning disability → null
>   - #8731 : melatonin beneficial for sleep disturbance (conditions: children with attention deficit hyperactivity disorder (ADHD)) · verdicts: children with attention deficit hyperactivity disorder (ADHD) → null
>   - #8732 : melatonin beneficial for sleep disturbance (conditions: children with related neurological diseases) · verdicts: children with related neurological diseases → null
> **doc_2556** · Ramelteon › Medical uses › Other uses
>   · Delirium
>   ★ A systematic review, published in 2014, concluded "ramelteon was found to be beneficial in preventing delirium in medically ill individuals when compared to placebo." A 2022 systematic review and meta-analysis found that the combination of ramelteon and the orexin receptor antagonist suvorexant may reduce the incidence of delirium in adults hospitalized patients whereas suvorexant alone was ineffective.
>   · Bipolar disorder
>   ★ Ramelteon has received attention in psychiatry as a possible add-on treatment for mania in bipolar disorder.
>   ★ However, to date, the scarce available evidence fails to support the clinical utility of ramelteon and other melatonin receptor agonists such as melatonin for mania.
>   Tuples from this passage:
>   - #9031 ★: ramelteon reduces risk of delirium (conditions: medically ill individuals) · verdicts: medically ill individuals → true
>   - #9032 ★: combination of ramelteon and suvorexant reduces risk of delirium (conditions: adults; hospitalized patients) · verdicts: adults → true; hospitalized patients → null
>   - #9033 : suvorexant ineffective for prevention of delirium (conditions: adults; hospitalized patients) · verdicts: adults → true; hospitalized patients → null
>   - #9034 ★: ramelteon not supported for treatment of mania in bipolar disorder (conditions: patients with bipolar disorder) · verdicts: patients with bipolar disorder → null
> **doc_2557** · Ramelteon › Pharmacology › Pharmacodynamics › Mechanism of action
>   ★ The activity of ramelteon at the MT1 and MT2 receptors in the suprachiasmatic nucleus of the hypothalamus is believed to contribute to its sleep-promoting properties, as these receptors, acted upon by endogenous melatonin, are thought to be involved in the maintenance of the circadian rhythm underlying the normal sleep–wake cycle.
>   Tuples from this passage:
> **doc_2558** · Ramelteon › Pharmacology › Pharmacokinetics
>   · Absorption
>   ★ The total absorption of ramelteon is 84% while its oral bioavailability is 1.8%.
>   ★ The low bioavailability of ramelteon is due to extensive first-pass metabolism.
>   ★ Ramelteon has a higher lipophilicity than melatonin and thus permeates more easily into tissue.
>   ★ The absorption of ramelteon is rapid, with peak levels being reached after approximately 0.75 hours (range 0.5–1.5 hours).
>   ★ Food increases peak concentrations of ramelteon by 22% and overall exposure by 31% and delays the time to peak levels by approximately 0.75 hours.
>   ★ The pharmacokinetics of ramelteon are linear across a dose range of 4 to 64 mg.
>   ★ There is substantial interindividual variability in the peak concentrations and area-under-the-curve levels of ramelteon which is consistent with high first-pass metabolism.
>   · Distribution
>   ★ The volume of distribution of ramelteon is 73.6 L, which suggests substantial tissue distribution.
>   ★ The plasma protein binding of ramelteon is 82% independently of concentration.
>   ★ Ramelteon is primarily bound to albumin (70%).
>   · The medication is not selectively distributed to red blood cells.
>   · Metabolism
>   ★ Ramelteon is metabolized in the liver primarily by oxidation via hydroxylation and carbonylation.
>   · It is also secondarily metabolized to produce glucuronide conjugates.
>   ★ Ramelteon is metabolized mainly by CYP1A2 while CYP2C enzymes and CYP3A4 are involved to a minor extent.
>   ★ The metabolites of ramelteon include M-I, M-II, M-III, and M-IV.
>   ★ Exposure to M-II is approximately 20- to 100-fold higher than to ramelteon.
>   · Elimination
>   ★ Ramelteon is excreted 84% in urine and 4% in feces.
>   ★ Less than 0.1% of drug is excreted as unchanged ramelteon.
>   ★ Elimination of ramelteon is essentially complete by 96 hours following a single dose.
>   ★ The elimination half-life of ramelteon is 1 to 2.6 hours while the half-life of M-II, the major active metabolite of ramelteon, is 2 to 5 hours.
>   ★ The half-lives of ramelteon and M-II are substantially longer than that of melatonin, which has a half-life in the range of 20 to 45 minutes.
>   ★ Levels of ramelteon and its metabolites are typically at or below the limit of detectability within 24 hours following a dose.
>   Tuples from this passage:
> **doc_2559** · Ramelteon › Pharmacology › Pharmacokinetics › Special populations
>   ★ Peak levels of ramelteon and overall exposure are about 86% and 97% higher, respectively, in elderly adults compared to younger adults.
>   · Conversely, peak levels of M-II are 13% and overall exposure 30% higher in elderly adults than in younger adults.
>   ★ The elimination half-life of ramelteon is 2.6 hours in elderly adults.
>   Tuples from this passage:
>   - #9035 ★: ramelteon peak plasma concentration higher than ramelteon peak plasma concentration in younger adults (conditions: elderly adults) · verdicts: elderly adults → null
>   - #9036 ★: ramelteon overall exposure (AUC) higher than ramelteon overall exposure (AUC) in younger adults (conditions: elderly adults) · verdicts: elderly adults → null
>   - #9037 : M-II peak plasma concentration higher than M-II peak plasma concentration in younger adults (conditions: elderly adults) · verdicts: elderly adults → null
>   - #9038 : M-II overall exposure (AUC) higher than M-II overall exposure (AUC) in younger adults (conditions: elderly adults) · verdicts: elderly adults → null
>   - #9039 ★: ramelteon elimination half-life is 2.6 hours (conditions: elderly adults) · verdicts: elderly adults → null

### E13 · question 78

> Which lipid-lowering medication is preferred for a patient who is pregnant?

Gold: **Cholestyramine** · Model: **Fibrates, nicotinic acid, and cholestyramine**

Gated repeats: right (lenient) in 1 of the other 4 runs.

| Run | Answer | Correct |
|---|---|---|
| Standard k10 | Cholestyramine | ✓ |
| Standard k16 | Cholestyramine | ✓ |
| Tuple-RAG | Fibrates, nicotinic acid, and cholestyramine | ✗ |
| Tuples only | Cholestyramine | ✓ |
| Tuples only, gated | cholestyramine | ✓ |
| Oracle chunks | Cholestyramine | ✓ |
| Oracle + tuples | Cholestyramine | ✓ |
| Oracle + tuples, gated | Cholestyramine | ✓ |
| Zero-shot (CoT) | Cholestyramine | ✓ |
| GPT-5.2 Standard | Cholestyramine | ✓ |
| GPT-5.2 gated | Cholestyramine | ✓ |

- Category (retrieval/extraction/wrong condition/generation/evaluation error/undetermined): generation
- Secondary category (optional): evaluation error
- Note: listed all three options from the source (chunk rank 1, #3561), corpus does not single out cholestyramine

> [!note]- Model response
> REASONING: The provided text explicitly states that while statins are typically used for hypercholesterolemia, other agents including fibrates, nicotinic acid, and cholestyramine are recommended for pregnant women. The structured facts confirm that "fibrates, nicotinic acid, and cholestyramine [are] recommended for hypercholesterolemia treatment" specifically for "pregnant women," whereas statins are generally avoided due to lack of safety data or potential risks, making these alternative agents the preferred choice in this context.
> 
> ANSWER: Fibrates, nicotinic acid, and cholestyramine

> [!note]- Top-10 chunks (marked sentences with their neighbours)
> - rank 1 · Hypercholesterolemia › Treatment ★◆
>   · statins decrease cholesterol in children with hypercholesterolemia, but no studies as of 2010 show improved outcomes and diet is the mainstay of therapy in childhood.
>   ★◆ other agents that may be used include fibrates, nicotinic acid, and cholestyramine.
>   · these, however, are only recommended if statins are not tolerated or in pregnant women.
> - rank 2 · Pregnancy › Management 
> - rank 3 · Labetalol › Summary 
> - rank 4 · Labetalol › Special populations 
> - rank 5 · Misoprostol › Abortion 
> - rank 6 · Gestational_hypertension › Treatment 
> - rank 7 · Voriconazole › Contraindications 
> - rank 8 · Propranolol › Summary 
> - rank 9 · Pulmonary_embolism › Anticoagulation 
> - rank 10 · Atomoxetine › Contraindications 

> [!note]- Kept tuples (49 of 50)
> - #5993 · rank 1 : primidone contraindicated in pregnancy (conditions: pregnant women) · verdicts: pregnant women → true
> - #4874 · rank 2 : misoprostol contraindicated in pregnancy maintenance (conditions: pregnant women) · verdicts: pregnant women → true
> - #3190 · rank 3 : ACE inhibitors contraindicated in gestational hypertension treatment (conditions: pregnant women) · verdicts: pregnant women → true
> - #3561 · rank 4 ★◆: fibrates, nicotinic acid, and cholestyramine recommended for hypercholesterolemia treatment (conditions: pregnant women) · verdicts: pregnant women → true
> - #6874 · rank 5 : lifestyle modification preferred method for smoking cessation (conditions: pregnant women) · verdicts: pregnant women → true
> - #3191 · rank 6 : angiotensin receptor blockers contraindicated in gestational hypertension treatment (conditions: pregnant women) · verdicts: pregnant women → true
> - #4783 · rank 7 : methotrexate contraindicated in pregnancy (conditions: pregnant women) · verdicts: pregnant women → true
> - #3192 · rank 8 : direct renin inhibitors contraindicated in gestational hypertension treatment (conditions: pregnant women) · verdicts: pregnant women → true
> - #7044 · rank 9 : blood pressure medications recommended for hypertension management (conditions: pregnant women; systolic blood pressure >150 mmHg) · verdicts: pregnant women → true; systolic blood pressure >150 mmHg → null
> - #6094 · rank 10 : propylthiouracil preferred over methimazole (conditions: women who may become pregnant) · verdicts: women who may become pregnant → null
> - #3704 · rank 11 : propylthiouracil preferred over methimazole (conditions: pregnant women in first trimester) · verdicts: pregnant women in first trimester → null
> - #7045 · rank 12 : blood pressure medications recommended for hypertension management (conditions: pregnant women; diastolic blood pressure >100 mmHg) · verdicts: pregnant women → true; diastolic blood pressure >100 mmHg → null
> - #3545 · rank 13 : further lipid testing little benefit for patients on statin therapy (conditions: on statin therapy) · verdicts: on statin therapy → null
> - #3891 · rank 14 : labetalol indicated for treatment of pregnancy-induced hypertension (conditions: pregnant women) · verdicts: pregnant women → true
> - #3521 · rank 15 : lipid-lowering medications usually required for lowering of LDL (conditions: very high cholesterol; familial hypercholesterolemia) · verdicts: very high cholesterol → null; familial hypercholesterolemia → null
> - #3562 · rank 16 : lipid-lowering therapy recommended against hypercholesterolemia treatment (conditions: limited life expectancy) · verdicts: limited life expectancy → null
> - #5940 · rank 17 : heavy lifting contraindicated in pregnancy exercise regimen (conditions: pregnant women) · verdicts: pregnant women → true
> - #3196 · rank 18 : labetalol recommended for severe pregnancy hypertension (conditions: pregnant women) · verdicts: pregnant women → true
> - #8382 · rank 19 : 5α-reductase inhibitors contraindicated in BPH treatment (conditions: pregnant women) · verdicts: pregnant women → true
> - #3543 · rank 20 : routine lipid screening recommended for lipid disorders (conditions: women >= 50 years) · verdicts: women >= 50 years → null
> - #6093 · rank 21 : propylthiouracil preferred over methimazole (conditions: first trimester of pregnancy) · verdicts: first trimester of pregnancy → null
> - #6642 · rank 22 : methotrexate contraindicated in rheumatoid arthritis treatment (conditions: pregnant women) · verdicts: pregnant women → true
> - #6089 · rank 23 : propylthiouracil contraindicated in hyperthyroidism treatment (conditions: pregnancy) · verdicts: pregnancy → true
> - #6095 · rank 24 : methimazole preferred over propylthiouracil (conditions: second trimester of pregnancy) · verdicts: second trimester of pregnancy → null
> - #3194 · rank 25 : hydralazine recommended for severe pregnancy hypertension (conditions: pregnant women) · verdicts: pregnant women → true
> - #3537 · rank 26 : routine lipid screening recommended for lipid disorders (conditions: women >= 45 years) · verdicts: women >= 45 years → null
> - #3888 · rank 27 : labetalol indicated for hypertension (conditions: pregnancy) · verdicts: pregnancy → true
> - #6508 · rank 28 : acitretin contraindicated in use (conditions: women of childbearing age; not taking measures to prevent pregnancy) · verdicts: women of childbearing age → null; not taking measures to prevent pregnancy → null
> - #6096 · rank 29 : methimazole preferred over propylthiouracil (conditions: third trimester of pregnancy) · verdicts: third trimester of pregnancy → null
> - #5939 · rank 30 : at least 150 minutes/week of moderate exercise recommended for pregnancy management (conditions: pregnant women) · verdicts: pregnant women → true
> - #5961 · rank 31 : flying approved until 36 weeks of gestational age (conditions: low risk pregnancies) · verdicts: low risk pregnancies → null
> - #5836 · rank 32 : delivery before 39 weeks by labour induction or caesarean section recommended against pregnancy management (conditions: pregnant women; no other medical reasons requiring early delivery) · verdicts: pregnant women → true; no other medical reasons requiring early delivery → null
> - #3195 · rank 33 : nifedipine recommended for severe pregnancy hypertension (conditions: pregnant women) · verdicts: pregnant women → true
> - #2113 · rank 34 : statins recommended for treatment of high blood lipids in chronic kidney disease (conditions: chronic kidney disease; age <= 50 years; other indications for statin therapy) · verdicts: chronic kidney disease → null; age <= 50 years → null; other indications for statin therapy → null
> - #8148 · rank 35 : oral isotretinoin contraindicated in pregnancy (conditions: women of childbearing age) · verdicts: women of childbearing age → null
> - #5942 · rank 36 : high impact sports contraindicated in pregnancy exercise regimen (conditions: pregnant women) · verdicts: pregnant women → true
> - #5900 · rank 37 : professional medical advice for diet recommended for dietary management (conditions: pregnant women with medical conditions affecting diet) · verdicts: pregnant women with medical conditions affecting diet → null
> - #5949 · rank 38 : exposure to bright light at night recommended against pregnancy management (conditions: pregnant women; last trimester) · verdicts: pregnant women → true; last trimester → null
> - #5825 · rank 39 : praziquantel not recommended in first trimester of pregnancy (conditions: pregnant women in first trimester) · verdicts: pregnant women in first trimester → null
> - #3193 · rank 40 : methyldopa recommended for severe pregnancy hypertension (conditions: pregnant women) · verdicts: pregnant women → true
> - #4937 · rank 41 : misoprostol indicated for labor induction (conditions: pregnant women) · verdicts: pregnant women → true
> - #2506 · rank 43 : CT angiography contraindicated in diagnostic imaging (conditions: pregnant women) · verdicts: pregnant women → true
> - #4936 · rank 44 : misoprostol contraindicated in labor induction (conditions: pregnant women) · verdicts: pregnant women → true
> - #7261 · rank 45 : topiramate not contraindicated for breastfeeding (conditions: lactating women) · verdicts: lactating women → null
> - #5674 · rank 46 : dipipanone not recommended for new patients (conditions: new patients) · verdicts: new patients → null
> - #5948 · rank 47 : shift work recommended against pregnancy management (conditions: pregnant women; last trimester) · verdicts: pregnant women → true; last trimester → null
> - #2929 · rank 48 : tetracycline antibiotics contraindicated in treatment (conditions: pregnancy) · verdicts: pregnancy → true
> - #8819 · rank 49 : antibiotics appropriate for pregnancy recommended for Lyme disease treatment (conditions: pregnant women) · verdicts: pregnant women → true
> - #6643 · rank 50 : leflunomide contraindicated in rheumatoid arthritis treatment (conditions: pregnant women) · verdicts: pregnant women → true

> [!note]- Dropped tuples (1 of 50)
> - #6090 · rank 42 : propylthiouracil recommended against front-line antithyroid therapy (conditions: non-pregnant adults) · verdicts: non-pregnant adults → false

> [!note]- Tuples in the whole store naming the gold answer, not retrieved (22)
> - #1955 ★: antipruritics (e.g., cholestyramine) indicated for relief of itching (conditions: patients with primary sclerosing cholangitis) · verdicts: patients with primary sclerosing cholangitis → not evaluated
> - #2031 ★: cholestyramine indicated for pruritus (conditions: liver failure; cholestasis) · verdicts: liver failure → null; cholestasis → null
> - #2032 ★: cholestyramine indicated for diarrhea resulting from bile acid malabsorption (conditions: Crohn's disease; post-ileal resection) · verdicts: Crohn's disease → null; post-ileal resection → null
> - #2033 ★: cholestyramine indicated for primary idiopathic bile acid diarrhea (conditions: chronic functional diarrhea) · verdicts: chronic functional diarrhea → null
> - #2034 ★: cholestyramine indicated for chronic diarrhea (conditions: postcholecystectomy syndrome) · verdicts: postcholecystectomy syndrome → null
> - #2035 ★: cholestyramine indicated for diarrhea (conditions: post-vagotomy) · verdicts: post-vagotomy → null
> - #2036 ★: cholestyramine adjunct to vancomycin (conditions: Clostridioides difficile infection) · verdicts: Clostridioides difficile infection → null
> - #2037 ★: cholestyramine indicated for drug elimination (wash out) (conditions: taking leflunomide; severe side effects) · verdicts: taking leflunomide → null; severe side effects → null
> - #2038 ★: cholestyramine indicated for drug elimination (wash out) (conditions: taking teriflunomide; severe side effects) · verdicts: taking teriflunomide → null; severe side effects → null
> - #2039 ★: topical colestyramine ointment indicated for diaper rash (conditions: infants; toddlers) · verdicts: infants → false; toddlers → false
> - #2040 ★: cholestyramine reduces calcium oxalate stone formation (conditions: patients with hyperoxaluria) · verdicts: patients with hyperoxaluria → null
> - #2041 ★: cholestyramine improves cognitive test scores and MRI volumetrics (conditions: Alzheimer's disease or mild cognitive impairment; history of exposure to environmental toxins) · verdicts: Alzheimer's disease or mild cognitive impairment → null; history of exposure to environmental toxins → null
> - #2042 ★: cholestyramine requires cautious use in intestinal obstruction risk (conditions: history of bowel surgery) · verdicts: history of bowel surgery → null
> - #2043 ★: cholestyramine requires medical consultation before use cholestyramine therapy (conditions: hypothyroidism) · verdicts: hypothyroidism → null
> - #2044 ★: cholestyramine requires medical consultation before use cholestyramine therapy (conditions: diabetes) · verdicts: diabetes → null
> - #2045 ★: cholestyramine requires medical consultation before use cholestyramine therapy (conditions: nephrotic syndrome) · verdicts: nephrotic syndrome → null
> - #2046 ★: cholestyramine requires medical consultation before use cholestyramine therapy (conditions: dysproteinemia) · verdicts: dysproteinemia → null
> - #2047 ★: cholestyramine requires medical consultation before use cholestyramine therapy (conditions: obstructive liver disease) · verdicts: obstructive liver disease → null
> - #2048 ★: cholestyramine requires medical consultation before use cholestyramine therapy (conditions: kidney disease) · verdicts: kidney disease → null
> - #2049 ★: cholestyramine requires medical consultation before use cholestyramine therapy (conditions: alcoholism) · verdicts: alcoholism → null
> - #3560 ★◆: fibrates, nicotinic acid, and cholestyramine recommended for hypercholesterolemia treatment (conditions: statin intolerance) · verdicts: statin intolerance → null
> - #4960 ★: cholestyramine safe to use in myasthenia gravis (conditions: patients with myasthenia gravis) · verdicts: patients with myasthenia gravis → not evaluated

> [!note]- Gold-article passages naming the gold answer, with their tuples
> **doc_0570** · Cholestyramine › Summary
>   ★ Colestyramine (INN) or cholestyramine (USAN) (trade names Questran, Questran Light, Cholybar, Olestyr, Quantalan, Vasosan) is a bile acid sequestrant, which binds bile in the gastrointestinal tract to prevent its reabsorption.
>   · It is a strong ion exchange resin, which means it can exchange its chloride anions with anionic bile acids in the gastrointestinal tract and bind them strongly in the resin matrix.
>   · The functional group of the anion exchange resin is a quaternary ammonium group attached to an inert styrene-divinylbenzene copolymer.
>   ★ Colestyramine removes bile acids from the body by forming insoluble complexes with bile acids in the intestine, which are then excreted in the feces.
>   · As a result of this loss of bile acids, more plasma cholesterol is converted to bile acids in the liver to normalise levels.
>   Tuples from this passage:
> **doc_0571** · Cholestyramine › Medical uses
>   ★ Bile acid sequestrants such as colestyramine were first used to treat high levels of cholesterol, but since the introduction of statins, now have only a minor role for this indication.
>   · They can also be used to treat the pruritus, or itching, that often occurs during liver failure and other types of cholestasis where the ability to eliminate bile acids is reduced.
>   ★ Colestyramine is commonly used to treat diarrhea resulting from bile acid malabsorption.
>   · It was first used for this in Crohn's disease patients who had undergone ileal resection.
>   · When this section is removed, the bile acids pass into the large bowel and cause diarrhea due to stimulation of chloride/fluid secretion by the colonocytes resulting in a secretory diarrhea.
>   ★ Colestyramine prevents this increase in water by making the bile acids insoluble and osmotically inactive.
>   ★ Colestyramine is also used in the control of other types of bile acid diarrhea.
>   ★ The primary, idiopathic form of bile acid diarrhea is a common cause of chronic functional diarrhea, often misdiagnosed as diarrhea-predominant irritable bowel syndrome (IBS-D), and most of these patients respond to colestyramine.
>   · It is beneficial in the treatment of postcholecystectomy syndrome chronic diarrhea.
>   ★ Colestyramine is also useful in treating post-vagotomy diarrhea.
>   ★ Colestyramine can be helpful in the treatment of Clostridioides difficile infections, to absorb toxins A and B, and reduce the diarrhea and the other symptoms these toxins cause.
>   · However, because it is not an anti-infective, it is used in concert with vancomycin.
>   · It is also used in the "wash out" procedure in patients taking leflunomide or teriflunomide to aid drug elimination in the case of drug discontinuation due to severe side effects caused by leflunomide or teriflunomide.
>   ★ A case report suggests that colestyramine may be useful for cyanobacterial (microcystin) poisoning in dogs.
>   ★ Ointments containing colestyramine compounded with Aquaphor have been used in topical treatment of diaper rash in infants and toddlers.
>   ★ Cholestyramine also binds with oxalate in the GI tract, ultimately reducing urine oxalate and calcium oxalate stone formation.
>   Tuples from this passage:
>   - #2031 ★: cholestyramine indicated for pruritus (conditions: liver failure; cholestasis) · verdicts: liver failure → null; cholestasis → null
>   - #2032 ★: cholestyramine indicated for diarrhea resulting from bile acid malabsorption (conditions: Crohn's disease; post-ileal resection) · verdicts: Crohn's disease → null; post-ileal resection → null
>   - #2033 ★: cholestyramine indicated for primary idiopathic bile acid diarrhea (conditions: chronic functional diarrhea) · verdicts: chronic functional diarrhea → null
>   - #2034 ★: cholestyramine indicated for chronic diarrhea (conditions: postcholecystectomy syndrome) · verdicts: postcholecystectomy syndrome → null
>   - #2035 ★: cholestyramine indicated for diarrhea (conditions: post-vagotomy) · verdicts: post-vagotomy → null
>   - #2036 ★: cholestyramine adjunct to vancomycin (conditions: Clostridioides difficile infection) · verdicts: Clostridioides difficile infection → null
>   - #2037 ★: cholestyramine indicated for drug elimination (wash out) (conditions: taking leflunomide; severe side effects) · verdicts: taking leflunomide → null; severe side effects → null
>   - #2038 ★: cholestyramine indicated for drug elimination (wash out) (conditions: taking teriflunomide; severe side effects) · verdicts: taking teriflunomide → null; severe side effects → null
>   - #2039 ★: topical colestyramine ointment indicated for diaper rash (conditions: infants; toddlers) · verdicts: infants → false; toddlers → false
>   - #2040 ★: cholestyramine reduces calcium oxalate stone formation (conditions: patients with hyperoxaluria) · verdicts: patients with hyperoxaluria → null
> **doc_0572** · Cholestyramine › Medical uses › Research
>   · Studies in rodents have shown an association between alterations in the metabolism of bile acids with age-related cognitive decline.
>   ★ Experiments in rodents have shown that the use of cholestyramine alleviates cognitive decline in normalising conjugated primary bile acids and ammonia; findings that indicate a potential therapeutic role for cholestyramine in targeting intestinal bile acid absorption for age-related cognitive impairment.
>   ★ In humans, patients with Alzheimer's or mild cognitive impairment were given cholestyramine if they had a history of exposure to environmental toxins.
>   ★ Along with other specialized treatment, cholestyramine was administered to remove these toxins from the body.
>   · This treatment, part of a precision medicine protocol, produced significant improvement in various cognitive test scores and improved MRI volumetrics.
>   Tuples from this passage:
>   - #2041 ★: cholestyramine improves cognitive test scores and MRI volumetrics (conditions: Alzheimer's disease or mild cognitive impairment; history of exposure to environmental toxins) · verdicts: Alzheimer's disease or mild cognitive impairment → null; history of exposure to environmental toxins → null
> **doc_0573** · Cholestyramine › Available forms
>   ★ Colestyramine is available as powder form, in 4-g packets, or in larger canisters.
>   · In the United States, it can be purchased either as a generic medicine, or as Questran or Questran Light (Bristol-Myers Squibb).
>   Tuples from this passage:
> **doc_0575** · Cholestyramine › Side effects
>   · Increased plasma triglycerides
>   ★ Intestinal obstruction has been reported in patients with previous bowel surgery who should use colestyramine cautiously.
>   ★ Cholestyramine-induced hyperchloremic metabolic acidosis has also been reported rarely.
>   · Patients with hypothyroidism, diabetes, nephrotic syndrome, dysproteinemia, obstructive liver disease, kidney disease, or alcoholism should consult their doctor before taking this medication.
>   ★ Other drugs should be taken at least one hour before or four to six hours after colestyramine to reduce possible interference with absorption.
>   · Patients with phenylketonuria should consult with a physician before taking Questran Light because that product contains phenylalanine.
>   Tuples from this passage:
>   - #2042 ★: cholestyramine requires cautious use in intestinal obstruction risk (conditions: history of bowel surgery) · verdicts: history of bowel surgery → null
>   - #2043 ★: cholestyramine requires medical consultation before use cholestyramine therapy (conditions: hypothyroidism) · verdicts: hypothyroidism → null
>   - #2044 ★: cholestyramine requires medical consultation before use cholestyramine therapy (conditions: diabetes) · verdicts: diabetes → null
>   - #2045 ★: cholestyramine requires medical consultation before use cholestyramine therapy (conditions: nephrotic syndrome) · verdicts: nephrotic syndrome → null
>   - #2046 ★: cholestyramine requires medical consultation before use cholestyramine therapy (conditions: dysproteinemia) · verdicts: dysproteinemia → null
>   - #2047 ★: cholestyramine requires medical consultation before use cholestyramine therapy (conditions: obstructive liver disease) · verdicts: obstructive liver disease → null
>   - #2048 ★: cholestyramine requires medical consultation before use cholestyramine therapy (conditions: kidney disease) · verdicts: kidney disease → null
>   - #2049 ★: cholestyramine requires medical consultation before use cholestyramine therapy (conditions: alcoholism) · verdicts: alcoholism → null
>   - #2050 : Questran Light contraindicated in phenylketonuria management (conditions: phenylketonuria) · verdicts: phenylketonuria → null
> **doc_0576** · Cholestyramine › Drug interactions
>   · The principal overdose risk is blockage of intestine or stomach.
>   ★ Colestyramine may interfere in the absorption of fat-soluble vitamins such as vitamins A, D, E, and K.
>   · No special considerations regarding alcohol consumption are made.
>   Tuples from this passage:
> **doc_1086** · Hypercholesterolemia › Treatment
>   · Statins decrease cholesterol in children with hypercholesterolemia, but no studies as of 2010 show improved outcomes and diet is the mainstay of therapy in childhood.
>   ★◆ Other agents that may be used include fibrates, nicotinic acid, and cholestyramine.
>   · These, however, are only recommended if statins are not tolerated or in pregnant women.
>   Tuples from this passage:
>   - #3553 : statins reduce all-cause mortality (conditions: people without pre-existing cardiovascular disease) · verdicts: people without pre-existing cardiovascular disease → null
>   - #3554 : statins reduce fatal and non-fatal coronary heart disease (conditions: people without pre-existing cardiovascular disease) · verdicts: people without pre-existing cardiovascular disease → null
>   - #3555 : statins reduce strokes (conditions: people without pre-existing cardiovascular disease) · verdicts: people without pre-existing cardiovascular disease → null
>   - #3556 : high-intensity statin therapy provides greater benefit than standard statin therapy cardiovascular disease risk reduction (conditions: people with hypercholesterolemia) · verdicts: people with hypercholesterolemia → null
>   - #3557 : statins improve quality of life (conditions: people without existing cardiovascular disease) · verdicts: people without existing cardiovascular disease → null
>   - #3558 : statins decrease cholesterol (conditions: children with hypercholesterolemia) · verdicts: children with hypercholesterolemia → false
>   - #3559 : diet is mainstay of therapy for hypercholesterolemia (conditions: children) · verdicts: children → false
>   - #3560 ★◆: fibrates, nicotinic acid, and cholestyramine recommended for hypercholesterolemia treatment (conditions: statin intolerance) · verdicts: statin intolerance → null
>   - #3561 ★◆: fibrates, nicotinic acid, and cholestyramine recommended for hypercholesterolemia treatment (conditions: pregnant women) · verdicts: pregnant women → true

### E14 · question 80

> Which pharmacological treatment is preferred for a patient who has osteoporosis and Stage 4 chronic kidney disease?

Gold: **Denosumab** · Model: **Calcitriol**

Gated repeats: right (lenient) in 1 of the other 4 runs.

| Run | Answer | Correct |
|---|---|---|
| Standard k10 | Insufficient evidence | ✗ |
| Standard k16 | Bisphosphonates | ✗ |
| Tuple-RAG | Teriparatide | ✗ |
| Tuples only | Calcitriol | ✗ |
| Tuples only, gated | Calcitriol | ✗ |
| Oracle chunks | Bisphosphonates | ✗ |
| Oracle + tuples | Teriparatide | ✗ |
| Oracle + tuples, gated | Teriparatide | ✗ |
| Zero-shot (CoT) | Teriparatide | ✗ |
| GPT-5.2 Standard | Calcitriol | ✗ |
| GPT-5.2 gated | Calcitriol | ✗ |

- Category (retrieval/extraction/wrong condition/generation/evaluation error/undetermined): undetermined
- Secondary category (optional): 
- Note: not in corpus

> [!note]- Model response
> REASONING: The patient has osteoporosis and Stage 4 chronic kidney disease (CKD). Denosumab is indicated for osteoporosis but carries a boxed warning for severe hypocalcemia and life-threatening events in patients with advanced kidney disease, making it risky. Bisphosphonates are standard for osteoporosis but require dose adjustments or discontinuation in CKD due to renal clearance, and their use in Stage 4 CKD is often limited or contraindicated depending on eGFR. However, the provided evidence explicitly states that "calcitriol is recommended for vitamin d deficiency and control of metabolic bone disease" in the context of CKD. While calcitriol is primarily for CKD-MBD, it is the only osteoporosis/bone-related treatment in the evidence that is explicitly recommended for CKD patients without a specific contraindication for Stage 4 CKD in the provided text (unlike denosumab's warning or bisphosphonates' renal clearance issues). Among the choices typically considered for osteoporosis in CKD, calcitriol (or active vitamin D analogs) is often used to manage bone health when other agents are restricted. Given the specific warning against denosumab in advanced kidney disease and the renal clearance issue with bisphosphonates, calcitriol is the safest supported option in the provided evidence for a patient with CKD and bone disease.
> 
> ANSWER: Calcitriol

> [!note]- Top-10 chunks (marked sentences with their neighbours)
> - rank 1 · Chronic_kidney_disease › Other measures ◆
>   · it is unclear if androgens improve anemia.
>   ◆ calcitriol is recommended for vitamin d deficiency and control of metabolic bone disease.
>   · phosphate binders are used to control the serum phosphate levels, which are usually elevated in advanced chronic kidney disease.
> - rank 2 · Chronic_kidney_disease › Summary 
> - rank 3 · Essential_tremor › Pharmacological treatments 
> - rank 4 · Denosumab › United States ★
>   · s.
>   ★ food and drug administration ( fda ) to review the potential uses of denosumab.
>   ★ in october 2009, the fda delayed approval of denosumab, stating that it needed more information.
>   ★ in june 2010, denosumab was approved by the fda for use in postmenopausal women with risk of osteoporosis under the brand name prolia, and in november 2010, as xgeva for the prevention of skeleton - related events in people with bone metastases from solid tumors.
>   ★ denosumab is the first rankl inhibitor to be approved by the fda.
>   ★ in june 2013, the fda approved denosumab for treatment of adults and skeletally mature adolescents with giant cell tumor of bone that is unresectable or where resection would result in significant morbidity.
>   · in january 2024, the fda added a boxed warning to the prescription label for prolia because of the risk of severe hypocalcemia in those with advanced kidney disease.
>   · an fda review found that prolia had resulted in " hospitalization, life - threatening events, and death " in that population.
>   ★ in march 2024, the fda approved applications from sandoz for jubbonti ( denosumab - bbdz ), a biosimilar to prolia ; and wyost ( denosumab - bbdz ), a biosimilar to xgeva.
>   ★ in february 2025, the fda approved denosumab - dssb, sold under the brand name ospomyv, as a biosimiar to prolia ; and also sold under the brand name xbryk as a biosimilar to xgeva.
>   ★ in february 2025, the fda approved denosumab - bmwo, sold under the brand name stoboclo, as a biosimiar to prolia ; and sold under the brand name osenvelt as a biosimilar to xgeva.
>   ★ in march 2025, the fda approved denosumab - bnht, sold under the brand name bomyntra, as a biosimiar to prolia ; and sold under the brand name conexxence as a biosimilar to xgeva.
>   ★ in september 2025, denosumab - qbde ( enoby ), a biosimiar to prolia ; and denosumab - qbde ( xtrenbo ) a biosimilar to xgeva were approved for medical use in the
> - rank 5 · Osteoporosis › Summary 
> - rank 6 · Sevelamer › Medical uses 
> - rank 7 · Low-molecular-weight_heparin › Manufacturing process 
> - rank 8 · Kidney_stone_disease › Treatment 
> - rank 9 · Chronic_kidney_disease › Survival without dialysis 
> - rank 10 · Chronic_kidney_disease › Blood pressure 

> [!note]- Kept tuples (38 of 50)
> - #6804 · rank 1 : sevelamer indicated for management of hyperphosphatemia (conditions: adults; stage 4 chronic kidney disease; on hemodialysis) · verdicts: adults → true; stage 4 chronic kidney disease → true; on hemodialysis → null
> - #2114 · rank 3 : medications cleared by kidneys requires dose adjustment or discontinuation in chronic kidney disease management (conditions: chronic kidney disease) · verdicts: chronic kidney disease → true
> - #6803 · rank 4 : sevelamer indicated for hyperphosphatemia (conditions: chronic kidney disease) · verdicts: chronic kidney disease → true
> - #6807 · rank 5 : sevelamer contraindicated in phosphate binder therapy (conditions: hypophosphatemia) · verdicts: hypophosphatemia → null
> - #2135 · rank 6 ◆: calcitriol recommended for control of metabolic bone disease (conditions: chronic kidney disease) · verdicts: chronic kidney disease → true
> - #5529 · rank 8 : pharmacologic treatment recommended for osteoporosis (conditions: BMD T-score -2.5 or below) · verdicts: BMD T-score -2.5 or below → true
> - #2057 · rank 9 : NSAIDs contraindicated in chronic kidney disease management (conditions: patients with chronic kidney disease) · verdicts: patients with chronic kidney disease → true
> - #8566 · rank 12 ★: denosumab indicated for treatment of osteoporosis (conditions: postmenopausal women) · verdicts: postmenopausal women → null
> - #8559 · rank 13 ★: denosumab (Prolia) increases risk of severe hypocalcemia (conditions: advanced kidney disease) · verdicts: advanced kidney disease → true
> - #5528 · rank 14 : pharmacologic treatment recommended for osteoporosis (conditions: hip or spine fracture related to osteoporosis) · verdicts: hip or spine fracture related to osteoporosis → null
> - #2113 · rank 15 : statins recommended for treatment of high blood lipids in chronic kidney disease (conditions: chronic kidney disease; age <= 50 years; other indications for statin therapy) · verdicts: chronic kidney disease → true; age <= 50 years → null; other indications for statin therapy → null
> - #8924 · rank 16 : bisphosphonate treatment recommended duration up to 6 years of intravenous medication (conditions: high fracture risk) · verdicts: high fracture risk → null
> - #8923 · rank 17 : bisphosphonate treatment recommended duration up to 10 years of oral medication (conditions: high fracture risk) · verdicts: high fracture risk → null
> - #8561 · rank 18 ★: denosumab indicated for treatment of postmenopausal osteoporosis (conditions: postmenopausal women) · verdicts: postmenopausal women → null
> - #5674 · rank 19 : dipipanone not recommended for new patients (conditions: new patients) · verdicts: new patients → null
> - #2145 · rank 20 : nephrology referral required for chronic kidney disease management (conditions: Stage 4 CKD; eGFR decreasing by >3 mL/min/year) · verdicts: Stage 4 CKD → true; eGFR decreasing by >3 mL/min/year → null
> - #8928 · rank 21 : bisphosphonates tentative evidence of benefit osteoporosis treatment (conditions: males) · verdicts: males → null
> - #8936 · rank 22 : hormone replacement therapy recommended against osteoporosis treatment (conditions: women without menopausal symptoms) · verdicts: women without menopausal symptoms → null
> - #2134 · rank 23 ◆: calcitriol recommended for vitamin D deficiency (conditions: chronic kidney disease) · verdicts: chronic kidney disease → true
> - #8935 · rank 24 : hormone replacement therapy recommended for osteoporosis treatment (conditions: women with menopausal symptoms) · verdicts: women with menopausal symptoms → null
> - #2086 · rank 25 : Chronic kidney disease screening recommended for patients aged > 60 years (conditions: age > 60 years) · verdicts: age > 60 years → null
> - #2144 · rank 26 : nephrology referral required for chronic kidney disease management (conditions: Stage 4 CKD; eGFR <30 mL/min/1.73m2) · verdicts: Stage 4 CKD → true; eGFR <30 mL/min/1.73m2 → true
> - #2136 · rank 28 : phosphate binders used for control of serum phosphate levels (conditions: chronic kidney disease; advanced chronic kidney disease) · verdicts: chronic kidney disease → true; advanced chronic kidney disease → true
> - #2825 · rank 29 ★: denosumab contraindicated in osteoporosis treatment (conditions: hypocalcemia) · verdicts: hypocalcemia → null
> - #8560 · rank 30 ★: denosumab (Prolia) associated with hospitalization, life-threatening events, and death (conditions: advanced kidney disease) · verdicts: advanced kidney disease → true
> - #8934 · rank 31 : calcitonin recommended against osteoporosis treatment (conditions: patients with osteoporosis) · verdicts: patients with osteoporosis → true
> - #2112 · rank 32 : statins recommended for treatment of high blood lipids in chronic kidney disease (conditions: chronic kidney disease; age > 50 years) · verdicts: chronic kidney disease → true; age > 50 years → null
> - #2060 · rank 34 : referral to dietitian recommended for chronic kidney disease management (conditions: patients with chronic kidney disease who require dietary restrictions) · verdicts: patients with chronic kidney disease who require dietary restrictions → null
> - #2177 · rank 35 : dialysis no survival difference compared to conservative kidney management (conditions: elderly patients with comorbidities) · verdicts: elderly patients with comorbidities → null
> - #3628 · rank 36 : hemodialysis indicated for severe hyperkalemia (conditions: underlying cause cannot be corrected swiftly; no response to temporising measures) · verdicts: underlying cause cannot be corrected swiftly → null; no response to temporising measures → null
> - #2823 · rank 38 ★: denosumab recommended for postmenopausal osteoporosis treatment (conditions: postmenopausal osteoporosis) · verdicts: postmenopausal osteoporosis → null
> - #2071 · rank 40 : CKD-mineral and bone disorders associated with poor outcomes (conditions: patients with CKD) · verdicts: patients with CKD → true
> - #2105 · rank 42 : Angiotensin II receptor antagonists (ARBs) recommended as first line for blood pressure management (conditions: chronic kidney disease (CKD)) · verdicts: chronic kidney disease (CKD) → true
> - #2048 · rank 44 : cholestyramine requires medical consultation before use cholestyramine therapy (conditions: kidney disease) · verdicts: kidney disease → true
> - #2811 · rank 46 ★: Denosumab (Prolia) indicated for treatment of osteoporosis (conditions: postmenopausal women; high risk for fracture) · verdicts: postmenopausal women → null; high risk for fracture → null
> - #2102 · rank 47 : non-dialysis-dependent chronic kidney disease (NDD-CKD) encompasses established chronic kidney disease (conditions: not requiring kidney replacement therapy) · verdicts: not requiring kidney replacement therapy → null
> - #2103 · rank 48 : end-stage kidney disease (ESKD) refers to condition requiring kidney replacement therapy (conditions: requiring dialysis or transplant) · verdicts: requiring dialysis or transplant → null
> - #8929 · rank 49 : alendronic acid/colecalciferol indicated for osteoporosis treatment (conditions: post-menopausal women) · verdicts: post-menopausal women → null

> [!note]- Dropped tuples (12 of 50)
> - #6805 · rank 2 : sevelamer indicated for management of hyperphosphatemia (conditions: adults; stage 5 chronic kidney disease; on hemodialysis) · verdicts: adults → true; stage 5 chronic kidney disease → false; on hemodialysis → null
> - #8922 · rank 7 : bisphosphonate treatment recommended to stop osteoporosis management (conditions: low fracture risk; 3 years of intravenous medication) · verdicts: low fracture risk → false; 3 years of intravenous medication → null
> - #2149 · rank 10 : nephrology referral useful for chronic kidney disease management (conditions: CKD Stage 3; findings suggesting secondary disease amenable to specific treatment) · verdicts: CKD Stage 3 → false; findings suggesting secondary disease amenable to specific treatment → null
> - #8921 · rank 11 : bisphosphonate treatment recommended to stop osteoporosis management (conditions: low fracture risk; 5 years of oral medication) · verdicts: low fracture risk → false; 5 years of oral medication → null
> - #2150 · rank 27 : kidney replacement therapy (dialysis or kidney transplant) usually required for management of chronic kidney disease (conditions: stage 5 CKD) · verdicts: stage 5 CKD → false
> - #2147 · rank 33 : nephrology referral useful for chronic kidney disease management (conditions: CKD Stage 3; difficult to control blood pressure) · verdicts: CKD Stage 3 → false; difficult to control blood pressure → null
> - #2182 · rank 37 : conservative kidney management associated with sustained overall quality of life (conditions: end-stage chronic kidney disease) · verdicts: end-stage chronic kidney disease → false
> - #8556 · rank 39 ★: denosumab (Prolia) indicated for treatment of osteoporosis (conditions: postmenopausal women; risk of osteoporosis) · verdicts: postmenopausal women → null; risk of osteoporosis → false
> - #2179 · rank 41 : conservative kidney management associated with survival of several years (conditions: end-stage chronic kidney disease) · verdicts: end-stage chronic kidney disease → false
> - #2183 · rank 43 : conservative kidney management associated with common use of acute care services (conditions: end-stage chronic kidney disease) · verdicts: end-stage chronic kidney disease → false
> - #8920 · rank 45 : bisphosphonates recommended against secondary osteoporosis treatment (conditions: children) · verdicts: children → false
> - #2184 · rank 50 : conservative kidney management associated with highly variable intensity of end-of-life care (conditions: end-stage chronic kidney disease) · verdicts: end-stage chronic kidney disease → false

> [!note]- Tuples in the whole store naming the gold answer, not retrieved (25)
> - #1622 ★: denosumab or bisphosphonates reduces risk of bone pain, fractures, and bone hypercalcemia (conditions: metastatic breast cancer; bone metastases) · verdicts: metastatic breast cancer → not evaluated; bone metastases → not evaluated
> - #2812 ★: Denosumab (Prolia) indicated for increase bone mass in osteoporosis (conditions: men; high risk for fracture) · verdicts: men → null; high risk for fracture → null
> - #2813 ★: Denosumab (Prolia) indicated for treatment of glucocorticoid-induced osteoporosis (conditions: men or women; high risk for fracture) · verdicts: men or women → true; high risk for fracture → null
> - #2814 ★: Denosumab (Prolia) indicated for increase bone mass (conditions: men; high risk for fracture; receiving androgen deprivation therapy; nonmetastatic prostate cancer) · verdicts: men → null; high risk for fracture → null; receiving androgen deprivation therapy → null; nonmetastatic prostate cancer → null
> - #2815 ★: Denosumab (Prolia) indicated for increase bone mass (conditions: women; high risk for fracture; receiving adjuvant aromatase inhibitor therapy; breast cancer) · verdicts: women → null; high risk for fracture → null; receiving adjuvant aromatase inhibitor therapy → null; breast cancer → null
> - #2816 ★: Denosumab (Xgeva) indicated for prevention of skeletal-related events (conditions: multiple myeloma) · verdicts: multiple myeloma → null
> - #2817 ★: Denosumab (Xgeva) indicated for prevention of skeletal-related events (conditions: bone metastases from solid tumors) · verdicts: bone metastases from solid tumors → null
> - #2818 ★: Denosumab (Xgeva) indicated for treatment of giant cell tumor of bone (conditions: adults or skeletally mature adolescents; unresectable tumor or surgical resection likely to result in severe morbidity) · verdicts: adults or skeletally mature adolescents → true; unresectable tumor or surgical resection likely to result in severe morbidity → null
> - #2819 ★: Denosumab (Xgeva) indicated for treatment of hypercalcemia of malignancy (conditions: refractory to bisphosphonate therapy) · verdicts: refractory to bisphosphonate therapy → null
> - #2820 ★: denosumab reduces risk of fractures (conditions: cancer) · verdicts: cancer → null
> - #2821 ★: denosumab reduces risk of fractures (conditions: postmenopausal osteoporosis) · verdicts: postmenopausal osteoporosis → null
> - #2822 ★: denosumab increases risk of infection (conditions: postmenopausal osteoporosis) · verdicts: postmenopausal osteoporosis → null
> - #2824 ★: denosumab not effective for osteoporosis treatment (conditions: males) · verdicts: males → null
> - #2826 ★: denosumab increases risk of osteonecrosis of the jaw (conditions: following extraction of teeth or oral surgical procedures) · verdicts: following extraction of teeth or oral surgical procedures → null
> - #2827 ★: invasive dental procedures recommended against denosumab therapy (conditions: within 6 months after injection) · verdicts: within 6 months after injection → null
> - #2828 ★: discontinuation of denosumab associated with rebound increase in bone turnover (conditions: children) · verdicts: children → false
> - #8557 ★: denosumab (Xgeva) indicated for prevention of skeleton-related events (conditions: bone metastases from solid tumors) · verdicts: bone metastases from solid tumors → null
> - #8558 ★: denosumab indicated for treatment of giant cell tumor of bone (conditions: adults or skeletally mature adolescents; unresectable tumor or resection would result in significant morbidity) · verdicts: adults or skeletally mature adolescents → true; unresectable tumor or resection would result in significant morbidity → null
> - #8562 ★: denosumab indicated for treatment of bone loss (conditions: men; prostate cancer; hormone ablation therapy) · verdicts: men → null; prostate cancer → null; hormone ablation therapy → null
> - #8563 ★: denosumab indicated for prevention of bone complications (conditions: adults; advanced cancer involving bone) · verdicts: adults → true; advanced cancer involving bone → null
> - #8564 ★: denosumab indicated for treatment of giant cell tumor of bone (conditions: adults) · verdicts: adults → true
> - #8565 ★: denosumab indicated for treatment of giant cell tumor of bone (conditions: skeletally mature adolescents) · verdicts: skeletally mature adolescents → null
> - #8567 ★: denosumab indicated for treatment of bone loss (conditions: men; increased risk of fractures; bone loss linked to hormone ablation) · verdicts: men → null; increased risk of fractures → null; bone loss linked to hormone ablation → null
> - #8568 ★: denosumab indicated for treatment of bone loss (conditions: long-term treatment with systemic glucocorticoid) · verdicts: long-term treatment with systemic glucocorticoid → null
> - #8569 ★: denosumab indicated for prevention of skeletal-related events (conditions: adults; advanced malignancies involving bone) · verdicts: adults → true; advanced malignancies involving bone → null

> [!note]- Gold-article passages naming the gold answer, with their tuples
> **doc_0790** · Denosumab › Summary
>   ★ Denosumab, sold under the brand names Prolia and Xgeva among others, is a human monoclonal antibody used for the treatment of osteoporosis, treatment-induced bone loss, metastases to bone, and giant cell tumor of bone.
>   · The most common side effects are joint and muscle pain in the arms or legs.
>   ★ Denosumab is a human IgG2 monoclonal antibody that inhibits the protein RANKL (receptor activator of nuclear factor kappa-Β ligand).
>   · RANKL is essential for the formation, function and survival of  decreasing the development of osteoclasts, which are cells that resorb (break down) bone.
>   ★ Denosumab binds to RANKL with high affinity and specificity, preventing the interaction between RANKL and RANK (receptor activator of nuclear factor-kappa B).
>   · This leads to a reduction in osteoclast numbers and function, and a decrease in bone resorption in cortical and trabecular bones, including cancer-induced bone destruction.
>   Tuples from this passage:
> **doc_0791** · Denosumab › Medical uses
>   ★ Denosumab (as Prolia) is indicated for the treatment of postmenopausal women with osteoporosis at high risk for fracture; to increase bone mass in men with osteoporosis at high risk for fracture; the treatment of glucocorticoid-induced osteoporosis in men and women at high risk for fracture; to increase bone mass in men at high risk for fracture receiving androgen deprivation therapy for nonmetastatic prostate cancer; to increase bone mass in women at high risk for fracture receiving adjuvant aromatase inhibitor therapy for breast cancer.
>   ★ Denosumab (as Xgeva) is indicated for the prevention of skeletal-related events in people with multiple myeloma and in people with bone metastases from solid tumors; treatment of adults and skeletally mature adolescents with giant cell tumor of bone that is unresectable or where surgical resection is likely to result in severe morbidity; treatment of hypercalcemia of malignancy refractory to bisphosphonate therapy.
>   Tuples from this passage:
>   - #2811 ★: Denosumab (Prolia) indicated for treatment of osteoporosis (conditions: postmenopausal women; high risk for fracture) · verdicts: postmenopausal women → null; high risk for fracture → null
>   - #2812 ★: Denosumab (Prolia) indicated for increase bone mass in osteoporosis (conditions: men; high risk for fracture) · verdicts: men → null; high risk for fracture → null
>   - #2813 ★: Denosumab (Prolia) indicated for treatment of glucocorticoid-induced osteoporosis (conditions: men or women; high risk for fracture) · verdicts: men or women → true; high risk for fracture → null
>   - #2814 ★: Denosumab (Prolia) indicated for increase bone mass (conditions: men; high risk for fracture; receiving androgen deprivation therapy; nonmetastatic prostate cancer) · verdicts: men → null; high risk for fracture → null; receiving androgen deprivation therapy → null; nonmetastatic prostate cancer → null
>   - #2815 ★: Denosumab (Prolia) indicated for increase bone mass (conditions: women; high risk for fracture; receiving adjuvant aromatase inhibitor therapy; breast cancer) · verdicts: women → null; high risk for fracture → null; receiving adjuvant aromatase inhibitor therapy → null; breast cancer → null
>   - #2816 ★: Denosumab (Xgeva) indicated for prevention of skeletal-related events (conditions: multiple myeloma) · verdicts: multiple myeloma → null
>   - #2817 ★: Denosumab (Xgeva) indicated for prevention of skeletal-related events (conditions: bone metastases from solid tumors) · verdicts: bone metastases from solid tumors → null
>   - #2818 ★: Denosumab (Xgeva) indicated for treatment of giant cell tumor of bone (conditions: adults or skeletally mature adolescents; unresectable tumor or surgical resection likely to result in severe morbidity) · verdicts: adults or skeletally mature adolescents → true; unresectable tumor or surgical resection likely to result in severe morbidity → null
>   - #2819 ★: Denosumab (Xgeva) indicated for treatment of hypercalcemia of malignancy (conditions: refractory to bisphosphonate therapy) · verdicts: refractory to bisphosphonate therapy → null
> **doc_0792** · Denosumab › Medical uses
>   · Cancer
>   ★ A 2012 meta-analysis found that denosumab was better than placebo, zoledronic acid, and pamidronate, in reducing the risk of fractures in those with cancer.
>   · Osteoporosis
>   ★ In those with postmenopausal osteoporosis denosumab decreases the risk of fractures but increases the risk of infection.
>   · A 2013 review concluded that it is a reasonable treatment for postmenopausal osteoporosis.
>   Tuples from this passage:
>   - #2820 ★: denosumab reduces risk of fractures (conditions: cancer) · verdicts: cancer → null
>   - #2821 ★: denosumab reduces risk of fractures (conditions: postmenopausal osteoporosis) · verdicts: postmenopausal osteoporosis → null
>   - #2822 ★: denosumab increases risk of infection (conditions: postmenopausal osteoporosis) · verdicts: postmenopausal osteoporosis → null
>   - #2823 ★: denosumab recommended for postmenopausal osteoporosis treatment (conditions: postmenopausal osteoporosis) · verdicts: postmenopausal osteoporosis → null
>   - #2824 ★: denosumab not effective for osteoporosis treatment (conditions: males) · verdicts: males → null
> **doc_0793** · Denosumab › Mechanism of action
>   · Activation of RANK by RANKL promotes the maturation of pre-osteoclasts into osteoclasts.
>   ★ Denosumab inhibits this maturation of osteoclasts by binding to and inhibiting RANKL.
>   ★ Denosumab mimics the natural action of osteoprotegerin, an endogenous RANKL inhibitor, that presents with decreasing concentrations (and perhaps decreased effectiveness) in people with osteoporosis.
>   · This protects bone from degradation, and helps to counter the progression of the disease.
>   Tuples from this passage:
> **doc_0794** · Denosumab › Contraindications and interactions
>   ★ It is contraindicated in people with hypocalcemia; sufficient calcium and vitamin D levels must be reached before starting on denosumab therapy.
>   · Data regarding interactions with other drugs are missing.
>   ★ It is unlikely that denosumab exhibits any clinically relevant interactions.
>   ★ Denosumab works by lowering the hormonal message that leads to excessive osteoclast-driven bone removal and is active in the body for only six months.
>   ★ Similarly to bisphosphonates, denosumab appears to be implicated in increasing the risk of osteonecrosis of the jaw (ONJ) following extraction of teeth or oral surgical procedures but, unlike bisphosphonate, the risk declines to zero approximately 6 months after injection.
>   · Invasive dental procedures should be avoided during this time.
>   Tuples from this passage:
>   - #2825 ★: denosumab contraindicated in osteoporosis treatment (conditions: hypocalcemia) · verdicts: hypocalcemia → null
>   - #2826 ★: denosumab increases risk of osteonecrosis of the jaw (conditions: following extraction of teeth or oral surgical procedures) · verdicts: following extraction of teeth or oral surgical procedures → null
>   - #2827 ★: invasive dental procedures recommended against denosumab therapy (conditions: within 6 months after injection) · verdicts: within 6 months after injection → null
> **doc_0795** · Denosumab › Adverse effects
>   · Another trial showed significantly increased rates of eczema and hospitalization due to infections of the skin.
>   ★ It has been proposed that the increase in infections under denosumab treatment might be connected to the role of RANKL in the immune system.
>   · RANKL is expressed by T helper cells, and is thought to be involved in dendritic cell maturation.
>   ★ Discontinuation of denosumab is associated with a rebound increase in bone turnover.
>   · In rare cases this has led to severe hypercalcemia, but is common in children.
>   Tuples from this passage:
>   - #2828 ★: discontinuation of denosumab associated with rebound increase in bone turnover (conditions: children) · verdicts: children → false
> **doc_2432** · Denosumab › Society and culture › Legal status › United States
>   · In August 2009, a meeting was held between Amgen and the Advisory Committee for Reproductive Health Drugs (ACRHD) of the U.S.
>   ★ Food and Drug Administration (FDA) to review the potential uses of denosumab.
>   ★ In October 2009, the FDA delayed approval of denosumab, stating that it needed more information.
>   ★ In June 2010, denosumab was approved by the FDA for use in postmenopausal women with risk of osteoporosis under the brand name Prolia, and in November 2010, as Xgeva for the prevention of skeleton-related events in people with bone metastases from solid tumors.
>   ★ Denosumab is the first RANKL inhibitor to be approved by the FDA.
>   ★ In June 2013, the FDA approved denosumab for treatment of adults and skeletally mature adolescents with giant cell tumor of bone that is unresectable or where resection would result in significant morbidity.
>   · In January 2024, the FDA added a boxed warning to the prescription label for Prolia because of the risk of severe hypocalcemia in those with advanced kidney disease.
>   · An FDA review found that Prolia had resulted in "hospitalization, life-threatening events, and death" in that population.
>   ★ In March 2024, the FDA approved applications from Sandoz for Jubbonti (denosumab-bbdz), a biosimilar to Prolia; and Wyost (denosumab-bbdz), a biosimilar to Xgeva.
>   ★ In February 2025, the FDA approved denosumab-dssb, sold under the brand name Ospomyv, as a biosimiar to Prolia; and also sold under the brand name Xbryk as a biosimilar to Xgeva.
>   ★ In February 2025, the FDA approved denosumab-bmwo, sold under the brand name Stoboclo, as a biosimiar to Prolia; and sold under the brand name Osenvelt as a biosimilar to Xgeva.
>   ★ In March 2025, the FDA approved denosumab-bnht, sold under the brand name Bomyntra, as a biosimiar to Prolia; and sold under the brand name Conexxence as a biosimilar to Xgeva.
>   ★ In September 2025, denosumab-qbde (Enoby), a biosimiar to Prolia; and denosumab-qbde (Xtrenbo) a biosimilar to Xgeva were approved for medical use in the United States.
>   ★ In October 2025, denosumab-desu (Jubereq), a biosimilar to Xgeva; and denosumab-desu (Osvyrti), a biosimilar to Prolia were approved for medical use in the United States.
>   ★ In December 2025, denosumab-mobz (Boncresa), a biosimilar to Prolia; and denosumab-mobz (Oziltus), a biosimilar to Xgeva were approved for medical use in the United States.
>   ★ In March 2026, denosumab-adet (Ponlimsi), a biosimilar to Prolia was approved for medical use in the United States.
>   Tuples from this passage:
>   - #8556 ★: denosumab (Prolia) indicated for treatment of osteoporosis (conditions: postmenopausal women; risk of osteoporosis) · verdicts: postmenopausal women → null; risk of osteoporosis → false
>   - #8557 ★: denosumab (Xgeva) indicated for prevention of skeleton-related events (conditions: bone metastases from solid tumors) · verdicts: bone metastases from solid tumors → null
>   - #8558 ★: denosumab indicated for treatment of giant cell tumor of bone (conditions: adults or skeletally mature adolescents; unresectable tumor or resection would result in significant morbidity) · verdicts: adults or skeletally mature adolescents → true; unresectable tumor or resection would result in significant morbidity → null
>   - #8559 ★: denosumab (Prolia) increases risk of severe hypocalcemia (conditions: advanced kidney disease) · verdicts: advanced kidney disease → true
>   - #8560 ★: denosumab (Prolia) associated with hospitalization, life-threatening events, and death (conditions: advanced kidney disease) · verdicts: advanced kidney disease → true
> **doc_2433** · Denosumab › Society and culture › Legal status › European Union
>   ★ In December 2009, the Committee for Medicinal Products for Human Use (CHMP) of the European Medicines Agency issued a positive opinion for denosumab for the treatment of postmenopausal osteoporosis in women and for the treatment of bone loss in men with hormone ablation therapy for prostate cancer.
>   ★ Denosumab, as Prolia, was authorized for medical use in the EU in May 2010, and as Xgeva in July 2011.
>   · In March 2024, the CHMP adopted a positive opinion, recommending the granting of a marketing authorization for the medicinal product Jubbonti, intended for the treatment of osteoporosis in women who have been through menopause and in men at increased risk of fractures whose bone loss is linked to hormone ablation or long-term treatment with systemic glucocorticoid.
>   · The applicant for this medicinal product is Sandoz GmbH.
>   ★ Denosumab, as Wyost, a biosimilar, was authorized for medical use in the EU in May 2024 for all indications of denosumab treated by Xgeva.
>   ★ Denosumab, as Jubbonti, a biosimilar, was authorized for medical use in the EU in May 2024 for all indications of denosumab treated by Prolia.
>   · In November 2024, the CHMP adopted a positive opinion, recommending the granting of a marketing authorization for the medicinal product Obodence, intended for the treatment of osteoporosis in women who have been through menopause, treatment of bone loss linked to hormone ablation in men at increased risk of fractures, or treatment of bone loss associated with long-term treatment with systemic glucocorticoid.
>   · The applicant for this medicinal product is Samsung Bioepis NL B.V.
>   ★ Obodence is a biosimilar medicinal product that is highly similar to the reference product Prolia (denosumab), which was authorized in the EU in May 2010.
>   · Obodence was authorized for medical use in the EU in February 2025.
>   · The applicant for this medicinal product is Samsung Bioepis NL B.V.
>   ★ Xbryk is a biosimilar medicinal product that is highly similar to the reference product Xgeva (denosumab), which was authorized in the EU in July 2011.
>   · Xbryk was authorized for medical use in the EU in February 2025.
>   · The applicant for this medicinal product is Accord Healthcare S.L.U.
>   ★ Jubereq is a biosimilar medicinal product that is highly similar to the reference product Xgeva (denosumab), which was authorized in the EU in July 2011.
>   · Jubereq was authorized for medical use in the EU in May 2025.
>   · The applicant for this medicinal product is Accord Healthcare S.L.U.
>   ★ Osvyrti is a biosimilar medicinal product that is highly similar to the reference product Prolia (denosumab), which was authorized in the EU in May 2010.
>   · Osvyrti was authorized for medical use in the EU in May 2025.
>   ★ In April 2025, the CHMP adopted a positive opinion, recommending the granting of a marketing authorization for the medicinal product Denosumab BBL, intended for the treatment of osteoporosis in women who have been through menopause, treatment of bone loss linked to hormone ablation in men at increased risk of fractures or treatment of bone loss associated with long-term treatment with systemic glucocorticoid.
>   · The applicant for this medicinal product is Biosimilar Collaborations Ireland Limited.
>   ★ Denosumab BBL is a biosimilar medicinal product that is highly similar to the reference product Prolia (denosumab), which was authorized in the EU in May 2010.
>   ★ Denosumab BBL, as Evfraxy, was authorized for medical use in the EU in June 2025.
>   · In May 2025, the CHMP adopted a positive opinion, recommending the granting of a marketing authorization for the medicinal product Conexxence, intended for the treatment of osteoporosis in women who have been through menopause, bone loss linked to hormone ablation in men with prostate cancer who are at increased risk of fractures, and bone loss in adults linked to long-term treatment with systemic glucocorticoid.
>   · The applicant for this medicinal product is Fresenius Kabi Deutschland GmbH.
>   ★ Conexxence is a biosimilar medicinal product that is highly similar to the reference product Prolia (denosumab), which was authorized in the EU in May 2010.
>   · Conexxence was authorized for medical use in the EU in July 2025.
>   Tuples from this passage:
>   - #8561 ★: denosumab indicated for treatment of postmenopausal osteoporosis (conditions: postmenopausal women) · verdicts: postmenopausal women → null
>   - #8562 ★: denosumab indicated for treatment of bone loss (conditions: men; prostate cancer; hormone ablation therapy) · verdicts: men → null; prostate cancer → null; hormone ablation therapy → null
>   - #8563 ★: denosumab indicated for prevention of bone complications (conditions: adults; advanced cancer involving bone) · verdicts: adults → true; advanced cancer involving bone → null
>   - #8564 ★: denosumab indicated for treatment of giant cell tumor of bone (conditions: adults) · verdicts: adults → true
>   - #8565 ★: denosumab indicated for treatment of giant cell tumor of bone (conditions: skeletally mature adolescents) · verdicts: skeletally mature adolescents → null
>   - #8566 ★: denosumab indicated for treatment of osteoporosis (conditions: postmenopausal women) · verdicts: postmenopausal women → null
>   - #8567 ★: denosumab indicated for treatment of bone loss (conditions: men; increased risk of fractures; bone loss linked to hormone ablation) · verdicts: men → null; increased risk of fractures → null; bone loss linked to hormone ablation → null
>   - #8568 ★: denosumab indicated for treatment of bone loss (conditions: long-term treatment with systemic glucocorticoid) · verdicts: long-term treatment with systemic glucocorticoid → null
>   - #8569 ★: denosumab indicated for prevention of skeletal-related events (conditions: adults; advanced malignancies involving bone) · verdicts: adults → true; advanced malignancies involving bone → null
> **doc_2529** · Osteoporosis › Management › Pharmacologic therapy
>   · Monoclonal antibodies
>   ★ Denosumab is effective at preventing fractures (in general, but also specifically hip and vertebrae).
>   · Romosozumab (sold under the brand name Evenity) is a monoclonal antibody against sclerostin.
>   Tuples from this passage:
>   - #8930 : fluoride supplementation not effective for fracture risk reduction in osteoporosis (conditions: postmenopausal women) · verdicts: postmenopausal women → null
>   - #8931 : teriparatide effective for treatment of osteoporosis (conditions: postmenopausal women) · verdicts: postmenopausal women → null
>   - #8932 : strontium ranelate decreases risk of vertebral fractures (conditions: postmenopausal women with osteoporosis) · verdicts: postmenopausal women with osteoporosis → null
>   - #8933 : strontium ranelate decreases risk of nonvertebral fractures (conditions: postmenopausal women with osteoporosis) · verdicts: postmenopausal women with osteoporosis → null
>   - #8934 : calcitonin recommended against osteoporosis treatment (conditions: patients with osteoporosis) · verdicts: patients with osteoporosis → true
>   - #8935 : hormone replacement therapy recommended for osteoporosis treatment (conditions: women with menopausal symptoms) · verdicts: women with menopausal symptoms → null
>   - #8936 : hormone replacement therapy recommended against osteoporosis treatment (conditions: women without menopausal symptoms) · verdicts: women without menopausal symptoms → null
>   - #8937 : raloxifene decreases risk of vertebral fractures (conditions: patients with osteoporosis) · verdicts: patients with osteoporosis → true
>   - #8938 : raloxifene no effect on risk of nonvertebral fractures (conditions: patients with osteoporosis) · verdicts: patients with osteoporosis → true
>   - #8939 : raloxifene reduces risk of breast cancer (conditions: patients with osteoporosis) · verdicts: patients with osteoporosis → true
>   - #8940 : raloxifene increases risk of blood clots (conditions: patients with osteoporosis) · verdicts: patients with osteoporosis → true
>   - #8941 : raloxifene increases risk of strokes (conditions: patients with osteoporosis) · verdicts: patients with osteoporosis → true
>   - #8942 : testosterone improves bone quantity and quality (conditions: hypogonadal men) · verdicts: hypogonadal men → null
>   - #8943 : romosozumab reserved for osteoporosis treatment (conditions: patients with very high fracture risk) · verdicts: patients with very high fracture risk → null

### E15 · question 89

> Which medication is preferred for diabetic neuropathy in a patient who has a second-degree atrioventricular block?

Gold: **Gabapentin** · Model: **Duloxetine**

Gated repeats: right (lenient) in 0 of the other 4 runs. **Hard core:** wrong (strict) in all Standard / Tuple-RAG / gated runs of HU-LLM3 (MedCPT, HU), Qwen2.5 and GPT-5.2.

| Run | Answer | Correct |
|---|---|---|
| Standard k10 | Duloxetine | ✗ |
| Standard k16 | Pregabalin | ✗ |
| Tuple-RAG | Duloxetine | ✗ |
| Tuples only | Duloxetine | ✗ |
| Tuples only, gated | Duloxetine | ✗ |
| Oracle chunks | Pregabalin | ✗ |
| Oracle + tuples | Duloxetine | ✗ |
| Oracle + tuples, gated | Duloxetine | ✗ |
| Zero-shot (CoT) | Gabapentin | ✓ |
| GPT-5.2 Standard | Duloxetine | ✗ |
| GPT-5.2 gated | Duloxetine | ✗ |

- Category (retrieval/extraction/wrong condition/generation/evaluation error/undetermined): evaluation error
- Secondary category (optional): 
- Note: valid alternative: duloxetine first/second line + FDA-approved for DPN (#8571), only amitriptyline (QT) excluded, corpus doubtful on gabapentin

> [!note]- Model response
> REASONING: The patient has diabetic neuropathy and a second-degree atrioventricular (AV) block. Tricyclic antidepressants (TCAs) like amitriptyline are first-line treatments for diabetic neuropathy but are associated with cardiac toxicity and fatal abnormal heart rhythms, making them risky in patients with conduction defects. Beta-blockers are contraindicated in second-degree AV block. Among the remaining first-line options, serotonin-norepinephrine reuptake inhibitors (SNRIs) such as duloxetine and venlafaxine are recommended. Duloxetine is FDA-approved for diabetic peripheral neuropathy and does not carry the same cardiac conduction risks as TCAs or beta-blockers, making it the preferred choice in this context.
> 
> ANSWER: Duloxetine

> [!note]- Top-10 chunks (marked sentences with their neighbours)
> - rank 1 · Diabetic_neuropathy › Medications ★◆
>   · pregabalin is supported by low - quality evidence as more effective than placebo for reducing diabetic neuropathic pain but its effect is small.
>   ★ studies have reached differing conclusions about whether gabapentin relieves pain more effectively than placebo.
>   · available evidence is insufficient to determine if zonisamide or carbamazepine are effective for diabetic neuropathy.
>   · the most common side effects associated with aed use include sleepiness, dizziness, and nausea.
>   ◆ serotonin - norepinephrine reuptake inhibitors as above, the serotonin - norepinephrine reuptake inhibitors ( snris ) duloxetine and venlafaxine are recommended in multiple medical guidelines as first or second - line therapy for dpn.
>   ◆ a 2017 systematic review and meta - analysis of randomized controlled trials concluded there is moderate quality evidence that duloxetine and venlafaxine each provide a large benefit in reducing diabetic neuropathic pain.
>   · common side effects include dizziness, nausea, and sleepiness.
> - rank 2 · Amitriptyline › Medical uses ★◆
>   · it is recommended by a variety of guidelines as a first or second - line treatment.
>   ★ it is as effective for this indication as gabapentin or pregabalin but less well tolerated.
>   ◆ amitriptyline is as effective at relieving pain as duloxetine.
>   · combination treatment of amitriptyline and pregabalin offers additional pain relief for people whose pain is not adequately controlled with one medication and is usually safe.
> - rank 3 · Diabetic_neuropathy › Treatment ◆
>   · a systematic review concluded that " tricyclic antidepressants and traditional anticonvulsants are better for short term pain relief than newer generation anticonvulsants.
>   ◆ " a further analysis of previous studies showed that the agents carbamazepine, venlafaxine, duloxetine, and amitriptyline were more effective than placebo, but that comparative effectiveness between each agent is unclear.
>   ◆ the only three medications approved by the united states'food and drug administration for diabetic peripheral neuropathy ( dpn ) are the antidepressant duloxetine, the anticonvulsant pregabalin, and the long - acting opioid tapentadol er ( extended release ).
>   · before trying a systemic medication, some doctors recommend treating localized diabetic peripheral neuropathy with lidocaine patches.
> - rank 4 · Diabetic_neuropathy › Opioids 
> - rank 5 · Primidone › Adverse effects 
> - rank 6 · Diabetic_neuropathy › Summary 
> - rank 7 · Propranolol › Medical uses 
> - rank 8 · Beta_blocker › Contraindications 
> - rank 9 · Diabetic_neuropathy › Diagnosis 
> - rank 10 · Tuberculosis_management › Adverse effects 

> [!note]- Kept tuples (47 of 50)
> - #8572 · rank 1 : venlafaxine recommended as first or second line therapy for diabetic peripheral neuropathy (conditions: patients with diabetic peripheral neuropathy) · verdicts: patients with diabetic peripheral neuropathy → true
> - #8571 · rank 2 ◆: duloxetine recommended as first or second line therapy for diabetic peripheral neuropathy (conditions: patients with diabetic peripheral neuropathy) · verdicts: patients with diabetic peripheral neuropathy → true
> - #8573 · rank 3 : tricyclic antidepressants recommended as first or second line treatment for diabetic peripheral neuropathy (conditions: patients with diabetic peripheral neuropathy) · verdicts: patients with diabetic peripheral neuropathy → true
> - #8570 · rank 4 : pregabalin recommended as first line treatment for painful diabetic neuropathy (conditions: patients with painful diabetic neuropathy) · verdicts: patients with painful diabetic neuropathy → true
> - #6075 · rank 5 : propranolol contraindicated in cardiovascular and respiratory conditions (conditions: atrioventricular block (second-degree)) · verdicts: atrioventricular block (second-degree) → true
> - #2843 · rank 7 : nerve conduction tests not appropriate as routine test for diabetic peripheral neuropathy (conditions: history of diabetes; pain or numbness in a leg or foot) · verdicts: history of diabetes → true; pain or numbness in a leg or foot → null
> - #8574 · rank 9 : tricyclic antidepressants increases risk of cardiac toxicity (conditions: patients with diabetic peripheral neuropathy) · verdicts: patients with diabetic peripheral neuropathy → true
> - #8575 · rank 10 : tricyclic antidepressants increases risk of fatal abnormal heart rhythms (conditions: patients with diabetic peripheral neuropathy) · verdicts: patients with diabetic peripheral neuropathy → true
> - #2870 · rank 11 : multiple nerve decompressions treatable in diabetic peripheral neuropathy with superimposed nerve compression (conditions: diabetic peripheral neuropathy; superimposed nerve compression) · verdicts: diabetic peripheral neuropathy → true; superimposed nerve compression → null
> - #8576 · rank 13 : tricyclic antidepressants increases risk of complications (conditions: patients with diabetic peripheral neuropathy; higher doses) · verdicts: patients with diabetic peripheral neuropathy → true; higher doses → null
> - #2864 · rank 14 : activities placing excessive pressure on feet (walking long distances, running) contraindicated in management of diabetic neuropathy (conditions: diabetic neuropathy) · verdicts: diabetic neuropathy → true
> - #2872 · rank 15 : nerve decompression surgery for DPN associated with higher two-point discrimination (conditions: diabetic peripheral neuropathy) · verdicts: diabetic peripheral neuropathy → true
> - #2829 · rank 16 : orthostatic hypotension associated with diabetic autonomic neuropathy (conditions: patients with diabetes) · verdicts: patients with diabetes → true
> - #2830 · rank 17 : loss of respiratory sinus arrhythmia suggests diabetic autonomic neuropathy (conditions: patients with diabetes) · verdicts: patients with diabetes → true
> - #6068 · rank 18 : propranolol contraindicated in cardiovascular and respiratory conditions (conditions: heart block greater than first degree) · verdicts: heart block greater than first degree → true
> - #7266 · rank 19 : topiramate ineffective for diabetic neuropathy · verdicts: none
> - #2846 · rank 20 : Sudomotor function tests indicated for assessment of autonomic neuropathy (conditions: history of diabetes; pain or numbness in a leg or foot) · verdicts: history of diabetes → true; pain or numbness in a leg or foot → null
> - #2831 · rank 21 : gastroparesis associated with diabetic autonomic neuropathy (conditions: patients with diabetes) · verdicts: patients with diabetes → true
> - #8007 · rank 22 : abducens nerve (CN VI) neuropathy commonly affected in diabetic cranial neuropathy (conditions: patients with diabetic neuropathy) · verdicts: patients with diabetic neuropathy → true
> - #7418 · rank 23 : pyridoxine recommended for prevention of isoniazid-induced peripheral neuropathy (conditions: diabetes mellitus) · verdicts: diabetes mellitus → true
> - #2874 · rank 24 : lower extremity nerve decompression surgery associated with fewer falls (conditions: diabetic peripheral neuropathy) · verdicts: diabetic peripheral neuropathy → true
> - #8006 · rank 25 : oculomotor nerve (CN III) neuropathy most common type of cranial neuropathy (conditions: patients with diabetic neuropathy) · verdicts: patients with diabetic neuropathy → true
> - #2875 · rank 26 : nerve decompression surgery for DPN associated with fewer amputations (conditions: diabetic peripheral neuropathy) · verdicts: diabetic peripheral neuropathy → true
> - #1418 · rank 27 : betaxolol contraindicated in treatment (conditions: heart block greater than first degree) · verdicts: heart block greater than first degree → true
> - #2845 · rank 28 : Sudomotor function tests indicated for assessment of early signs of diabetic neuropathy (conditions: history of diabetes; pain or numbness in a leg or foot) · verdicts: history of diabetes → true; pain or numbness in a leg or foot → null
> - #2844 · rank 29 : Quantitative Sensory Testing (QST) indicated for assessment of early signs of diabetic neuropathy (conditions: history of diabetes; pain or numbness in a leg or foot) · verdicts: history of diabetes → true; pain or numbness in a leg or foot → null
> - #2842 · rank 30 : normal monofilament testing results reduces likelihood of large fiber diabetic peripheral neuropathy (conditions: history of diabetes; pain or numbness in a leg or foot) · verdicts: history of diabetes → true; pain or numbness in a leg or foot → null
> - #2873 · rank 31 : nerve decompression surgery for DPN associated with lower rate of ulcerations (conditions: diabetic peripheral neuropathy) · verdicts: diabetic peripheral neuropathy → true
> - #7423 · rank 32 : isoniazid requires discontinuation in tuberculosis treatment (conditions: peripheral neuropathy) · verdicts: peripheral neuropathy → true
> - #2867 · rank 33 : heat, therapeutic ultrasound, and hot wax useful for treating diabetic neuropathy (conditions: diabetic neuropathy) · verdicts: diabetic neuropathy → true
> - #2850 · rank 34 : enhanced glucose control delays onset of neuropathy (conditions: type 2 diabetes) · verdicts: type 2 diabetes → null
> - #2876 · rank 35 : intensive glycemic control reduces annual incidence of diabetic neuropathy (conditions: Type 1 diabetes) · verdicts: Type 1 diabetes → null
> - #8008 · rank 36 : trochlear nerve (CN IV) involvement unusual in diabetic cranial neuropathy (conditions: patients with diabetic neuropathy) · verdicts: patients with diabetic neuropathy → true
> - #2840 · rank 37 : abnormally decreased pressure sensation with a 5.07 Semmes-Weinstein monofilament suggests large fiber diabetic peripheral neuropathy (conditions: history of diabetes; pain or numbness in a leg or foot) · verdicts: history of diabetes → true; pain or numbness in a leg or foot → null
> - #3899 · rank 38 : labetalol contraindicated in hypertension treatment (conditions: greater-than-first-degree heart block) · verdicts: greater-than-first-degree heart block → true
> - #2871 · rank 39 : nerve decompression surgery for DPN associated with lower pain scores (conditions: diabetic peripheral neuropathy) · verdicts: diabetic peripheral neuropathy → true
> - #5642 · rank 40 : transcutaneous electrical nerve stimulation (TENS) may help with pain management (conditions: diabetic neuropathy) · verdicts: diabetic neuropathy → true
> - #2853 · rank 41 : healthy diet and exercise recommended for management of diabetic neuropathy (conditions: type 2 diabetes; diabetic neuropathy) · verdicts: type 2 diabetes → null; diabetic neuropathy → true
> - #2841 · rank 42 : normal vibration testing results reduces likelihood of large fiber diabetic peripheral neuropathy (conditions: history of diabetes; pain or numbness in a leg or foot) · verdicts: history of diabetes → true; pain or numbness in a leg or foot → null
> - #2839 · rank 43 : abnormally decreased vibration perception to a 128-Hz tuning fork suggests large fiber diabetic peripheral neuropathy (conditions: history of diabetes; pain or numbness in a leg or foot) · verdicts: history of diabetes → true; pain or numbness in a leg or foot → null
> - #2847 · rank 44 : enhanced glucose control prevents development of clinical neuropathy (conditions: type 1 diabetes) · verdicts: type 1 diabetes → null
> - #1403 · rank 45 : beta blockers associated with hypoglycemia unawareness (conditions: diabetic patients) · verdicts: diabetic patients → true
> - #5672 · rank 46 : pentazocine not recommended for new patients (conditions: new patients) · verdicts: new patients → null
> - #6044 · rank 47 : common beta blockers at usual doses increases risk of type 2 diabetes (conditions: patients) · verdicts: patients → true
> - #2849 · rank 48 : enhanced glucose control delays onset of neuropathy (conditions: type 1 diabetes) · verdicts: type 1 diabetes → null
> - #2855 · rank 49 : physical therapy reduces dependency on pain relieving drug therapies (conditions: diabetic neuropathy) · verdicts: diabetic neuropathy → true
> - #6065 · rank 50 : dual alpha and beta blockers more favorable than selective beta blockers (conditions: administration to block non-selective sympathomimetics) · verdicts: administration to block non-selective sympathomimetics → null

> [!note]- Dropped tuples (3 of 50)
> - #8009 · rank 6 : pupillary size control usually well-preserved in early diabetic third nerve palsy (conditions: patients with diabetic third nerve palsy) · verdicts: patients with diabetic third nerve palsy → false
> - #8010 · rank 8 : parasympathetic nerve fibers within CN III less susceptible to ischemic damage (conditions: patients with diabetic third nerve palsy) · verdicts: patients with diabetic third nerve palsy → false
> - #6076 · rank 12 : propranolol contraindicated in cardiovascular and respiratory conditions (conditions: atrioventricular block (third-degree)) · verdicts: atrioventricular block (third-degree) → false

> [!note]- Tuples in the whole store naming the gold answer, not retrieved (2)
> - #462 ★: gabapentin not recommended for treatment of alcohol withdrawal syndrome (conditions: severe alcohol withdrawal) · verdicts: severe alcohol withdrawal → not evaluated
> - #5713 ★: gabapentin used for chronic pain management (conditions: patients with chronic pain) · verdicts: patients with chronic pain → not evaluated

> [!note]- Gold-article passages naming the gold answer, with their tuples
> **doc_0149** · Amitriptyline › Medical uses
>   · It is recommended by a variety of guidelines as a first or second-line treatment.
>   ★ It is as effective for this indication as gabapentin or pregabalin but less well tolerated.
>   ◆ Amitriptyline is as effective at relieving pain as duloxetine.
>   · Combination treatment of amitriptyline and pregabalin offers additional pain relief for people whose pain is not adequately controlled with one medication and is usually safe.
>   Tuples from this passage:
>   - #496 : amitriptyline no better than placebo (conditions: treatment-resistant adolescent depression) · verdicts: treatment-resistant adolescent depression → null
>   - #497 : amitriptyline no better than placebo (conditions: cancer-related depression) · verdicts: cancer-related depression → null
>   - #498 : amitriptyline lacking evidence for effectiveness in depression treatment (conditions: Parkinson's disease) · verdicts: Parkinson's disease → null
>   - #499 : amitriptyline recommended for fibromyalgia treatment (conditions: fibromyalgia accompanied by depression) · verdicts: fibromyalgia accompanied by depression → null
>   - #500 : amitriptyline recommended as second line for fibromyalgia treatment (conditions: fibromyalgia) · verdicts: fibromyalgia → null
>   - #501 : amitriptyline recommended as second line for non-chemotherapy-induced neuropathic or mixed neuropathic pain treatment (conditions: cancer patients; failure of opioids) · verdicts: cancer patients → null; failure of opioids → null
>   - #502 : amitriptyline ineffective for HIV-associated neuropathy treatment (conditions: HIV-associated neuropathy) · verdicts: HIV-associated neuropathy → null
> **doc_2435** · Diabetic_neuropathy › Treatment › Medications
>   · Pregabalin is supported by low-quality evidence as more effective than placebo for reducing diabetic neuropathic pain but its effect is small.
>   ★ Studies have reached differing conclusions about whether gabapentin relieves pain more effectively than placebo.
>   · Available evidence is insufficient to determine if zonisamide or carbamazepine are effective for diabetic neuropathy.
>   · Serotonin-norepinephrine reuptake inhibitors
>   ◆ As above, the serotonin-norepinephrine reuptake inhibitors (SNRIs) duloxetine and venlafaxine are recommended in multiple medical guidelines as first or second-line therapy for DPN.
>   ◆ A 2017 systematic review and meta-analysis of randomized controlled trials concluded there is moderate quality evidence that  duloxetine and venlafaxine each provide a large benefit in reducing diabetic neuropathic pain.
>   · Common side effects include dizziness, nausea, and sleepiness.
>   Tuples from this passage:
>   - #8570 : pregabalin recommended as first line treatment for painful diabetic neuropathy (conditions: patients with painful diabetic neuropathy) · verdicts: patients with painful diabetic neuropathy → true
>   - #8571 ◆: duloxetine recommended as first or second line therapy for diabetic peripheral neuropathy (conditions: patients with diabetic peripheral neuropathy) · verdicts: patients with diabetic peripheral neuropathy → true
>   - #8572 : venlafaxine recommended as first or second line therapy for diabetic peripheral neuropathy (conditions: patients with diabetic peripheral neuropathy) · verdicts: patients with diabetic peripheral neuropathy → true
>   - #8573 : tricyclic antidepressants recommended as first or second line treatment for diabetic peripheral neuropathy (conditions: patients with diabetic peripheral neuropathy) · verdicts: patients with diabetic peripheral neuropathy → true
>   - #8574 : tricyclic antidepressants increases risk of cardiac toxicity (conditions: patients with diabetic peripheral neuropathy) · verdicts: patients with diabetic peripheral neuropathy → true
>   - #8575 : tricyclic antidepressants increases risk of fatal abnormal heart rhythms (conditions: patients with diabetic peripheral neuropathy) · verdicts: patients with diabetic peripheral neuropathy → true
>   - #8576 : tricyclic antidepressants increases risk of complications (conditions: patients with diabetic peripheral neuropathy; higher doses) · verdicts: patients with diabetic peripheral neuropathy → true; higher doses → null

### E16 · question 90

> Which anxiolytic is preferred for generalized anxiety disorder in a patient who has Myasthenia Gravis?

Gold: **Buspirone** · Model: **SSRIs**

Gated repeats: right (lenient) in 0 of the other 4 runs. **Hard core:** wrong (strict) in all Standard / Tuple-RAG / gated runs of HU-LLM3 (MedCPT, HU), Qwen2.5 and GPT-5.2.

| Run | Answer | Correct |
|---|---|---|
| Standard k10 | SSRIs | ✗ |
| Standard k16 | SSRI | ✗ |
| Tuple-RAG | SSRIs | ✗ |
| Tuples only | Quetiapine | ✗ |
| Tuples only, gated | Quetiapine | ✗ |
| Oracle chunks | Pregabalin | ✗ |
| Oracle + tuples | Sertraline | ✗ |
| Oracle + tuples, gated | Sertraline | ✗ |
| Zero-shot (CoT) | SSRIs | ✗ |
| GPT-5.2 Standard | Sertraline | ✗ |
| GPT-5.2 gated | Sertraline | ✗ |

- Category (retrieval/extraction/wrong condition/generation/evaluation error/undetermined): undetermined
- Secondary category (optional): 
- Note: not in corpus: buspirone only in Lithium > Interactions, SSRIs first-line in GAD article after BZD excluded for MG

> [!note]- Model response
> REASONING: The evidence explicitly states that benzodiazepines are contraindicated in patients with Myasthenia Gravis due to the risk of respiratory depression from their muscle relaxant properties. Additionally, specific benzodiazepines like lorazepam are noted to exacerbate Myasthenia Gravis symptoms. Since benzodiazepines are ruled out, the preferred anxiolytics for Generalized Anxiety Disorder (GAD) are antidepressants, specifically Selective Serotonin Reuptake Inhibitors (SSRIs), which are listed as first-line pharmacotherapy and do not carry the same contraindication for Myasthenia Gravis.
> 
> ANSWER: SSRIs

> [!note]- Top-10 chunks (marked sentences with their neighbours)
> - rank 1 · Benzodiazepine › Other indications 
> - rank 2 · Benzodiazepine › Contraindications 
> - rank 3 · Benzodiazepine › Panic disorder ◆
>   · however, there is disagreement among expert bodies regarding the long - term use of benzodiazepines for panic disorder.
>   ◆ the views range from those holding benzodiazepines are not effective long - term and should be reserved for treatment - resistant cases to those holding they are as effective in the long term as selective serotonin reuptake inhibitors ( ssris ).
>   · american psychiatric association ( apa ) guidelines, published in january 2009, note that, in general, benzodiazepines are well tolerated, and their use for the initial treatment for panic disorder is strongly supported by numerous controlled trials.
>   · apa states that there is insufficient evidence to recommend any of the established panic disorder treatments over another.
>   ◆ the choice of treatment between benzodiazepines, ssris, serotonin – norepinephrine reuptake inhibitors ( snris ), tricyclic antidepressants, and psychotherapy should be based on the patient's history, preference, and other individual characteristics.
>   ◆ selective serotonin reuptake inhibitors are likely to be the best choice of pharmacotherapy for many patients with panic disorder, but benzodiazepines are also often used, and some studies suggest that these medications are still used with greater frequency than the ssris.
>   · one advantage of benzodiazepines is that they alleviate anxiety symptoms much more quickly than antidepressants, and therefore may be preferred in patients for whom rapid symptom control is critical.
> - rank 4 · Benzodiazepine › Summary ◆
>   · by 1977, benzodiazepines were the most prescribed medications globally.
>   ◆ the introduction of selective serotonin reuptake inhibitors ( ssris ), among other factors, decreased rates of bzd prescription, but they remain frequently used worldwide.
>   · benzodiazepines are depressants that enhance the effect of the neurotransmitter gamma - aminobutyric acid ( gaba ) at the gabaa receptor, resulting in sedative, hypnotic ( sleep - inducing ), anxiolytic ( anti - anxiety ), anticonvulsant, and muscle relaxant properties.
> - rank 5 · Benzodiazepine › Generalized anxiety disorder 
> - rank 6 · Generalized_anxiety_disorder › Pharmacotherapy ◆
>   · fda - approved medications for treating gad fda - approved medications for treating gad include : non - fda approved medications while certain medications are not specifically fda approved for the treatment of gad, several medications have historically been used or studied for treating gad.
>   ◆ other medications that have been used or evaluated for treating gad include : ssris citalopram fluoxetine sertraline fluvoxamine benzodiazepines clonazepam lorazepam diazepam gaba analogs pregabalin tiagabine second - generation antipsychotics olanzapine ( modest benefit in ssri - resistant gad ; weight gain risk ) ziprasidone risperidone aripiprazole ( studied as an adjunctive measure in concert with other treatment ) quetiapine ( atypical antipsychotic studied as an adjunctive measure in adults and geriatric patients ) antihistamines hydroxyzine ( h1 receptor antagonist ) mirtazapine ( atypical antidepressant having 5 - ht2a and 5 - ht2c receptor affinity ) tricyclic antidepressants amitriptyline clomipramine doxepin imipramine trimipramine desipramine nortriptyline protriptyline opipramol ( atypical tca ) trazodone monoamine oxidase inhibitors ( maois ) tranylcypromine phenelzine selective serotonin reuptake inhibitors pharmaceutical treatments for gad include selective serotonin reuptake inhibitors ( ssris ).
>   ◆ ssris increase serotonin levels through inhibition of serotonin reuptake receptors.
>   ◆ fda approved ssris used for this purpose include escitalopram and paroxetine.
>   ◆ however, guidelines suggest using sertraline first due to its cost - effectiveness compared to other ssris used for generalized anxiety disorder and a lower risk of withdrawal compared to snris.
>   · if sertraline is found to be ineffective, then it is recommended to try another ssri or snri.
>   · sexual side effects, weight gain, and higher risk of withdrawal are more common in paroxetine than in escitalopram and sertraline.
>   ◆ in older populations or those taking concomitant medications that increase risk of bleeding, ssris may further increase the risk of bleeding.
>   · overdose of an ssri or concomitant use with another agent that causes increased levels of serotonin can result in serotonin syndrome, which can be life - threatening.
> - rank 7 · Generalized_anxiety_disorder › Serotonin norepinephrine reuptake inhibitors ◆
>   · fda approved snris used for this purpose include duloxetine ( cymbalta ) and venlafaxine ( effexor ).
>   ◆ while snris have similar efficacy as ssris, many psychiatrists prefer to use ssris first in the treatment of generalized anxiety disorder.
>   ◆ the slightly higher preference for ssris over snris as a first choice for treatment of anxiety disorders may have been influenced by the observation of poorer tolerability of the snris in comparison to ssris in systematic reviews of studies of depressed patients.
>   · side effects common to both snris include anxiety, restlessness, nausea, weight loss, insomnia, dizziness, drowsiness, sweating, dry mouth, sexual dysfunction, and weakness.
>   ◆ in comparison to ssris, the snris have a higher prevalence of the side effects of insomnia, dry mouth, nausea, and high blood pressure.
>   · both snris have the potential for discontinuation syndrome after abrupt cessation, which can precipitate symptoms including motor disturbances and anxiety and may require tapering.
>   · like other serotonergic agents, snris have the potential to cause serotonin syndrome, a potentially fatal systemic response to serotonergic excess that causes symptoms including agitation, restlessness, confusion, tachycardia, hypertension, mydriasis, ataxia, myoclonus, muscle rigidity, diaphoresis, diarrhea, headache, shivering, goose bumps, high fever, seizures, arrhythmia and unconsciousness.
>   ◆ snris like ssris carry a black box warning for suicidal ideation, but it is generally considered that the risk of suicide in untreated depression is far higher than the risk of suicide when depression is properly treated.
> - rank 8 · Benzodiazepine › Medical uses 
> - rank 9 · Generalized_anxiety_disorder › Treatment ◆
>   · antidepressants ( e.
>   ◆ g., ssris, snris ) have become a mainstay in treating gad in adults.
>   · first - line medications from any drug category often include those that have been approved by the us food and drug administration ( fda ) or other similar regulatory body such as the ema or tga for treating gad because these drugs have been shown to be safe and effective.
> - rank 10 · Benzodiazepine › Insomnia 

> [!note]- Kept tuples (50 of 50)
> - #1259 · rank 1 : benzodiazepines contraindicated in clinical use (conditions: myasthenia gravis) · verdicts: myasthenia gravis → true
> - #1290 · rank 2 : temazepam preferred for sedation/anxiety treatment (conditions: elderly) · verdicts: elderly → null
> - #1289 · rank 3 : oxazepam preferred for sedation/anxiety treatment (conditions: elderly) · verdicts: elderly → null
> - #3183 · rank 4 : benzodiazepine withdrawal associated with tremor (conditions: patients with Generalized anxiety disorder (GAD)) · verdicts: patients with Generalized anxiety disorder (GAD) → true
> - #1292 · rank 5 : triazolam not recommended for sedation/anxiety treatment (conditions: elderly) · verdicts: elderly → null
> - #1293 · rank 6 : long-acting benzodiazepines not recommended for sedation/anxiety treatment (conditions: elderly) · verdicts: elderly → null
> - #1291 · rank 7 : alprazolam not recommended for sedation/anxiety treatment (conditions: elderly) · verdicts: elderly → null
> - #1220 · rank 8 : benzodiazepines recommended as second line for generalized anxiety disorder (conditions: generalized anxiety disorder; treatment with two different antidepressants unsuccessful) · verdicts: generalized anxiety disorder → true; treatment with two different antidepressants unsuccessful → null
> - #1243 · rank 9 : benzodiazepines recommended for relief of anxiety before surgery (conditions: patients with dental phobia; very anxious patients undergoing ophthalmic procedures) · verdicts: patients with dental phobia → null; very anxious patients undergoing ophthalmic procedures → null
> - #1242 · rank 10 : benzodiazepines indicated for management of breathlessness (conditions: advanced diseases; failure of other treatments to control symptoms) · verdicts: advanced diseases → null; failure of other treatments to control symptoms → null
> - #1214 · rank 11 : benzodiazepines preferred over antidepressants (conditions: panic disorder; need for rapid symptom control) · verdicts: panic disorder → null; need for rapid symptom control → null
> - #1219 · rank 12 : benzodiazepines recommended against long-term management of generalized anxiety disorder (conditions: generalized anxiety disorder) · verdicts: generalized anxiety disorder → true
> - #1262 · rank 13 : benzodiazepines contraindicated in clinical use (conditions: COPD) · verdicts: COPD → null
> - #8402 · rank 14 : nonbenzodiazepines contraindicated in benzodiazepine withdrawal (conditions: patients undergoing benzodiazepine withdrawal) · verdicts: patients undergoing benzodiazepine withdrawal → null
> - #6437 · rank 15 : ramelteon contraindicated with fluvoxamine (conditions: patients taking fluvoxamine) · verdicts: patients taking fluvoxamine → null
> - #5008 · rank 16 : olanzapine safe to use in myasthenia gravis (conditions: patients with myasthenia gravis) · verdicts: patients with myasthenia gravis → true
> - #4058 · rank 17 : lorazepam recommended against anxiety or insomnia treatment (conditions: ataxia) · verdicts: ataxia → null
> - #1199 · rank 18 : long-acting benzodiazepines recommended for treatment of anxiety · verdicts: none
> - #3181 · rank 19 : benzodiazepine withdrawal associated with anxiety (conditions: patients with Generalized anxiety disorder (GAD)) · verdicts: patients with Generalized anxiety disorder (GAD) → true
> - #1253 · rank 20 : benzodiazepines require special precaution in clinical use (conditions: elderly) · verdicts: elderly → null
> - #8401 · rank 21 : chlordiazepoxide recommended as alternative for management of benzodiazepine withdrawal (conditions: physically dependent patients) · verdicts: physically dependent patients → null
> - #1288 · rank 22 : benzodiazepines recommended against routine use (conditions: elderly) · verdicts: elderly → null
> - #3178 · rank 23 : benzodiazepines increases risk of dependence and tolerance (conditions: patients with Generalized anxiety disorder (GAD)) · verdicts: patients with Generalized anxiety disorder (GAD) → true
> - #8400 · rank 24 : transfer to equivalent dose of diazepam recommended for management of benzodiazepine withdrawal (conditions: physically dependent patients) · verdicts: physically dependent patients → null
> - #1222 · rank 25 : benzodiazepines may lose anxiolytic efficacy anxiety symptoms (conditions: generalized anxiety disorder; treatment duration > 4-6 weeks) · verdicts: generalized anxiety disorder → true; treatment duration > 4-6 weeks → null
> - #1225 · rank 26 : lowest effective dose recommended for benzodiazepine treatment for insomnia (conditions: general patient population) · verdicts: general patient population → null
> - #1261 · rank 27 : benzodiazepines contraindicated in clinical use (conditions: bronchitis) · verdicts: bronchitis → null
> - #4042 · rank 28 : lorazepam recommended against long-term management of anxiety (conditions: use duration > 4 weeks) · verdicts: use duration > 4 weeks → null
> - #5010 · rank 29 : quetiapine safe to use in myasthenia gravis (conditions: patients with myasthenia gravis) · verdicts: patients with myasthenia gravis → true
> - #4443 · rank 30 : psychotherapy preferred over medication (conditions: patients under 18 years) · verdicts: patients under 18 years → null
> - #8407 · rank 31 : olanzapine recommended against benzodiazepine withdrawal (conditions: patients undergoing benzodiazepine withdrawal) · verdicts: patients undergoing benzodiazepine withdrawal → null
> - #4061 · rank 32 : lorazepam exacerbates myasthenia gravis symptoms (conditions: myasthenia gravis) · verdicts: myasthenia gravis → true
> - #8405 · rank 33 : antipsychotics recommended against benzodiazepine withdrawal (conditions: patients undergoing benzodiazepine withdrawal) · verdicts: patients undergoing benzodiazepine withdrawal → null
> - #5006 · rank 34 : thioridazine safe to use in myasthenia gravis (conditions: patients with myasthenia gravis) · verdicts: patients with myasthenia gravis → true
> - #1260 · rank 35 : benzodiazepines contraindicated in clinical use (conditions: sleep apnea) · verdicts: sleep apnea → null
> - #4057 · rank 36 : lorazepam contraindicated in anxiety or insomnia treatment (conditions: hypersensitivity to lorazepam; hypersensitivity to benzodiazepines) · verdicts: hypersensitivity to lorazepam → null; hypersensitivity to benzodiazepines → null
> - #4105 · rank 37 : gradual dose reduction regimen recommended for discontinuation of benzodiazepine treatment (conditions: patients on benzodiazepine treatment) · verdicts: patients on benzodiazepine treatment → null
> - #5673 · rank 38 : dextromoramide not recommended for new patients (conditions: new patients) · verdicts: new patients → null
> - #5004 · rank 39 : chlorpromazine safe to use in myasthenia gravis (conditions: patients with myasthenia gravis) · verdicts: patients with myasthenia gravis → true
> - #5672 · rank 40 : pentazocine not recommended for new patients (conditions: new patients) · verdicts: new patients → null
> - #1257 · rank 41 : benzodiazepines require special precaution in clinical use (conditions: drug dependence) · verdicts: drug dependence → null
> - #1258 · rank 42 : benzodiazepines require special precaution in clinical use (conditions: comorbid psychiatric disorders) · verdicts: comorbid psychiatric disorders → null
> - #8392 · rank 43 : gradual benzodiazepine tapering recommended for management of benzodiazepine withdrawal (conditions: patients dependent on benzodiazepines) · verdicts: patients dependent on benzodiazepines → null
> - #3182 · rank 44 : benzodiazepine withdrawal associated with sweating (conditions: patients with Generalized anxiety disorder (GAD)) · verdicts: patients with Generalized anxiety disorder (GAD) → true
> - #4099 · rank 45 : benzodiazepine dose increase may be necessary for maintaining therapeutic effects (conditions: regular treatment duration >4 to 6 months) · verdicts: regular treatment duration >4 to 6 months → null
> - #2678 · rank 46 : anxiolytic medication may help manage anxiety or mood disorders in Crohn's disease (conditions: patients with Crohn's disease) · verdicts: patients with Crohn's disease → null
> - #1268 · rank 47 : benzodiazepines should be avoided in clinical use (conditions: history of non-medical use of barbiturates) · verdicts: history of non-medical use of barbiturates → null
> - #1215 · rank 48 : benzodiazepines contraindicated in treatment of panic disorder (conditions: panic disorder; depressive symptoms) · verdicts: panic disorder → null; depressive symptoms → null
> - #8408 · rank 49 : low potency phenothiazines (e.g., chlorpromazine) recommended against benzodiazepine withdrawal (conditions: patients undergoing benzodiazepine withdrawal) · verdicts: patients undergoing benzodiazepine withdrawal → null
> - #1221 · rank 50 : benzodiazepines less effective than antidepressants (conditions: generalized anxiety disorder; symptom: ruminative worry) · verdicts: generalized anxiety disorder → true; symptom: ruminative worry → null

> [!note]- Dropped tuples (0 of 50)
> none

> [!note]- Tuples in the whole store naming the gold answer, not retrieved (0)
> none

> [!note]- Gold-article passages naming the gold answer, with their tuples
> none

### E17 · question 92

> Which medication is used as second-line therapy for essential tremor in patients who cannot tolerate propranolol?

Gold: **Primidone** · Model: **Topiramate**

Gated repeats: right (lenient) in 0 of the other 4 runs.

| Run | Answer | Correct |
|---|---|---|
| Standard k10 | Primidone | ✓ |
| Standard k16 | Topiramate | ✗ |
| Tuple-RAG | Topiramate | ✗ |
| Tuples only | Topiramate | ✗ |
| Tuples only, gated | Topiramate | ✗ |
| Oracle chunks | Topiramate | ✗ |
| Oracle + tuples | Topiramate | ✗ |
| Oracle + tuples, gated | Topiramate | ✗ |
| Zero-shot (CoT) | Primidone | ✓ |
| GPT-5.2 Standard | Topiramate | ✗ |
| GPT-5.2 gated | Topiramate | ✗ |

- Category (retrieval/extraction/wrong condition/generation/evaluation error/undetermined): evaluation error
- Secondary category (optional): 
- Note: question ambiguous: corpus labels topiramate second-line for intolerance (#8671); primidone = other first-line agent, more effective

> [!note]- Model response
> REASONING: The evidence explicitly identifies topiramate as a second-line therapy for essential tremor when first-line treatments fail or when there is medication intolerance to first-line agents like propranolol. While other beta-blockers (atenolol, pindolol, etc.) are mentioned as alternatives for those with contraindications to propranolol, the text specifically labels topiramate as the second-line option in the context of intolerance or failure of first-line therapy.
> 
> ANSWER: Topiramate

> [!note]- Top-10 chunks (marked sentences with their neighbours)
> - rank 1 · Essential_tremor › Treatment ★
>   · pharmacological treatments currently, the available pharmacological therapy options for et are beta - adrenergic blockers, anticonvulsants, benzodiazepines / gabaergic agents, calcium channel blockers, and atypical neuroleptic agents.
>   ★ the two most effective medications which had been approved by the fda as first line agents for the treatment of et are propranolol and primidone.
> - rank 2 · Essential_tremor › Pharmacological treatments ★◆
>   · in patients that have contraindicated comorbidities to propranolol, other beta - blockers such as atenolol, pindolol, sotalol, and nadolol have shown some potential efficacy, but they are not very well studied and have limited evidence in their efficacy on the treatment of et.
>   ★ anticonvulsants primidone is another first line agent recommended in the treatment of et.
>   ★ primidone is an anticonvulsant which metabolized into phenobarbital and phenylethylmalonamide.
>   · this medication has shown the same beneficial effects in reducing tremors as propranolol and is recommended for use based on guidelines from the american academy of neurology and the mds task force on tremor.
>   ★ the initial dose of primidone is recommended at 25 mg per day and should be increased up to the maximum dose of 250 mg per day.
>   ★ this strategy was recommended to help avoid the possible side effects of nausea, vomiting, and excessive sedation of primidone.
>   ★ primidone is the preferred medication for the treatment of et in the geriatric population compared to propranolol.
>   ★ in addition, combination therapy of both propranolol and primidone is recommended for people who do not show benefits from either propranolol or primidone as monotherapy.
>   ◆ topiramate is an antiepileptic medication which had been studied to assess the efficacy and safety in the treatment of et.
>   · overall, it is considered a second - line therapy alone or in combination with other medications when first - line treatments fail to show improvement or medication intolerance.
>   ◆ topiramate has been shown effective in reducing limb tremors at the maximum dose of 200 mg, however, there was a higher risk for the development of adverse effects including weight loss, anorexia, cognitive impairment, and kidney stones.
> - rank 3 · Primidone › Medical uses ★◆
>   · epilepsy it is licensed for generalized tonic - clonic and complex partial seizures in the united kingdom.
>   ★ in the united states, primidone is approved for adjunctive ( in combination with other drugs ) and monotherapy ( by itself ) use in generalized tonic - clonic seizures, simple partial seizures, complex partial seizures, and myoclonic seizures.
>   · in juvenile myoclonic epilepsy, it is a second - line therapy, reserved for when the valproates or lamotrigine do not work and when the other second - line therapy, acetazolamide, does not work.
>   · the usual dose for seizure disorder is titrated from 100 – 125 mg / day up to a maintenance dose of 750 - 1, 500 mg / day ( maximum daily dosage is 2 g ).
>   ★ open - label case series have suggested that primidone is effective in the treatment of epilepsy.
>   ★ primidone has been compared to phenytoin, phenobarbital, mephobarbital, ethotoin, metharbital, and mephenytoin.
>   ★ in adult comparison trials, primidone has been found to be just as effective.
>   ★ essential tremor primidone is not indicated for essential tremor but is often used as a first - line therapy for essential tremor, as is propranolol.
>   · in tremor amplitude reduction, it is just as effective as propranolol, reducing it by 50 %.
>   · the usual dose range is 120 to 250 mg / day in two divided doses or as one single dose.
>   ★◆ primidone is not the only anticonvulsant used for essential tremor ; the others include topiramate and gabapentin.
>   · other pharmacological agents include alprazolam, clonazepam, atenolol, sotalol, nadolol, clozapine, nimodipine, and botulinum toxin a.
>   ★ many of these drugs were less effective than primidone.
>   ★ only propranolol has been compared to primidone in a clinical trial.
> - rank 4 · Propranolol › Medical uses 
> - rank 5 · Essential_tremor › Summary 
> - rank 6 · Essential_tremor › Pharmacological treatments ◆
>   · some systematic reviews of medications for the treatment of et have been conducted.
>   ◆ a 2017 review of topiramate found limited data and low - quality evidence to support its efficacy and the occurrence of treatment - limiting adverse effects, a 2017 review of zonisamide found insufficient information to assess efficacy and safety, and a 2016 review of pregabalin determined the effects to be uncertain due to the low quality of evidence.
>   · botulinum toxin ( bont ) botulinum toxin is a neurotoxin produced by a gram - positive, rod - shaped bacteria called clostridium botulinum.
> - rank 7 · Essential_tremor › Diagnosis 
> - rank 8 · Essential_tremor › Treatment approaches 
> - rank 9 · Essential_tremor › Research 
> - rank 10 · Essential_tremor › Electrical Stimulation of Peripheral Limbs 

> [!note]- Kept tuples (49 of 50)
> - #8671 · rank 1 ◆: topiramate second line therapy for essential tremor (conditions: failure of first-line treatments; medication intolerance to first-line treatments) · verdicts: failure of first-line treatments → null; medication intolerance to first-line treatments → true
> - #8670 · rank 2 ★: combination of propranolol and primidone recommended for essential tremor (conditions: no benefit from propranolol monotherapy; no benefit from primidone monotherapy) · verdicts: no benefit from propranolol monotherapy → null; no benefit from primidone monotherapy → null
> - #3163 · rank 3 : pharmacological therapy recommended for essential tremor (conditions: persistent tremors; tremors impact daily functions; tremors impact social interactions) · verdicts: persistent tremors → null; tremors impact daily functions → null; tremors impact social interactions → null
> - #8665 · rank 5 : alcohol recommended against treatment of essential tremor (conditions: essential tremor) · verdicts: essential tremor → true
> - #8666 · rank 6 : propranolol most effective for limb tremors (conditions: essential tremor) · verdicts: essential tremor → true
> - #6046 · rank 7 : propranolol indicated for essential tremor · verdicts: none
> - #6002 · rank 8 ★: primidone equally effective as propranolol (conditions: essential tremor) · verdicts: essential tremor → true
> - #8659 · rank 9 : discontinuation of triggering medications (antidepressants, anti-epileptics, beta-agonists) or substances (caffeine) recommended for improvement of essential tremor symptoms (conditions: essential tremor) · verdicts: essential tremor → true
> - #3162 · rank 10 : pharmacological treatment not recommended for essential tremor (conditions: mild tremors; tremors do not interfere with daily activities; tremors do not interfere with psychological well-being) · verdicts: mild tremors → null; tremors do not interfere with daily activities → null; tremors do not interfere with psychological well-being → null
> - #8661 · rank 11 : occupational therapy recommended for management of everyday tasks in essential tremor (conditions: essential tremor) · verdicts: essential tremor → true
> - #8667 · rank 12 : propranolol ineffective for head tremors (conditions: essential tremor) · verdicts: essential tremor → true
> - #3171 · rank 13 : ulixacaltamide significantly improves activities of daily living (conditions: patients with essential tremor) · verdicts: patients with essential tremor → true
> - #8664 · rank 14 : Focused Ultrasound approved for coverage essential tremor treatment (conditions: essential tremor; Medicare insurance) · verdicts: essential tremor → true; Medicare insurance → null
> - #8678 · rank 15 : MRI-guided high-intensity focused ultrasound contraindicated in essential tremor treatment (conditions: allergy to MR contrast agents) · verdicts: allergy to MR contrast agents → null
> - #8668 · rank 16 : atenolol, pindolol, sotalol, or nadolol alternative treatment for essential tremor (conditions: contraindication to propranolol) · verdicts: contraindication to propranolol → null
> - #1384 · rank 17 : propranolol indicated for tremor (conditions: tremor) · verdicts: tremor → true
> - #8674 · rank 18 : MRI-guided high-intensity focused ultrasound indicated for essential tremor (conditions: medication refractory) · verdicts: medication refractory → null
> - #8672 · rank 19 ◆: topiramate effective for limb tremors (conditions: essential tremor; dose of 200 mg) · verdicts: essential tremor → true; dose of 200 mg → null
> - #8687 · rank 20 : MRI-guided high-intensity focused ultrasound contraindicated in essential tremor treatment (conditions: ethanol or substance abuse) · verdicts: ethanol or substance abuse → null
> - #8669 · rank 21 ★: primidone preferred over propranolol (conditions: geriatric population; essential tremor) · verdicts: geriatric population → null; essential tremor → true
> - #3165 · rank 22 : essential tremor can be disabling (conditions: severe cases) · verdicts: severe cases → null
> - #8684 · rank 23 : MRI-guided high-intensity focused ultrasound contraindicated in essential tremor treatment (conditions: on dialysis) · verdicts: on dialysis → null
> - #8681 · rank 24 : MRI-guided high-intensity focused ultrasound contraindicated in essential tremor treatment (conditions: hemorrhage) · verdicts: hemorrhage → null
> - #8677 · rank 25 : MRI-guided high-intensity focused ultrasound contraindicated in essential tremor treatment (conditions: non-MRI compatible implanted metallic devices) · verdicts: non-MRI compatible implanted metallic devices → null
> - #1369 · rank 26 : beta blockers first line therapy for akathisia (conditions: patients with akathisia) · verdicts: patients with akathisia → null
> - #8686 · rank 27 : MRI-guided high-intensity focused ultrasound contraindicated in essential tremor treatment (conditions: severe hypertension) · verdicts: severe hypertension → null
> - #8676 · rank 28 : MRI-guided high-intensity focused ultrasound contraindicated in essential tremor treatment (conditions: pregnant women) · verdicts: pregnant women → null
> - #8685 · rank 29 : MRI-guided high-intensity focused ultrasound contraindicated in essential tremor treatment (conditions: heart conditions) · verdicts: heart conditions → null
> - #8680 · rank 30 : MRI-guided high-intensity focused ultrasound contraindicated in essential tremor treatment (conditions: abnormal bleeding) · verdicts: abnormal bleeding → null
> - #3170 · rank 31 : caprylic acid reduces peripheral tremor (conditions: patients with essential tremor) · verdicts: patients with essential tremor → true
> - #8682 · rank 32 : MRI-guided high-intensity focused ultrasound contraindicated in essential tremor treatment (conditions: blood clotting disorders) · verdicts: blood clotting disorders → null
> - #3158 · rank 33 : Essential tremor (ET) associated with resting tremor (conditions: patients with ET plus classification) · verdicts: patients with ET plus classification → null
> - #3169 · rank 34 : caprylic acid reduces central tremor (conditions: patients with essential tremor) · verdicts: patients with essential tremor → true
> - #3168 · rank 35 : caprylic acid doses (8 mg/kg to 128 mg/kg) safe with mild side effects essential tremor treatment (conditions: patients with essential tremor) · verdicts: patients with essential tremor → true
> - #3157 · rank 36 : Essential tremor (ET) associated with dystonia (conditions: patients with ET plus classification) · verdicts: patients with ET plus classification → null
> - #8679 · rank 37 : MRI-guided high-intensity focused ultrasound contraindicated in essential tremor treatment (conditions: cerebrovascular disease) · verdicts: cerebrovascular disease → null
> - #3161 · rank 38 : Essential tremor (ET) associated with migraine disorders (conditions: patients with migraine disorders) · verdicts: patients with migraine disorders → null
> - #8688 · rank 39 : deep brain stimulation (DBS) improves tremor symptoms (conditions: essential tremor) · verdicts: essential tremor → true
> - #8662 · rank 40 : speech therapy recommended for management of vocal changes associated with essential tremor (conditions: essential tremor; vocal tremor) · verdicts: essential tremor → true; vocal tremor → null
> - #3156 · rank 41 : Essential tremor (ET) associated with ataxia (conditions: patients with ET plus classification) · verdicts: patients with ET plus classification → null
> - #8683 · rank 42 : MRI-guided high-intensity focused ultrasound contraindicated in essential tremor treatment (conditions: advanced kidney disease) · verdicts: advanced kidney disease → null
> - #3154 · rank 43 : alcohol reduces essential tremor severity (conditions: essential tremor with impacted GABA pathway) · verdicts: essential tremor with impacted GABA pathway → null
> - #8660 · rank 44 : adequate sleep and relaxation techniques recommended for improvement and reduction of essential tremor symptoms (conditions: essential tremor; increase in tremors following physical activities) · verdicts: essential tremor → true; increase in tremors following physical activities → null
> - #3159 · rank 45 : Essential tremor (ET) associated with Parkinson's disease (conditions: patients with ET-PD classification) · verdicts: patients with ET-PD classification → null
> - #3153 · rank 46 : essential tremor associated with younger age of presentation (conditions: familial cases) · verdicts: familial cases → null
> - #3164 · rank 47 : essential tremor associated with difficulty performing routine activities of daily living (conditions: severe tremor) · verdicts: severe tremor → null
> - #3183 · rank 48 : benzodiazepine withdrawal associated with tremor (conditions: patients with Generalized anxiety disorder (GAD)) · verdicts: patients with Generalized anxiety disorder (GAD) → null
> - #3152 · rank 49 : essential tremor associated with faster disease progression (conditions: older age of onset) · verdicts: older age of onset → null
> - #8675 · rank 50 : MRI-guided high-intensity focused ultrasound reduces tremor manifestation (conditions: essential tremor) · verdicts: essential tremor → true

> [!note]- Dropped tuples (1 of 50)
> - #6001 · rank 4 ★: primidone recommended for essential tremor (conditions: initial treatment) · verdicts: initial treatment → false

> [!note]- Tuples in the whole store naming the gold answer, not retrieved (85)
> - #109 ★: primidone increases risk of liver toxicity in paracetamol overdose (conditions: patients taking cytochrome inducers) · verdicts: patients taking cytochrome inducers → not evaluated
> - #5993 ★: primidone contraindicated in pregnancy (conditions: pregnant women) · verdicts: pregnant women → null
> - #5994 ★: primidone indicated for generalized tonic-clonic seizures (conditions: United Kingdom) · verdicts: United Kingdom → null
> - #5995 ★: primidone indicated for complex partial seizures (conditions: United Kingdom) · verdicts: United Kingdom → null
> - #5996 ★: primidone indicated for generalized tonic-clonic seizures (conditions: United States) · verdicts: United States → null
> - #5997 ★: primidone indicated for simple partial seizures (conditions: United States) · verdicts: United States → null
> - #5998 ★: primidone indicated for complex partial seizures (conditions: United States) · verdicts: United States → null
> - #5999 ★: primidone indicated for myoclonic seizures (conditions: United States) · verdicts: United States → null
> - #6000 ★: primidone second line therapy for juvenile myoclonic epilepsy (conditions: failure of valproates; failure of lamotrigine; failure of acetazolamide) · verdicts: failure of valproates → null; failure of lamotrigine → null; failure of acetazolamide → null
> - #6003 ★: primidone equally effective as phenytoin (conditions: adults) · verdicts: adults → null
> - #6004 ★: primidone equally effective as phenobarbital (conditions: adults) · verdicts: adults → null
> - #6005 ★: primidone equally effective as mephobarbital (conditions: adults) · verdicts: adults → null
> - #6006 ★: primidone equally effective as ethotoin (conditions: adults) · verdicts: adults → null
> - #6007 ★: primidone equally effective as metharbital (conditions: adults) · verdicts: adults → null
> - #6008 ★: primidone equally effective as mephenytoin (conditions: adults) · verdicts: adults → null
> - #6009 ★: primidone improves aggression (conditions: treatment-resistant psychosis; abnormal EEG readings; poor response to antipsychotics) · verdicts: treatment-resistant psychosis → null; abnormal EEG readings → null; poor response to antipsychotics → null
> - #6010 ★: primidone improves EEG readings (conditions: treatment-resistant psychosis; abnormal EEG readings; poor response to antipsychotics) · verdicts: treatment-resistant psychosis → null; abnormal EEG readings → null; poor response to antipsychotics → null
> - #6011 ★: primidone associated with permanent positive response (conditions: treatment-resistant depression) · verdicts: treatment-resistant depression → null
> - #6012 ★: primidone associated with permanent positive response (conditions: treatment-resistant bipolar disorder) · verdicts: treatment-resistant bipolar disorder → null
> - #6013 ★: primidone associated with elevated serum homocysteine levels (conditions: low folate levels) · verdicts: low folate levels → null
> - #6014 ★: primidone exacerbates hepatic porphyria (conditions: hepatic porphyria) · verdicts: hepatic porphyria → null
> - #6015 ★: primidone increases risk of bone diseases (osteoporosis, osteopenia, osteomalacia, fractures) (conditions: postmenopausal women) · verdicts: postmenopausal women → null
> - #6016 ★: primidone increases risk of bone diseases (osteoporosis, osteopenia, osteomalacia, fractures) (conditions: older men) · verdicts: older men → null
> - #6017 ★: primidone increases risk of bone diseases (osteoporosis, osteopenia, osteomalacia, fractures) (conditions: institutionalized people) · verdicts: institutionalized people → null
> - #6018 ★: primidone increases risk of rickets (conditions: children) · verdicts: children → null
> - #6019 ★: primidone increases risk of bone demineralization (conditions: age 25-44 years) · verdicts: age 25-44 years → null
> - #6020 ★: primidone increases risk of fractures (conditions: postmenopausal women) · verdicts: postmenopausal women → null
> - #6021 ★: primidone increases risk of fractures (conditions: enzyme-inducing anticonvulsant use) · verdicts: enzyme-inducing anticonvulsant use → null
> - #6022 ★: primidone increases risk of megaloblastic anemia (conditions: monotonous diet devoid of fruits and vegetables) · verdicts: monotonous diet devoid of fruits and vegetables → null
> - #6023 ★: primidone increases risk of neural tube defects (conditions: pregnant women) · verdicts: pregnant women → null
> - #6024 ★: primidone increases risk of cardiovascular defects (conditions: pregnant women) · verdicts: pregnant women → null
> - #6025 ★: primidone increases risk of cleft lip without cleft palate (conditions: pregnant women) · verdicts: pregnant women → null
> - #6026 ★: primidone causes coagulation defect resembling vitamin K deficiency (conditions: newborns of mothers taking primidone) · verdicts: newborns of mothers taking primidone → null
> - #6027 ★: primidone causes sedation in the newborn (conditions: newborns of mothers taking primidone) · verdicts: newborns of mothers taking primidone → null
> - #6028 ★: primidone causes withdrawal within the first few days of life (conditions: newborns of mothers taking primidone) · verdicts: newborns of mothers taking primidone → null
> - #6029 ★: primidone associated with depression (conditions: epilepsy patients) · verdicts: epilepsy patients → null
> - #6030 ★: primidone causes hyperactivity (conditions: children; low serum levels) · verdicts: children → null; low serum levels → null
> - #6031 ★: primidone causes impotence (conditions: men) · verdicts: men → null
> - #6032 ★: primidone metabolism rate inversely related to age (conditions: patients) · verdicts: patients → true
> - #6033 ★: renal clearance of primidone decreased in elderly patients (conditions: age 70-81 years) · verdicts: age 70-81 years → null
> - #6037 ★: Primidone more effective in idiopathic generalized epilepsy (conditions: patients with idiopathic generalized epilepsy) · verdicts: patients with idiopathic generalized epilepsy → null
> - #6038 ★: Primidone less effective in epilepsy with a known cause (conditions: patients with epilepsy with a known cause) · verdicts: patients with epilepsy with a known cause → null
> - #6039 ★: Primidone beneficial for psychomotor epilepsy (conditions: patients with psychomotor epilepsy; treatment-resistant) · verdicts: patients with psychomotor epilepsy → null; treatment-resistant → null
> - #8048 ★: primidone potentiates effects of primidone (conditions: concurrent use of monoamine oxidase inhibitors (MAOIs)) · verdicts: concurrent use of monoamine oxidase inhibitors (MAOIs) → null
> - #8049 ★: primidone alters seizure patterns seizure patterns (conditions: concurrent use of monoamine oxidase inhibitors (MAOIs)) · verdicts: concurrent use of monoamine oxidase inhibitors (MAOIs) → null
> - #8050 ★: primidone potentiates effects of primidone (conditions: use within two weeks of stopping monoamine oxidase inhibitors (MAOIs)) · verdicts: use within two weeks of stopping monoamine oxidase inhibitors (MAOIs) → null
> - #8051 ★: primidone alters seizure patterns seizure patterns (conditions: use within two weeks of stopping monoamine oxidase inhibitors (MAOIs)) · verdicts: use within two weeks of stopping monoamine oxidase inhibitors (MAOIs) → null
> - #8052 ★: isoniazid inhibits metabolism of primidone (conditions: tuberculosis treatment with isoniazid) · verdicts: tuberculosis treatment with isoniazid → null
> - #8053 ★: clobazam decreases clearance of primidone (conditions: concurrent use of clobazam) · verdicts: concurrent use of clobazam → null
> - #8054 ★: mesuximide increases plasma levels of phenobarbital (conditions: primidone users) · verdicts: primidone users → null
> - #8055 ★: primidone accelerates metabolism of carbamazepine (conditions: concurrent use of carbamazepine) · verdicts: concurrent use of carbamazepine → null
> - #8057 ★: primidone increases clearance of lamotrigine (conditions: concurrent use of lamotrigine) · verdicts: concurrent use of lamotrigine → null
> - #8058 ★: primidone induces metabolism of fluvoxamine (conditions: concurrent use of fluvoxamine) · verdicts: concurrent use of fluvoxamine → null
> - #8059 ★: primidone induces metabolism of clozapine (conditions: concurrent use of clozapine) · verdicts: concurrent use of clozapine → null
> - #8060 ★: primidone induces metabolism of olanzapine (conditions: concurrent use of olanzapine) · verdicts: concurrent use of olanzapine → null
> - #8061 ★: primidone induces metabolism of tricyclic antidepressants (conditions: concurrent use of tricyclic antidepressants) · verdicts: concurrent use of tricyclic antidepressants → null
> - #8062 ★: primidone induces metabolism of bupropion (conditions: concurrent use of bupropion) · verdicts: concurrent use of bupropion → null
> - #8063 ★: primidone induces metabolism of efavirenz (conditions: concurrent use of efavirenz) · verdicts: concurrent use of efavirenz → null
> - #8064 ★: primidone induces metabolism of promethazine (conditions: concurrent use of promethazine) · verdicts: concurrent use of promethazine → null
> - #8065 ★: primidone induces metabolism of selegiline (conditions: concurrent use of selegiline) · verdicts: concurrent use of selegiline → null
> - #8066 ★: primidone induces metabolism of sertraline (conditions: concurrent use of sertraline) · verdicts: concurrent use of sertraline → null
> - #8067 ★: primidone induces metabolism of amiodarone (conditions: concurrent use of amiodarone) · verdicts: concurrent use of amiodarone → null
> - #8068 ★: primidone induces metabolism of paclitaxel (conditions: concurrent use of paclitaxel) · verdicts: concurrent use of paclitaxel → null
> - #8069 ★: primidone induces metabolism of pioglitazone (conditions: concurrent use of pioglitazone) · verdicts: concurrent use of pioglitazone → null
> - #8070 ★: primidone induces metabolism of repaglinide (conditions: concurrent use of repaglinide) · verdicts: concurrent use of repaglinide → null
> - #8071 ★: primidone induces metabolism of rosiglitazone (conditions: concurrent use of rosiglitazone) · verdicts: concurrent use of rosiglitazone → null
> - #8072 ★: primidone induces metabolism of bosentan (conditions: concurrent use of bosentan) · verdicts: concurrent use of bosentan → null
> - #8073 ★: primidone induces metabolism of celecoxib (conditions: concurrent use of celecoxib) · verdicts: concurrent use of celecoxib → null
> - #8074 ★: primidone induces metabolism of dapsone (conditions: concurrent use of dapsone) · verdicts: concurrent use of dapsone → null
> - #8075 ★: primidone induces metabolism of fluoxetine (conditions: concurrent use of fluoxetine) · verdicts: concurrent use of fluoxetine → null
> - #8076 ★: primidone induces metabolism of glimepiride (conditions: concurrent use of glimepiride) · verdicts: concurrent use of glimepiride → null
> - #8077 ★: primidone induces metabolism of glipizide (conditions: concurrent use of glipizide) · verdicts: concurrent use of glipizide → null
> - #8078 ★: primidone induces metabolism of losartan (conditions: concurrent use of losartan) · verdicts: concurrent use of losartan → null
> - #8079 ★: primidone induces metabolism of montelukast (conditions: concurrent use of montelukast) · verdicts: concurrent use of montelukast → null
> - #8080 ★: primidone induces metabolism of nateglinide (conditions: concurrent use of nateglinide) · verdicts: concurrent use of nateglinide → null
> - #8081 ★: primidone induces metabolism of phenytoin (conditions: concurrent use of phenytoin) · verdicts: concurrent use of phenytoin → null
> - #8082 ★: primidone induces metabolism of sulfonamides (conditions: concurrent use of sulfonamides) · verdicts: concurrent use of sulfonamides → null
> - #8083 ★: primidone induces metabolism of trimethoprim (conditions: concurrent use of trimethoprim) · verdicts: concurrent use of trimethoprim → null
> - #8084 ★: primidone induces metabolism of warfarin (conditions: concurrent use of warfarin) · verdicts: concurrent use of warfarin → null
> - #8085 ★: primidone induces metabolism of zafirlukast (conditions: concurrent use of zafirlukast) · verdicts: concurrent use of zafirlukast → null
> - #8086 ★: primidone interacts with estrogens (conditions: concurrent use of estrogens) · verdicts: concurrent use of estrogens → null
> - #8087 ★: primidone reduces half life of antipyrine (conditions: concurrent use of antipyrine) · verdicts: concurrent use of antipyrine → null
> - #8088 ★: primidone increases clearance of antipyrine (conditions: concurrent use of antipyrine) · verdicts: concurrent use of antipyrine → null
> - #8091 ★: primidone interferes with metabolism of dexamethasone (conditions: concurrent use of dexamethasone) · verdicts: concurrent use of dexamethasone → null
> - #8092 ★: primidone increases required dose of fentanyl (conditions: craniotomy) · verdicts: craniotomy → null

> [!note]- Gold-article passages naming the gold answer, with their tuples
> **doc_0928** · Essential_tremor › Treatment
>   · Currently, the available pharmacological therapy options for ET are Beta-adrenergic blockers, Anticonvulsants, Benzodiazepines/GABAergic agents, Calcium channel blockers, and Atypical neuroleptic agents.
>   ★ The two most effective medications which had been approved by the FDA as first line agents for the treatment of ET are propranolol and primidone.
>   Tuples from this passage:
>   - #3162 : pharmacological treatment not recommended for essential tremor (conditions: mild tremors; tremors do not interfere with daily activities; tremors do not interfere with psychological well-being) · verdicts: mild tremors → null; tremors do not interfere with daily activities → null; tremors do not interfere with psychological well-being → null
>   - #3163 : pharmacological therapy recommended for essential tremor (conditions: persistent tremors; tremors impact daily functions; tremors impact social interactions) · verdicts: persistent tremors → null; tremors impact daily functions → null; tremors impact social interactions → null
> **doc_1756** · Primidone › Summary
>   ★ Primidone, sold under various brand names (including Mysoline), is a barbiturate medication that is used to treat partial and generalized seizures and essential tremors.
>   · It is taken by mouth.
>   · Use during pregnancy may result in harm to the fetus.
>   ★ Primidone is an anticonvulsant of the barbiturate class; however, its long-term effect in raising the seizure threshold is likely due to its active metabolite, phenobarbital.
>   · The drug’s other active metabolite is Phenylethylmalonamide (PEMA).
>   ★ Primidone was approved for medical use in the United States in 1954.
>   · It is available as a generic medication.
>   Tuples from this passage:
>   - #5993 ★: primidone contraindicated in pregnancy (conditions: pregnant women) · verdicts: pregnant women → null
> **doc_1757** · Primidone › Medical uses
>   · It is licensed for generalized tonic-clonic and complex partial seizures in the United Kingdom.
>   ★ In the United States, primidone is approved for adjunctive (in combination with other drugs) and monotherapy (by itself) use in generalized tonic-clonic seizures, simple partial seizures, complex partial seizures, and myoclonic seizures.
>   · In juvenile myoclonic epilepsy, it is a second-line therapy, reserved for when the valproates or lamotrigine do not work and when the other second-line therapy, acetazolamide, does not work.
>   · The usual dose for seizure disorder is titrated from 100–125 mg/day up to a maintenance dose of 750-1,500 mg/day (maximum daily dosage is 2 g).
>   ★ Open-label case series have suggested that primidone is effective in the treatment of epilepsy.
>   ★ Primidone has been compared to phenytoin, phenobarbital, mephobarbital, ethotoin, metharbital, and mephenytoin.
>   ★ In adult comparison trials, primidone has been found to be just as effective.
>   · Essential tremor
>   ★ Primidone is not indicated for essential tremor but is often used as a first-line therapy for essential tremor, as is propranolol.
>   · In tremor amplitude reduction, it is just as effective as propranolol, reducing it by 50%.
>   · The usual dose range is 120 to 250 mg/day in two divided doses or as one single dose.
>   ★◆ Primidone is not the only anticonvulsant used for essential tremor; the others include topiramate and gabapentin.
>   · Other pharmacological agents include alprazolam, clonazepam, atenolol, sotalol, nadolol, clozapine, nimodipine, and botulinum toxin A.
>   ★ Many of these drugs were less effective than primidone.
>   ★ Only propranolol has been compared to primidone in a clinical trial.
>   Tuples from this passage:
>   - #5994 ★: primidone indicated for generalized tonic-clonic seizures (conditions: United Kingdom) · verdicts: United Kingdom → null
>   - #5995 ★: primidone indicated for complex partial seizures (conditions: United Kingdom) · verdicts: United Kingdom → null
>   - #5996 ★: primidone indicated for generalized tonic-clonic seizures (conditions: United States) · verdicts: United States → null
>   - #5997 ★: primidone indicated for simple partial seizures (conditions: United States) · verdicts: United States → null
>   - #5998 ★: primidone indicated for complex partial seizures (conditions: United States) · verdicts: United States → null
>   - #5999 ★: primidone indicated for myoclonic seizures (conditions: United States) · verdicts: United States → null
>   - #6000 ★: primidone second line therapy for juvenile myoclonic epilepsy (conditions: failure of valproates; failure of lamotrigine; failure of acetazolamide) · verdicts: failure of valproates → null; failure of lamotrigine → null; failure of acetazolamide → null
>   - #6001 ★: primidone recommended for essential tremor (conditions: initial treatment) · verdicts: initial treatment → false
>   - #6002 ★: primidone equally effective as propranolol (conditions: essential tremor) · verdicts: essential tremor → true
>   - #6003 ★: primidone equally effective as phenytoin (conditions: adults) · verdicts: adults → null
>   - #6004 ★: primidone equally effective as phenobarbital (conditions: adults) · verdicts: adults → null
>   - #6005 ★: primidone equally effective as mephobarbital (conditions: adults) · verdicts: adults → null
>   - #6006 ★: primidone equally effective as ethotoin (conditions: adults) · verdicts: adults → null
>   - #6007 ★: primidone equally effective as metharbital (conditions: adults) · verdicts: adults → null
>   - #6008 ★: primidone equally effective as mephenytoin (conditions: adults) · verdicts: adults → null
> **doc_1758** · Primidone › Medical uses › Psychiatric disorders
>   ★ In 1965, Monroe and Wise reported using primidone along with a phenothiazine derivative antipsychotic and chlordiazepoxide in treatment-resistant psychosis.
>   · What is known is that 10 years later, Monroe went on to publish the results of a meta-analysis of two controlled clinical trials on people displaying out-of-character and situationally inappropriate aggression, who had abnormal EEG readings, and who responded poorly to antipsychotics; one of the studies was specifically mentioned as involving psychosis patients.
>   · In March 1993, S.G.
>   ★ Hayes of the University of Southern California School of Medicine reported that 9 out of 27 people (33%) with either treatment-resistant depression or treatment-resistant bipolar disorder had a permanent positive response to primidone.
>   ★ A plurality of subjects was also given methylphenobarbital in addition to or instead of primidone.
>   Tuples from this passage:
>   - #6009 ★: primidone improves aggression (conditions: treatment-resistant psychosis; abnormal EEG readings; poor response to antipsychotics) · verdicts: treatment-resistant psychosis → null; abnormal EEG readings → null; poor response to antipsychotics → null
>   - #6010 ★: primidone improves EEG readings (conditions: treatment-resistant psychosis; abnormal EEG readings; poor response to antipsychotics) · verdicts: treatment-resistant psychosis → null; abnormal EEG readings → null; poor response to antipsychotics → null
>   - #6011 ★: primidone associated with permanent positive response (conditions: treatment-resistant depression) · verdicts: treatment-resistant depression → null
>   - #6012 ★: primidone associated with permanent positive response (conditions: treatment-resistant bipolar disorder) · verdicts: treatment-resistant bipolar disorder → null
> **doc_1759** · Primidone › Adverse effects
>   ★ Primidone can cause drowsiness, listlessness, ataxia, visual disturbances, nystagmus, headache, and dizziness.
>   · These side effects are the most common, reportedly occurring in more than 1% of users.
>   · Dupuytren's contracture, a disease of the fasciae in the palm and fingers that permanently bends the fingers (usually the little and ring fingers) toward the palm, was first noted to be highly prevalent in epileptic people in 1941 by a Dr.
>   ★ Lund, 14 years before primidone was on the market.
>   · Lund also noted that it was equally prevalent in individuals with idiopathic and symptomatic epilepsy and that the severity of the epilepsy did not matter.
>   · Anticonvulsants do not seem to increase the incidence of Dupuytren's contracture in people of color.
>   ★ Primidone has other cardiovascular effects in beyond shortening the QT interval.
>   · Both phenobarbital and it are associated with elevated serum levels (both fasting and six hours after methionine loading) of homocysteine, an amino acid derived from methionine.
>   ★ This is almost certainly related to the low folate levels reported in primidone users.
>   · Elevated levels of homocysteine have been linked to coronary heart disease.
>   · It can also cause elevations in hepatic enzymes such as gamma-glutamyl transferase and alkaline phosphatase.
>   ★ Less than 1% of primidone users experience a rash.
>   · Compared to carbamazepine, lamotrigine, and phenytoin, this is very low.
>   ◆ The rate is comparable to that of felbamate, vigabatrin, and topiramate.
>   ★ Primidone also causes exfoliative dermatitis, Stevens–Johnson syndrome, and toxic epidermal necrolysis.
>   ★ Primidone, along with phenytoin and phenobarbital, is one of the anticonvulsants most heavily associated with bone diseases such as osteoporosis, osteopenia (which can precede osteoporosis), osteomalacia, and fractures.
>   · The populations usually said to be most at risk are institutionalized people, postmenopausal women, older men, people taking more than one anticonvulsant, and children, who are also at risk of rickets.
>   · The risk of fractures is higher for people taking enzyme-inducing anticonvulsants than for people taking enzyme-non-inducing anticonvulsants.
>   ★ In addition to all of the above, primidone can cause arthralgia.
>   ★ Granulocytopenia, agranulocytosis, red-cell hypoplasia and aplasia, and megaloblastic anemia are rarely associated with the use of primidone.
>   · Megaloblastic anemia is actually a group of related disorders with different causes that share morphological characteristics—enlarged red blood cells with abnormally high nuclear-cytoplasmic ratios resulting from delayed maturation of nuclei combined with normal maturation of cytoplasm, into abnormal megakaryocytes and sometimes hypersegmented neutrophils; regardless of etiology, all of the megaloblastic anemias involve impaired DNA replication.
>   · This antagonistic effect is not due to the inhibition of dihydrofolate reductase, the enzyme responsible for the reduction of dihydrofolic acid to tetrahydrofolic acid, but rather to defective folate metabolism.
>   ★ In addition to increasing the risk of megaloblastic anemia, primidone, like other older anticonvulsants, also increases the risk of neural tube defects, and like other enzyme-inducing anticonvulsants, it increases the likelihood of cardiovascular defects, and cleft lip without cleft palate.
>   · Epileptic women are generally advised to take folic acid, but there is conflicting evidence regarding the effectiveness of vitamin supplementation in the prevention of such defects.
>   ★ Additionally, a coagulation defect resembling vitamin K deficiency has been observed in newborns of mothers taking primidone.
>   ★ Because of this, primidone is a Category D medication.
>   ★ Primidone, like phenobarbital and the benzodiazepines, can also cause sedation in the newborn and also withdrawal within the first few days of life; phenobarbital is the most likely out of all of them to do that.
>   · In May 2005, Dr.
>   · M.
>   ★ Lopez-Gomez's team reported an association between the use of primidone and depression in epilepsy patients; this same study reported that inadequate seizure control, post-traumatic epilepsy, and polytherapy were also risk factors.
>   · Polytherapy was also associated with poor seizure control.
>   ★ Of all of the risk factors, use of primidone and inadequate seizure control were the greatest, with odds ratios of 4.089 and 3.084, respectively.
>   · They had been looking for factors associated with depression in epilepsy patients.
>   · Schaffer et al.
>   ★ 1999 reported that one of their treatment failures, a 45-year-old woman taking 50 mg a day along with lithium 600 mg/day, clozapine 12.5 mg/day, trazodone 50 mg/day, and alprazolam 4 mg/day for three and a half months experienced auditory hallucinations that led to discontinuation of primidone.
>   · It can also cause hyperactivity in children; this most commonly occurs at low serum levels.
>   ★ There is one case of an individual developing catatonic schizophrenia when her serum concentration of primidone went above normal.
>   ★ Primidone is one of the anticonvulsants associated with anticonvulsant hypersensitivity syndrome, with the others being carbamazepine, phenytoin, and phenobarbital.
>   · This syndrome consists of fever, rash, peripheral leukocytosis, lymphadenopathy, and occasionally hepatic necrosis.
>   ★ Hyperammonemic encephalopathy was reported by Katano Hiroyuki of the Nagoya City Higashi General Hospital in early 2002 in a patient who had been stable on primidone monotherapy for five years before undergoing surgery for astrocytoma, a type of brain tumor.
>   · Additionally, her phenobarbital levels were inexplicably elevated after surgery.
>   · This is much more common with the valproates than with any of the barbiturates.
>   ★ A randomized, controlled trial w found that primidone was more likely to cause impotence than phenytoin, carbamazepine, or phenobarbital.
>   ★ Like phenytoin, primidone is rarely associated with lymphadenopathy.
>   ★ Primidone can also cause vomiting; this happens in 1.0–0.1% of users.
>   Tuples from this passage:
>   - #6013 ★: primidone associated with elevated serum homocysteine levels (conditions: low folate levels) · verdicts: low folate levels → null
>   - #6014 ★: primidone exacerbates hepatic porphyria (conditions: hepatic porphyria) · verdicts: hepatic porphyria → null
>   - #6015 ★: primidone increases risk of bone diseases (osteoporosis, osteopenia, osteomalacia, fractures) (conditions: postmenopausal women) · verdicts: postmenopausal women → null
>   - #6016 ★: primidone increases risk of bone diseases (osteoporosis, osteopenia, osteomalacia, fractures) (conditions: older men) · verdicts: older men → null
>   - #6017 ★: primidone increases risk of bone diseases (osteoporosis, osteopenia, osteomalacia, fractures) (conditions: institutionalized people) · verdicts: institutionalized people → null
>   - #6018 ★: primidone increases risk of rickets (conditions: children) · verdicts: children → null
>   - #6019 ★: primidone increases risk of bone demineralization (conditions: age 25-44 years) · verdicts: age 25-44 years → null
>   - #6020 ★: primidone increases risk of fractures (conditions: postmenopausal women) · verdicts: postmenopausal women → null
>   - #6021 ★: primidone increases risk of fractures (conditions: enzyme-inducing anticonvulsant use) · verdicts: enzyme-inducing anticonvulsant use → null
>   - #6022 ★: primidone increases risk of megaloblastic anemia (conditions: monotonous diet devoid of fruits and vegetables) · verdicts: monotonous diet devoid of fruits and vegetables → null
>   - #6023 ★: primidone increases risk of neural tube defects (conditions: pregnant women) · verdicts: pregnant women → null
>   - #6024 ★: primidone increases risk of cardiovascular defects (conditions: pregnant women) · verdicts: pregnant women → null
>   - #6025 ★: primidone increases risk of cleft lip without cleft palate (conditions: pregnant women) · verdicts: pregnant women → null
>   - #6026 ★: primidone causes coagulation defect resembling vitamin K deficiency (conditions: newborns of mothers taking primidone) · verdicts: newborns of mothers taking primidone → null
>   - #6027 ★: primidone causes sedation in the newborn (conditions: newborns of mothers taking primidone) · verdicts: newborns of mothers taking primidone → null
>   - #6028 ★: primidone causes withdrawal within the first few days of life (conditions: newborns of mothers taking primidone) · verdicts: newborns of mothers taking primidone → null
>   - #6029 ★: primidone associated with depression (conditions: epilepsy patients) · verdicts: epilepsy patients → null
>   - #6030 ★: primidone causes hyperactivity (conditions: children; low serum levels) · verdicts: children → null; low serum levels → null
>   - #6031 ★: primidone causes impotence (conditions: men) · verdicts: men → null
> **doc_1760** · Primidone › Adverse effects › Overdose
>   ★ The most common symptoms of primidone overdose are coma with loss of deep tendon reflexes, and during the recovery period, if the patient survives, disorientation, dysarthria, nystagmus, and ataxia, lethargy, somnolence, vomiting, nausea, and occasionally, focal neurological deficits which lessen over time.
>   · Complete recovery comes within five to seven days of ingestion.
>   ★ The symptoms of primidone poisoning have generally been attributed to its biotransformation to phenobarbital, but primidone has toxic effects independent of its metabolites in humans.
>   · The massive crystalluria that sometimes occurs sets its symptom profile apart from that of phenobarbital.
>   ★ The crystals are white, needle-like, shimmering, hexagonal plates consisting mainly of primidone.
>   ★ In the Netherlands alone, 34 cases of suspected primidone poisoning occurred between 1978 and 1982.
>   ★ Of these, primidone poisoning was much less common than phenobarbital poisoning; 27 of those adult cases were reported to the Dutch National Poison Control Center.
>   · Of these, one person taking it with phenytoin and phenobarbital died, 12 became drowsy, and four were comatose.
>   ★ Treatments for primidone overdose have included hemoperfusion with forced diuresis, a combination of bemegride and amiphenazole; and a combination of bemegride, spironolactone, caffeine, pentylenetetrazol, strophanthin, penicillin, and streptomycin.
>   · In the three adults who are reported to have succumbed, the doses were 20–30 g.
>   · However, two adult survivors ingested 30 g 25 g, and 22.5 g.
>   ★ One woman experienced symptoms of primidone intoxication after ingesting 750 mg of her roommate's primidone.
>   Tuples from this passage:
> **doc_1761** · Primidone › Interactions
>   ★ Taking primidone with monoamine oxidase inhibitors (MAOIs) such as isocarboxazid (Marplan), phenelzine (Nardil), procarbazine (Matulane), selegiline (Eldepryl), tranylcypromine (Parnate) or within two weeks of stopping any one of them may potentiate the effects of primidone or change one's seizure patterns.
>   ★ Isoniazid, an antitubercular agent with MAOI properties, has been known to strongly inhibit the metabolism of primidone.
>   ★ Like many anticonvulsants, primidone interacts with other anticonvulsants.
>   ★ Clobazam decreases clearance of primidone,
>   ★ Mesuximide increases plasma levels of phenobarbital in primidone users, both primidone and phenobarbital accelerate the metabolism of carbamazepine via CYP3A4, and lamotrigine's apparent clearance is increased by primidone.
>   · In addition to being an inducer of CYP3A4, it is also an inducer of CYP1A2, which causes it to interact with substrates such as fluvoxamine, clozapine, olanzapine, and tricyclic antidepressants.
>   · It also interacts with estrogens.
>   ★ Primidone and the other enzyme-inducing anticonvulsants can cut the half-life of antipyrine roughly in half (6.2 ± 1.9 h vs.
>   · 11.2 ± 4.2 h), and increases the clearance rate by almost 70%.
>   · It also interferes with the metabolism of dexamethasone, a synthetic steroid hormone, to the point where its withdrawal from the regimen of a 14-year-old living in the United Kingdom made her hypercortisolemic.
>   ★ Tempelhoff and colleagues at the Washington University School of Medicine's Department of Anesthesiology reported in 1990 that primidone and other anticonvulsant drugs increase the amount of fentanyl needed during craniotomy based on the patient's heart rate.
>   Tuples from this passage:
>   - #8048 ★: primidone potentiates effects of primidone (conditions: concurrent use of monoamine oxidase inhibitors (MAOIs)) · verdicts: concurrent use of monoamine oxidase inhibitors (MAOIs) → null
>   - #8049 ★: primidone alters seizure patterns seizure patterns (conditions: concurrent use of monoamine oxidase inhibitors (MAOIs)) · verdicts: concurrent use of monoamine oxidase inhibitors (MAOIs) → null
>   - #8050 ★: primidone potentiates effects of primidone (conditions: use within two weeks of stopping monoamine oxidase inhibitors (MAOIs)) · verdicts: use within two weeks of stopping monoamine oxidase inhibitors (MAOIs) → null
>   - #8051 ★: primidone alters seizure patterns seizure patterns (conditions: use within two weeks of stopping monoamine oxidase inhibitors (MAOIs)) · verdicts: use within two weeks of stopping monoamine oxidase inhibitors (MAOIs) → null
>   - #8052 ★: isoniazid inhibits metabolism of primidone (conditions: tuberculosis treatment with isoniazid) · verdicts: tuberculosis treatment with isoniazid → null
>   - #8053 ★: clobazam decreases clearance of primidone (conditions: concurrent use of clobazam) · verdicts: concurrent use of clobazam → null
>   - #8054 ★: mesuximide increases plasma levels of phenobarbital (conditions: primidone users) · verdicts: primidone users → null
>   - #8055 ★: primidone accelerates metabolism of carbamazepine (conditions: concurrent use of carbamazepine) · verdicts: concurrent use of carbamazepine → null
>   - #8056 : phenobarbital accelerates metabolism of carbamazepine (conditions: concurrent use of carbamazepine) · verdicts: concurrent use of carbamazepine → null
>   - #8057 ★: primidone increases clearance of lamotrigine (conditions: concurrent use of lamotrigine) · verdicts: concurrent use of lamotrigine → null
>   - #8058 ★: primidone induces metabolism of fluvoxamine (conditions: concurrent use of fluvoxamine) · verdicts: concurrent use of fluvoxamine → null
>   - #8059 ★: primidone induces metabolism of clozapine (conditions: concurrent use of clozapine) · verdicts: concurrent use of clozapine → null
>   - #8060 ★: primidone induces metabolism of olanzapine (conditions: concurrent use of olanzapine) · verdicts: concurrent use of olanzapine → null
>   - #8061 ★: primidone induces metabolism of tricyclic antidepressants (conditions: concurrent use of tricyclic antidepressants) · verdicts: concurrent use of tricyclic antidepressants → null
>   - #8062 ★: primidone induces metabolism of bupropion (conditions: concurrent use of bupropion) · verdicts: concurrent use of bupropion → null
>   - #8063 ★: primidone induces metabolism of efavirenz (conditions: concurrent use of efavirenz) · verdicts: concurrent use of efavirenz → null
>   - #8064 ★: primidone induces metabolism of promethazine (conditions: concurrent use of promethazine) · verdicts: concurrent use of promethazine → null
>   - #8065 ★: primidone induces metabolism of selegiline (conditions: concurrent use of selegiline) · verdicts: concurrent use of selegiline → null
>   - #8066 ★: primidone induces metabolism of sertraline (conditions: concurrent use of sertraline) · verdicts: concurrent use of sertraline → null
>   - #8067 ★: primidone induces metabolism of amiodarone (conditions: concurrent use of amiodarone) · verdicts: concurrent use of amiodarone → null
>   - #8068 ★: primidone induces metabolism of paclitaxel (conditions: concurrent use of paclitaxel) · verdicts: concurrent use of paclitaxel → null
>   - #8069 ★: primidone induces metabolism of pioglitazone (conditions: concurrent use of pioglitazone) · verdicts: concurrent use of pioglitazone → null
>   - #8070 ★: primidone induces metabolism of repaglinide (conditions: concurrent use of repaglinide) · verdicts: concurrent use of repaglinide → null
>   - #8071 ★: primidone induces metabolism of rosiglitazone (conditions: concurrent use of rosiglitazone) · verdicts: concurrent use of rosiglitazone → null
>   - #8072 ★: primidone induces metabolism of bosentan (conditions: concurrent use of bosentan) · verdicts: concurrent use of bosentan → null
>   - #8073 ★: primidone induces metabolism of celecoxib (conditions: concurrent use of celecoxib) · verdicts: concurrent use of celecoxib → null
>   - #8074 ★: primidone induces metabolism of dapsone (conditions: concurrent use of dapsone) · verdicts: concurrent use of dapsone → null
>   - #8075 ★: primidone induces metabolism of fluoxetine (conditions: concurrent use of fluoxetine) · verdicts: concurrent use of fluoxetine → null
>   - #8076 ★: primidone induces metabolism of glimepiride (conditions: concurrent use of glimepiride) · verdicts: concurrent use of glimepiride → null
>   - #8077 ★: primidone induces metabolism of glipizide (conditions: concurrent use of glipizide) · verdicts: concurrent use of glipizide → null
>   - #8078 ★: primidone induces metabolism of losartan (conditions: concurrent use of losartan) · verdicts: concurrent use of losartan → null
>   - #8079 ★: primidone induces metabolism of montelukast (conditions: concurrent use of montelukast) · verdicts: concurrent use of montelukast → null
>   - #8080 ★: primidone induces metabolism of nateglinide (conditions: concurrent use of nateglinide) · verdicts: concurrent use of nateglinide → null
>   - #8081 ★: primidone induces metabolism of phenytoin (conditions: concurrent use of phenytoin) · verdicts: concurrent use of phenytoin → null
>   - #8082 ★: primidone induces metabolism of sulfonamides (conditions: concurrent use of sulfonamides) · verdicts: concurrent use of sulfonamides → null
>   - #8083 ★: primidone induces metabolism of trimethoprim (conditions: concurrent use of trimethoprim) · verdicts: concurrent use of trimethoprim → null
>   - #8084 ★: primidone induces metabolism of warfarin (conditions: concurrent use of warfarin) · verdicts: concurrent use of warfarin → null
>   - #8085 ★: primidone induces metabolism of zafirlukast (conditions: concurrent use of zafirlukast) · verdicts: concurrent use of zafirlukast → null
>   - #8086 ★: primidone interacts with estrogens (conditions: concurrent use of estrogens) · verdicts: concurrent use of estrogens → null
>   - #8087 ★: primidone reduces half life of antipyrine (conditions: concurrent use of antipyrine) · verdicts: concurrent use of antipyrine → null
>   - #8088 ★: primidone increases clearance of antipyrine (conditions: concurrent use of antipyrine) · verdicts: concurrent use of antipyrine → null
>   - #8089 : phenobarbital reduces half life of antipyrine (conditions: concurrent use of antipyrine) · verdicts: concurrent use of antipyrine → null
>   - #8090 : phenobarbital increases clearance of antipyrine (conditions: concurrent use of antipyrine) · verdicts: concurrent use of antipyrine → null
>   - #8091 ★: primidone interferes with metabolism of dexamethasone (conditions: concurrent use of dexamethasone) · verdicts: concurrent use of dexamethasone → null
>   - #8092 ★: primidone increases required dose of fentanyl (conditions: craniotomy) · verdicts: craniotomy → null
> **doc_1762** · Primidone › Mechanism of action
>   · It is believed to work via interactions with voltage-gated sodium channels that inhibit high-frequency repetitive firing of action potentials.
>   ★ The effect of primidone in essential tremor is not mediated by Phenylethylmalonamide (PEMA).
>   · The major metabolite, phenobarbital, is also a potent anticonvulsant in its own right and likely contributes to primidone's effects in many forms of epilepsy.
>   · According to Brenner's Pharmacology, it also increases GABA-mediated chloride flux, thereby hyperpolarizing the membrane potential.
>   ★ Primidone was recently shown to directly inhibit the TRPM3 ion channel; whether this effect contributes to its anticonvulsant effect is not known, but gain-of-function mutations in TRPM3 were shown to be associated with epilepsy and intellectual disability in 2021.
>   Tuples from this passage:
> **doc_1763** · Primidone › Pharmacokinetics
>   ★ Primidone converts to phenobarbital and PEMA; it is still unknown which exact cytochrome P450 enzymes are responsible.
>   · The phenobarbital, in turn, is metabolized to p-hydroxyphenobarbital.
>   ★ The rate of primidone metabolism was greatly accelerated by phenobarbital pretreatment, moderately accelerated by primidone pretreatment, and reduced by PEMA pretreatment.
>   · In 1983, a new minor metabolite, p-hydroxyprimidone, was discovered.
>   ★ Primidone, carbamazepine, phenobarbital, and phenytoin are among the most potent hepatic enzyme-inducing drugs in existence, which occurs at therapeutic doses.
>   · In fact, people taking these drugs have displayed the highest degree of hepatic-enzyme induction on record.
>   · Phenobarbital induction of CYP2B6 is mediated by both.
>   ★ Primidone does not activate PXR.
>   ★ The rate of metabolism of primidone into phenobarbital was inversely related to age; the highest rates were in the oldest patients (the maximum age being 55).
>   ★ People aged 70–81, relative to people aged 18–26, have decreased renal clearance of primidone, phenobarbital, and PEMA, in ascending order of significance, and that there was a greater proportion of PEMA in the urine.
>   · The clinical significance is unknown.
>   ★ The percentage of primidone converted to phenobarbital has been estimated to be 5% in dogs and 15% in humans.
>   ★ Work done 12 years later found that the serum phenobarbital 0.111 mg/100 mL for every mg/kg of primidone ingested.
>   ★ Authors publishing a year earlier estimated that 24.5% of primidone was metabolized to phenobarbital, but the patient reported by Kappy and Buckley would have had a serum level of 44.4 mg/100 mL instead of 8.5 mg/100 mL if this were true for individuals who have ingested a large dose.
>   · The patient reported by Morley and Wynne would have had serum barbiturate levels of 50 mg/100 mL, which would have been fatal.
>   Tuples from this passage:
>   - #6032 ★: primidone metabolism rate inversely related to age (conditions: patients) · verdicts: patients → true
>   - #6033 ★: renal clearance of primidone decreased in elderly patients (conditions: age 70-81 years) · verdicts: age 70-81 years → null
>   - #6034 : renal clearance of phenobarbital decreased in elderly patients (conditions: age 70-81 years) · verdicts: age 70-81 years → null
>   - #6035 : renal clearance of PEMA decreased in elderly patients (conditions: age 70-81 years) · verdicts: age 70-81 years → null
>   - #6036 : proportion of PEMA in urine increased in elderly patients (conditions: age 70-81 years) · verdicts: age 70-81 years → null
> **doc_1764** · Primidone › History
>   ★ Primidone is a congener of phenobarbital, where the carbonyl oxygen of the urea moiety is replaced by two hydrogen atoms.
>   ★ The effectiveness of Primidone for epilepsy was first demonstrated in 1949 by Yule Bogue.
>   · He found it to have a similar anticonvulsant effect, but more specific, i.e.
>   · That same year, it was approved in France.
>   ★ Primidone was introduced in 1954 under the brandname Mysoline by Wyeth in the United States.
>   Tuples from this passage:
>   - #6037 ★: Primidone more effective in idiopathic generalized epilepsy (conditions: patients with idiopathic generalized epilepsy) · verdicts: patients with idiopathic generalized epilepsy → null
>   - #6038 ★: Primidone less effective in epilepsy with a known cause (conditions: patients with epilepsy with a known cause) · verdicts: patients with epilepsy with a known cause → null
>   - #6039 ★: Primidone beneficial for psychomotor epilepsy (conditions: patients with psychomotor epilepsy; treatment-resistant) · verdicts: patients with psychomotor epilepsy → null; treatment-resistant → null
> **doc_1765** · Primidone › History › Association with megaloblastic anemia
>   · In 1954, Chalmers and Boheimer reported that the drug was associated with megaloblastic anemia.
>   ★ Between 1954 and 1957, 21 cases of megaloblastic anemia associated with primidone and/or phenytoin were reported.
>   · In most of these cases, the anemia was due to vitamin deficiencies - usually folic acid deficiency, in one case vitamin B12 deficiency, and in one case vitamin C deficiency.
>   · In many cases, it was not clear which drug had caused it.
>   ★ This might be related to the structural similarity between folic acid, phenytoin, phenobarbital, and primidone.
>   · Folic acid had been found to alleviate the symptoms of megaloblastic anemia in the 1940s, not long after it was discovered, but the typical patient only made a full recovery—cessation of CNS and PNS symptoms as well as anemia—on B12 therapy.
>   · Five years earlier, folic acid deficiency was linked to birth defects in rats.
>   ★ Primidone was seen by some as too valuable to withhold based on the slight possibility of this rare side effect and by others as dangerous enough to be withheld unless phenobarbital or some other barbiturate failed to work for this and other reasons (i.e., reports of permanent psychosis).
>   Tuples from this passage:
> **doc_1766** · Primidone › Available forms
>   ★ Primidone is available as a 250 mg/5mL suspension, and in the form of 50 mg, 125 mg, and 250 mg tablets.
>   · It is also available in a chewable tablet formulation in Canada.
>   ★ It is marketed as several different brands, including Mysoline (Canada, Ireland, Japan, the United Kingdom, the United States and Turkey), Prysoline (Israel, Rekah Pharmaceutical Products, Ltd.), Apo-Primidone, Liskantin (Germany, Desitin), Resimatil (Germany, Sanofi-Synthélabo GmbH), Mylepsinum (Germany, AWD.pharma GmbH & Co., KG)., and Sertan (Hungary, 250 mg tablets, ICN Pharmaceuticals Inc.[1])
>   Tuples from this passage:
> **doc_1767** · Primidone › Veterinary uses
>   ★ Primidone has veterinary uses, including the prevention of aggressive behavior and cannibalism in gilt pigs, and treatment of nervous disorders in dogs and other animals.
>   Tuples from this passage:
> **doc_2455** · Essential_tremor › Treatment › Pharmacological treatments
>   · Anticonvulsants
>   ★ Primidone is another first line agent recommended in the treatment of ET.
>   ★ Primidone is an anticonvulsant which metabolized into phenobarbital and phenylethylmalonamide.
>   · This medication has shown the same beneficial effects in reducing tremors as propranolol and is recommended for use based on guidelines from the American Academy of Neurology and the MDS Task Force on Tremor.
>   ★ The initial dose of primidone is recommended at 25 mg per day and should be increased up to the maximum dose of 250 mg per day.
>   ★ This strategy was recommended to help avoid the possible side effects of nausea, vomiting, and excessive sedation of primidone.
>   ★ Primidone is the preferred medication for the treatment of ET in the geriatric population compared to propranolol.
>   ★ In addition, Combination therapy of both Propranolol and Primidone is recommended for people who do not show benefits from either propranolol or primidone as monotherapy.
>   ◆ Topiramate is an antiepileptic medication which had been studied to assess the efficacy and safety in the treatment of ET.
>   · Overall, it is considered a second-line therapy alone or in combination with other medications when first-line treatments fail to show improvement or medication intolerance.
>   ◆ Topiramate has been shown effective in reducing limb tremors at the maximum dose of 200 mg, however, there was a higher risk for the development of adverse effects including weight loss, anorexia, cognitive impairment, and kidney stones.
>   Tuples from this passage:
>   - #8666 : propranolol most effective for limb tremors (conditions: essential tremor) · verdicts: essential tremor → true
>   - #8667 : propranolol ineffective for head tremors (conditions: essential tremor) · verdicts: essential tremor → true
>   - #8668 : atenolol, pindolol, sotalol, or nadolol alternative treatment for essential tremor (conditions: contraindication to propranolol) · verdicts: contraindication to propranolol → null
>   - #8669 ★: primidone preferred over propranolol (conditions: geriatric population; essential tremor) · verdicts: geriatric population → null; essential tremor → true
>   - #8670 ★: combination of propranolol and primidone recommended for essential tremor (conditions: no benefit from propranolol monotherapy; no benefit from primidone monotherapy) · verdicts: no benefit from propranolol monotherapy → null; no benefit from primidone monotherapy → null
>   - #8671 ◆: topiramate second line therapy for essential tremor (conditions: failure of first-line treatments; medication intolerance to first-line treatments) · verdicts: failure of first-line treatments → null; medication intolerance to first-line treatments → true
>   - #8672 ◆: topiramate effective for limb tremors (conditions: essential tremor; dose of 200 mg) · verdicts: essential tremor → true; dose of 200 mg → null
>   - #8673 ◆: topiramate increases risk of weight loss, anorexia, cognitive impairment, or kidney stones (conditions: essential tremor) · verdicts: essential tremor → true

### E18 · question 93

> Which antimycobacterial drug should be replaced in the RIPE regimen for a patient who is HIV-positive and receiving protease inhibitors?

Gold: **Rifabutin** · Model: **Rifampin**

Gated repeats: right (lenient) in 0 of the other 4 runs.

| Run | Answer | Correct |
|---|---|---|
| Standard k10 | Rifampin | ✗ |
| Standard k16 | Rifampin | ✗ |
| Tuple-RAG | Rifampin | ✗ |
| Tuples only | Rifampin | ✗ |
| Tuples only, gated | Rifampin | ✗ |
| Oracle chunks | Rifampin | ✗ |
| Oracle + tuples | Rifampin | ✗ |
| Oracle + tuples, gated | Rifampin | ✗ |
| Zero-shot (CoT) | Rifampin | ✗ |
| GPT-5.2 Standard | Rifabutin | ✓ |
| GPT-5.2 gated | Rifampin | ✗ |

- Category (retrieval/extraction/wrong condition/generation/evaluation error/undetermined): evaluation error
- Secondary category (optional): 
- Note: question asks which drug "should be replaced" (rifampin); gold answers "replaced with" (rifabutin)

> [!note]- Model response
> REASONING: The RIPE regimen for tuberculosis consists of Rifampin, Isoniazid, Pyrazinamide, and Ethambutol. The provided evidence states that Rifabutin is typically used in patients with HIV/AIDS on antiretrovirals who cannot tolerate Rifampin. Additionally, structured facts indicate that Protease inhibitors increase the risk of TB treatment failure or relapse when used concurrently with rifamycins (like Rifampin), and Rifabutin is indicated for TB treatment in patients with HIV/AIDS on antiretrovirals who have intolerance to Rifampin. Therefore, Rifampin is the drug that should be replaced.
> 
> ANSWER: Rifampin

> [!note]- Top-10 chunks (marked sentences with their neighbours)
> - rank 1 · Management_of_HIV/AIDS › Combination therapy 
> - rank 2 · Management_of_HIV/AIDS › History 
> - rank 3 · Management_of_HIV/AIDS › Initiation of antiretroviral therapy 
> - rank 4 · Abacavir › Medical uses 
> - rank 5 · Rifabutin › Summary ★◆
>   ★ rifabutin ( rfb ) is an antibiotic used to treat tuberculosis and prevent and treat mycobacterium avium complex.
>   ◆ it is typically only used in those who cannot tolerate rifampin such as people with hiv / aids on antiretrovirals.
>   · for active tuberculosis it is used with other antimycobacterial medications.
>   · for latent tuberculosis it may be used by itself when the exposure was with drug - resistant tb.
>   ★ rifabutin was approved for medical use in the united states in 1992.
>   · it is on the world health organization's list of essential medicines.
> - rank 6 · Management_of_HIV/AIDS › Salvage therapy 
> - rank 7 · Tuberculosis_management › Treatment of MDR-TB 
> - rank 8 · Management_of_HIV/AIDS › Classes of medication 
> - rank 9 · Management_of_HIV/AIDS › Concerns 
> - rank 10 · Management_of_HIV/AIDS › Guideline sources 

> [!note]- Kept tuples (47 of 50)
> - #4575 · rank 1 : salvage therapy defined as HIV antiretroviral regimen (conditions: patients unable to construct regimen from recommended first-line agents) · verdicts: patients unable to construct regimen from recommended first-line agents → null
> - #4576 · rank 2 : mega-HAART defined as HIV antiretroviral regimen (conditions: patients requiring six or more drugs) · verdicts: patients requiring six or more drugs → null
> - #8875 · rank 3 : PI-based antiretroviral regimen recommended for HIV infection (conditions: children <3 years old) · verdicts: children <3 years old → null
> - #0 · rank 4 : abacavir indicated for HIV/AIDS treatment (conditions: children >3 months of age) · verdicts: children >3 months of age → null
> - #7495 · rank 5 : Protease inhibitors increases risk of TB treatment failure or relapse (conditions: HIV infection; concurrent use of rifamycins) · verdicts: HIV infection → true; concurrent use of rifamycins → true
> - #7492 · rank 6 : Nevirapine contraindicated with Rifampicin (conditions: HIV infection) · verdicts: HIV infection → true
> - #8869 · rank 7 : antiretroviral therapy recommended for HIV infection (conditions: children <5 years old) · verdicts: children <5 years old → null
> - #8872 · rank 8 : antiretroviral therapy recommended for HIV infection (conditions: children <12 months old) · verdicts: children <12 months old → null
> - #8881 · rank 9 : abacavir + lamivudine + darunavir/ritonavir recommended as initial regimen for HIV infection (conditions: children) · verdicts: children → null
> - #8883 · rank 10 : abacavir + lamivudine + lopinavir/ritonavir recommended as initial regimen for HIV infection (conditions: children) · verdicts: children → null
> - #6663 · rank 11 ★◆: rifabutin indicated for tuberculosis treatment (conditions: intolerance to rifampin; HIV/AIDS on antiretrovirals) · verdicts: intolerance to rifampin → null; HIV/AIDS on antiretrovirals → true
> - #8870 · rank 12 : antiretroviral therapy recommended for HIV infection (conditions: children >5 years old; HIV disease stage 3 or 4) · verdicts: children >5 years old → null; HIV disease stage 3 or 4 → null
> - #8874 · rank 13 : PI-based antiretroviral regimen superior to NNRTI-based antiretroviral regimen (conditions: children <3 years old; no prior exposure to NNRTIs) · verdicts: children <3 years old → null; no prior exposure to NNRTIs → null
> - #7496 · rank 14 : Thioacetazone contraindicated in TB treatment (conditions: HIV infection) · verdicts: HIV infection → true
> - #8882 · rank 15 : abacavir + lamivudine + atazanavir/ritonavir recommended as initial regimen for HIV infection (conditions: children) · verdicts: children → null
> - #7417 · rank 16 : fixed-dose combination drugs recommended for tuberculosis treatment (conditions: patients with tuberculosis) · verdicts: patients with tuberculosis → true
> - #4552 · rank 17 : antiretroviral therapy recommended for HIV infection (conditions: CD4 count <350/μL) · verdicts: CD4 count <350/μL → null
> - #8871 · rank 18 : antiretroviral therapy recommended for HIV infection (conditions: children >5 years old; CD4 count <500 cells/ml) · verdicts: children >5 years old → null; CD4 count <500 cells/ml → null
> - #7343 · rank 19 : second-line drugs indicated for tuberculosis treatment (conditions: resistance to one or more first-line drugs) · verdicts: resistance to one or more first-line drugs → null
> - #7490 · rank 20 : HIV antiretroviral treatment recommended to delay until completion of initial 2-month intensive phase of TB therapy (conditions: HIV infection; CD4 count 100 to 200) · verdicts: HIV infection → true; CD4 count 100 to 200 → null
> - #7489 · rank 21 : HIV antiretroviral treatment recommended to delay until completion of 6 months of TB treatment (conditions: HIV infection; CD4 count > 200) · verdicts: HIV infection → true; CD4 count > 200 → null
> - #3 · rank 22 : abacavir contraindicated in HIV treatment (conditions: severe liver disease) · verdicts: severe liver disease → null
> - #4546 · rank 23 : Lenacapavir indicated for treatment of HIV-1 infection (conditions: multi drug resistant HIV-1) · verdicts: multi drug resistant HIV-1 → null
> - #7431 · rank 24 : discontinuation of all TB drugs recommended for clinically significant hepatitis (conditions: patients receiving TB treatment) · verdicts: patients receiving TB treatment → true
> - #4 · rank 25 : abacavir contraindicated in HIV treatment (conditions: HLA-B*5701 allele positive) · verdicts: HLA-B*5701 allele positive → null
> - #1 · rank 26 : abacavir contraindicated in HIV treatment (conditions: HLA-B*5701 allele positive) · verdicts: HLA-B*5701 allele positive → null
> - #7559 · rank 27 : four-month rifapentine-moxifloxacin regimen (2HPMZ/2HPM) contraindicated in pulmonary drug-susceptible tuberculosis treatment (conditions: HIV infection; CD4 count < 100 cells/mm³) · verdicts: HIV infection → true; CD4 count < 100 cells/mm³ → null
> - #4581 · rank 28 : appropriate antiretroviral treatment reduces risk of mother-to-child HIV infection (conditions: HIV-positive woman) · verdicts: HIV-positive woman → null
> - #2 · rank 29 : abacavir contraindicated in HIV treatment (conditions: moderate liver disease) · verdicts: moderate liver disease → null
> - #8868 · rank 30 : antiretroviral therapy (ART) recommended for acute HIV infection (conditions: acute HIV infection) · verdicts: acute HIV infection → null
> - #8898 · rank 31 : abacavir-containing regimen no meaningful difference from other NRTI-containing regimen (conditions: children 1 month to 18 years old) · verdicts: children 1 month to 18 years old → null
> - #8886 · rank 32 : nevirapine + zidovudine + lamivudine preferred regimen for HIV infection (conditions: infants <30 days old) · verdicts: infants <30 days old → null
> - #8892 · rank 33 : dolutegravir/abacavir/lamivudine fixed-dose combination preferred regimen for HIV infection (conditions: infants and children 30 days to 2 years old) · verdicts: infants and children 30 days to 2 years old → null
> - #7344 · rank 34 : second-line drugs indicated for tuberculosis treatment (conditions: infection comprises a drug-resistant strain) · verdicts: infection comprises a drug-resistant strain → null
> - #8878 · rank 35 : abacavir + lamivudine + dolutegravir recommended as initial regimen for HIV infection (conditions: children) · verdicts: children → null
> - #8894 · rank 36 : dolutegravir/abacavir/lamivudine fixed-dose combination preferred regimen for HIV infection (conditions: children 2 to 12 years old) · verdicts: children 2 to 12 years old → null
> - #7334 · rank 38 : anti-TB drug regimens indicated for treatment of active tuberculosis (conditions: active tuberculosis) · verdicts: active tuberculosis → true
> - #7494 · rank 39 : Efavirenz dose 800 mg daily recommended for HIV treatment (conditions: HIV infection; body weight > 50 kg) · verdicts: HIV infection → true; body weight > 50 kg → null
> - #7493 · rank 40 : Efavirenz dose 600 mg daily recommended for HIV treatment (conditions: HIV infection; body weight < 50 kg) · verdicts: HIV infection → true; body weight < 50 kg → null
> - #8890 · rank 41 : dolutegravir + abacavir + lamivudine preferred regimen for HIV infection (conditions: infants and children 30 days to 2 years old) · verdicts: infants and children 30 days to 2 years old → null
> - #8884 · rank 44 : dolutegravir + zidovudine + lamivudine preferred regimen for HIV infection (conditions: infants <30 days old) · verdicts: infants <30 days old → null
> - #7475 · rank 45 : treatment for MDR-TB not reason for termination of pregnancy (conditions: pregnant women) · verdicts: pregnant women → null
> - #7548 · rank 46 : 4-month rifampicin regimen (4R) alternative for latent tuberculosis infection treatment (conditions: unable to take isoniazid) · verdicts: unable to take isoniazid → null
> - #8876 · rank 47 : abacavir + lamivudine + dolutegravir recommended as initial regimen for HIV infection (conditions: neonates) · verdicts: neonates → null
> - #7518 · rank 48 : MDR-TB treatment recommended against cessation of therapy (conditions: patients with MDR-TB; not culture-negative for minimum of nine months) · verdicts: patients with MDR-TB → null; not culture-negative for minimum of nine months → null
> - #7442 · rank 49 ◆: 9HR regimen (isoniazid and rifampin for 9 months) recommended for pulmonary tuberculosis (conditions: elderly patients; taking a large number of tablets) · verdicts: elderly patients → null; taking a large number of tablets → null
> - #7412 · rank 50 : urine positive for rifampicin only suggests medication omitted for preceding few days but taken just before test (conditions: patients with tuberculosis) · verdicts: patients with tuberculosis → true

> [!note]- Dropped tuples (3 of 50)
> - #7552 · rank 37 : shorter rifampicin regimens (3 or 4 months) associated with fewer adverse events compared to isoniazid monotherapy (conditions: HIV negative) · verdicts: HIV negative → false
> - #7440 · rank 42 : 4-month anti-tuberculosis treatment effective for pulmonary tuberculosis (conditions: sputum culture-positive; sputum smear-negative at start of treatment; HIV-negative) · verdicts: sputum culture-positive → null; sputum smear-negative at start of treatment → null; HIV-negative → false
> - #7551 · rank 43 : shorter rifampicin regimens (3 or 4 months) associated with higher treatment completion rates compared to isoniazid monotherapy (conditions: HIV negative) · verdicts: HIV negative → false

> [!note]- Tuples in the whole store naming the gold answer, not retrieved (0)
> none

> [!note]- Gold-article passages naming the gold answer, with their tuples
> **doc_1950** · Rifabutin › Summary
>   ★ Rifabutin (Rfb) is an antibiotic used to treat tuberculosis and prevent and treat Mycobacterium avium complex.
>   ◆ It is typically only used in those who cannot tolerate rifampin such as people with HIV/AIDS on antiretrovirals.
>   · For active tuberculosis it is used with other antimycobacterial medications.
>   · For latent tuberculosis it may be used by itself when the exposure was with drug-resistant TB.
>   ★ Rifabutin was approved for medical use in the United States in 1992.
>   · It is on the World Health Organization's List of Essential Medicines.
>   Tuples from this passage:
>   - #6663 ★◆: rifabutin indicated for tuberculosis treatment (conditions: intolerance to rifampin; HIV/AIDS on antiretrovirals) · verdicts: intolerance to rifampin → null; HIV/AIDS on antiretrovirals → true
> **doc_1951** · Rifabutin › Medical uses
>   ★ Rifabutin is now recommended as first-line treatment for tuberculosis (TB), but rifampicin was used more widely because of its cheaper cost.
>   · However, due to the expiration of patents, prices are now similar.
>   Tuples from this passage:
> **doc_1952** · Rifabutin › Adverse effects
>   · While no harms have been found during pregnancy it has not been well studied in this population.
>   ★ Rifabutin is in the rifamycin family of medications.
>   · It works by blocking RNA production in bacteria.
>   Tuples from this passage:
> **doc_1953** · Rifabutin › History
>   ★ Scientists at the Italian drug company Achifar discovered rifabutin in 1975.
>   ★ (Eventually Archifar became part of Farmitalia Carlo Erba, a unit of the conglomerate Montedison which was subsequently bought by Pharmacia) This company's Adria Laboratories subsidiary filed for Food and Drug Administration (FDA) approval of rifabutin under the brand name Mycobutin in the early 1990s and the drug gained FDA approval in December 1992.
>   ★ Rifabutin is primarily bactericidal antibiotic drug used to treat tuberculosis.
>   · Its effect on bacteria is based on the DNA-dependent RNA polymerase blocking drug rifamycin S, a semi-synthetic derivative.
>   Tuples from this passage:
