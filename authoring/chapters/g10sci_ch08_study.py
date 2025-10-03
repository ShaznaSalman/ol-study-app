# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs8/"

meta = {"book": "Grade 10 Science \u2014 Part I",
        "chapter": "Chapter 8: Characteristics of Organisms",
        "strands": "Biology"}

intro = ("Living things share **eight characteristics**: cellular organization, nutrition, respiration, "
         "irritability & co-ordination, excretion, movement, reproduction, and growth & development.")

sections = [
 {"heading":"1. Cellular Organization","points":[
   "The **cell** is the basic unit of life.",
   "Order: **[[cell \u2192 tissue \u2192 organ \u2192 system \u2192 organism]]**.",
   "Unicellular organisms (Amoeba, Euglena) show **organelle-level** organisation.",
 ],
 "images":[(FIG+"org_levels.png","Levels of organisation")]},
 {"heading":"2. Nutrition","points":[
   "**Nutrition** = obtaining energy and materials to maintain life.",
   "**Autotrophs** make their own food: **photoautotrophs** (light, most plants), **chemoautotrophs** (chemicals, most bacteria).",
   "**Heterotrophs** (animals) depend on food made by others.",
   "**Photosynthesis** happens in the **chloroplast** using chlorophyll.",
 ],
 "images":[(FIG+"photosynthesis.png","Photosynthesis")]},
 {"heading":"3. Respiration","points":[
   "**Cellular respiration** = releasing energy from food inside the cell.",
   "Oxygen is **taken in** (inspiration); carbon dioxide is **given out** (expiration).",
   "In the experiment, respired CO2 turns **lime water milky**; **KOH** absorbs CO2.",
 ]},
 {"heading":"4. Irritability & Co-ordination","points":[
   "**Stimulus** = a change strong enough to cause a **response**.",
   "**Irritability** = ability to respond; **co-ordination** = organs working together (**nerves, muscles, hormones**).",
   "Mimosa folds on **touch**; Thora/Tamarind fold at **night (light)**.",
 ]},
 {"heading":"5. Excretion","points":[
   "**Excretion** = removal of **metabolic waste**.",
   "Main wastes: **urea, salts, CO2, water**; human nitrogenous waste \u2192 **kidney**.",
   "**Metabolism** = anabolism (build up, store energy) + catabolism (break down, release energy).",
 ]},
 {"heading":"6. Movement, Reproduction, Growth","points":[
   "**Movement**: unicellular use **cilia / flagella / pseudopodia**; multicellular use **muscles**. Shoot \u2192 light, root \u2192 gravity.",
   "**Reproduction**: **sexual** (gametes \u2192 zygote) or **asexual** (one parent, identical offspring).",
   "**Growth** = irreversible increase in dry mass; **development** = cells become specialised (differentiation).",
 ]},
 {"heading":"7. The Virus","points":[
   "A virus is **acellular** \u2014 seen only with an **electron microscope** (~1/1000 of a bacterium).",
   "Made of a **nucleic acid (DNA or RNA)** inside a **protein capsid**; has **no organelles**.",
   "Active only **inside a host cell**; its only living feature is **reproduction**.",
 ],
 "images":[(FIG+"virus.png","A virus (schematic)")]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
