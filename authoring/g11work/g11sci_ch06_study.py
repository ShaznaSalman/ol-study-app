# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/Shazna Salman/OneDrive/Desktop/OL classes/ol-app/authoring/g11work/figs/figs_g11c6/"
meta = {"book": "Grade 11 Science \u2014 Part I", "chapter": "Chapter 6: Human Body Processes", "strands": "Biology"}
intro = ("The human body carries out **digestion, respiration, excretion, circulation** and **coordination**, and keeps its "
         "internal environment constant (**[[homeostasis]]**).")
sections = [
 {"heading": "1. Digestion", "points": [
   "**[[Digestion]]**: complex insoluble food \u2192 simple soluble products. Mechanical (teeth, churning) and chemical (enzymes).",
   "Mouth: **salivary amylase** starch \u2192 maltose. **Epiglottis** closes the trachea; **peristalsis** moves food.",
   "Stomach: **HCl + pepsin** (protein \u2192 polypeptides); **rennin** in infants; food stays about 3 h.",
   "Duodenum: **bile** (liver, stored in gall bladder) **emulsifies** fat; pancreatic **trypsin, amylase, lipase**.",
   "Ileum: maltase, sucrase, lactase, peptidase. End products: **monosaccharides, amino acids, fatty acids + glycerol**.",
   "Absorption: **villi** and microvilli; fatty acids and glycerol into **lacteals**. Excess glucose \u2192 **glycogen** in the liver.",
   "Large intestine (1.5 m) absorbs **water**. Diseases: gastritis, constipation, typhoid, diarrhoea (dehydration).",
 ],
  "images": [(FIG + "g11c6_digestion.png", "Digestion along the gut")]},
 {"heading": "2. Respiration", "points": [
   "Breathing in: intercostal muscles and **diaphragm contract**, chest volume up, air in. Breathing out: they relax.",
   "Nose warms, moistens and filters air (mucus, **cilia**). Gas exchange by **diffusion** in the **alveoli** (thin, moist, large area, many capillaries).",
   "Aerobic: complete breakdown, much energy, stored as **ATP**. Yeast: **alcohol fermentation**. Muscles: **lactic acid** (cramp).",
   "Diseases: cold (virus), pneumonia, asthma (allergens), bronchitis, **tuberculosis** (bacterium), silicosis, asbestosis. Smoking: **CO** blocks haemoglobin; nicotine raises heart rate.",
 ],
  "equations": [{"lhs": "Aerobic", "rhs": "C6H12O6 + 6O2 \u2192 6CO2 + 6H2O + energy"}]},
 {"heading": "3. Excretion", "points": [
   "**Excretion** removes metabolic wastes (CO2, urea, uric acid, salts, water). Faeces are not excretory (undigested food).",
   "Urinary system: kidneys \u2192 ureters \u2192 bladder \u2192 urethra. Unit: **[[nephron]]** (about 1 million per kidney).",
   "**Ultrafiltration** in the glomerulus (efferent arteriole narrower \u2192 high pressure); no proteins or cells in filtrate.",
   "**Selective reabsorption**: all glucose, amino acids, vitamins, about 90% of water. **Secretion**: H+, K+, NH4+, creatinine, drugs.",
   "Disorders: renal failure (**dialysis**, transplant), nephritis, kidney stones (calcium oxalate; **lithotripsy**).",
 ]},
 {"heading": "4. Blood", "points": [
   "**Plasma** (92% water) + corpuscles. **RBC**: no nucleus, biconcave, **haemoglobin**, 5 million per mm^{3}, live 120 days.",
   "**WBC**: 4 000\u201311 000 per mm^{3}; phagocytosis and antibodies. **Platelets**: 150 000\u2013400 000 per mm^{3}; clotting (fall in dengue).",
   "All are made in **red bone marrow**.",
 ]},
 {"heading": "5. Heart and Circulation", "points": [
   "Four chambers; **left ventricle** has the thickest wall. Valves keep one-way flow ('lub' = AV valves close, 'dup' = semilunar valves close).",
   "**Double circulation**: pulmonary (heart\u2013lungs) and systemic (heart\u2013body).",
   "Heart rate about **72 per minute**; **ECG** records heart activity; normal BP about **120/80 mmHg**.",
   "**Lymphatic system** returns tissue fluid; lymph nodes destroy pathogens.",
   "Disorders: **atheroma** (LDL), angina, **hypertension**, hypotension, **thrombosis** (stroke, heart attack).",
 ],
  "images": [(FIG + "g11c6_circulation.png", "Double circulation")]},
 {"heading": "6. Nervous Coordination", "points": [
   "Stimulus \u2192 **receptor** \u2192 nerves \u2192 **effector** (muscle or gland) \u2192 response.",
   "CNS = brain + spinal cord, protected by skull, vertebrae, meninges and **cerebrospinal fluid**.",
   "**Cerebrum**: thinking, senses, voluntary movement. **Cerebellum**: balance and coordination. **Medulla**: heartbeat, breathing, coughing, vomiting.",
   "**Reflex action**: fast and automatic; sensory \u2192 relay \u2192 motor neuron. Autonomic: **sympathetic** (fight or flight) vs parasympathetic.",
 ],
  "images": [(FIG + "g11c6_reflex.png", "The reflex arc")]},
 {"heading": "7. Hormones and Homeostasis", "points": [
   "Endocrine (ductless) glands release **hormones** into blood; small amounts act on target organs.",
   "Blood glucose 80\u2013120 mg/100 ml: **insulin** (beta cells) lowers it; **glucagon** (alpha cells) raises it. Lack of insulin \u2192 **diabetes**.",
   "Body temperature 37 \u00b0C, controlled by the **hypothalamus**: cold \u2192 vessels narrow, less sweat, hair erect, shivering; hot \u2192 vessels dilate, more sweat.",
   "Water balance: low water \u2192 pituitary releases **ADH** \u2192 more water reabsorbed in the kidney.",
 ]},
]
if __name__ == "__main__":
    build_notes_twocol(meta, intro, sections, sys.argv[1])
