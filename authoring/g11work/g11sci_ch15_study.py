# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11c15') + '/'
meta = {"book": "Grade 11 Science — Part II", "chapter": "Chapter 15: Biosphere", "strands": "Biology"}
intro = ("The **environment** is the physical (soil, water, air) and biological components that interact. Their balanced relationship is the **[[environmental equilibrium]]**, now upset by human activity.")
sections = [
 {"heading": "1. Organisational Levels", "points": [
   "**Individual** → **population** (one species, one place, one time) → **community** (many populations) → **ecosystem** (communities + non-living part) → **[[biosphere]]**.",
   "**Species**: similar organisms that interbreed naturally to give fertile offspring.",
   "Biosphere = lithosphere + hydrosphere (about 70% of the surface is water) + atmosphere, where life exists.",
 ]},
 {"heading": "2. Population Growth", "points": [
   "**Population density** = number per unit area (Sri Lanka 2014: about 329 km^{-2}).",
   "Size changes by **births** and **immigration** (increase) and **deaths** and **emigration** (decrease).",
   "Natural populations give an **S-shaped (sigmoid)** curve: lag, log (exponential), decline, stationary phases.",
   "At the **[[carrying capacity]]** births = deaths (dynamic equilibrium). Human population is still **J-shaped** (exponential).",
 ],
  "images": [(FIG + "g11c15_growth.png", "Phases of a sigmoid growth curve")]},
 {"heading": "3. Food Chains, Webs and Pyramids", "points": [
   "**Producers** (autotrophs: photo- and chemo-autotrophs) → **primary consumers** (herbivores) → **secondary consumers** (carnivores/omnivores). **Decomposers** (bacteria, fungi) recycle dead matter.",
   "Linked food chains form a **food web**; each link is a **trophic level**; usually fewer than five.",
   "Pyramids of **number** (upright or inverted), **biomass** (g m^{-2} yr^{-1}, usually upright) and **energy** (kJ m^{-2} yr^{-1}, **always upright**).",
   "Only about **[[10%]]** of energy passes to the next level; 90% is lost as heat, so short food chains are more efficient.",
 ],
  "images": [(FIG + "g11c15_pyramid.png", "Energy pyramid")]},
 {"heading": "4. Biogeochemical Cycles", "points": [
   "**Carbon**: fixed by **photosynthesis**; released by respiration, decomposition and burning fossil fuels.",
   "**Nitrogen fixation**: bacteria (**Azotobacter**, **Rhizobium** in legume nodules), **lightning**, industry (fertiliser).",
   "**Nitrification**: ammonium → nitrite (**Nitrosomonas**) → nitrate (**Nitrobacter**). **Ammonification** by decomposers. **Denitrification** (**Pseudomonas**, Thiobacillus) returns N2 to air.",
 ]},
 {"heading": "5. Pollutants", "points": [
   "**Agrochemicals**: fertilisers and pesticides (weedicides, insecticides, fungicides). **LD50** = dose that kills 50% of a pest population.",
   "**Greenhouse gases**: CO2, CH4, water vapour, ozone, **CFC** → **global warming**.",
   "**Heavy metals**: Pb (old petrol, batteries), Hg (thermometers, CFL bulbs), Cd (pigments), As (agrochemicals), Cr (paints, cement).",
   "SO2 and NO2 dissolve to form **[[acid rain]]** (natural rain pH about 5.6): H2SO3 → H2SO4 and HNO3.",
   "**E-waste**, nuclear waste (U, Pu), food additives (**E-numbers**), detergents (**detergent swans**), cosmetics, paints, **POPs** (the **dirty dozen**).",
 ]},
 {"heading": "6. Effects of Pollution", "points": [
   "**Ozone layer** (about 25 km up) absorbs UV; **CFC** (atomic Cl) and NO destroy it → skin cancer, cataract.",
   "**Photochemical smog**: NOx + hydrocarbons + sunlight → ozone, PAN; irritates eyes and lungs.",
   "**[[Bioaccumulation]]**: DDT, PCB, Hg concentrate up food chains. **Eutrophication**: nutrients → algal bloom → O2 falls → fish die.",
   "Indirect: habitat loss (human–elephant conflict), **desertification**, loss of biodiversity, **invasive species** (Giant Mimosa, Lantana, Trout, Andara).",
 ]},
 {"heading": "7. Lifestyle and Disease", "points": [
   "Industrialisation, urbanisation, commercial agriculture and irrigation change lifestyles.",
   "**Non-contagious diseases**: diabetes (insulin from beta cells of the pancreas), cancer, heart disease, asthma, gastritis, cataract.",
   "**CKD** (chronic kidney disease) in farming areas: linked to agrochemicals, hard water, heavy metals (Cd, Pb, As); drink 3.5–4.5 L of clean water daily.",
 ]},
 {"heading": "8. Sustainable Development", "points": [
   "**[[Sustainable development]]**: using resources wisely so future generations can also use them.",
   "**Multiple cropping**, **biological pest control** (Dimokia javanica vs coconut caterpillar), **organic fertiliser**, reforestation, traditional paddy varieties and tanks (bund, sluice, Bisokotuwa, Ralapanawa).",
   "**Carbon footprint** (CO2 released by an activity), **water footprint**, **food mile** (distance food travels; keep it short).",
   "**4R**: Reduce, Reuse, Recycle, Replace. Energy efficiency, windows on north and south walls.",
   "**Montreal protocol** (ozone) and **Kyoto protocol** (greenhouse gases); Central Environmental Authority.",
 ]},
]
if __name__ == "__main__":
    build_notes_twocol(meta, intro, sections, sys.argv[1])
