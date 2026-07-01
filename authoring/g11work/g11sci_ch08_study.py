# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11c8') + '/'
meta = {"book": "Grade 11 Science — Part I", "chapter": "Chapter 8: Heat Changes in Chemical Reactions", "strands": "Chemistry"}
intro = ("Every chemical reaction involves a **heat change**. A temperature rise means heat is **released**; a fall means heat is **absorbed**. "
         "The temperature change is a measure of the heat change.")
sections = [
 {"heading": "1. Exothermic Reactions", "points": [
   "**[[Exothermic]]**: heat is given out to the surroundings; the mixture gets **warmer**.",
   "Products have **less energy** than reactants.",
   "Examples: Mg + 2HCl → MgCl2 + H2 + heat; dissolving NaOH; **combustion** of coal, biogas (methane), petrol; **neutralisation**; **respiration**; quicklime + water → slaked lime; sodium + water.",
 ]},
 {"heading": "2. Endothermic Reactions", "points": [
   "**[[Endothermic]]**: heat is absorbed from the surroundings; the mixture gets **colder**.",
   "Products have **more energy** than reactants.",
   "Examples: citric acid + sodium bicarbonate; dissolving NH4Cl or urea; **photosynthesis**; **thermal decomposition** (limestone → quicklime + CO2).",
 ],
  "images": [(FIG + "g11c8_levels.png", "Energy level diagrams")]},
 {"heading": "3. Measuring the Heat Change", "points": [
   "m = mass of solution (100 cm^{3} ≈ **0.1 kg**); c = specific heat capacity (water **4200 J kg^{-1} °C^{-1}**); θ = temperature change.",
   "Use a **polystyrene cup** (insulator) and **stir**; if starting temperatures differ, use their **mean**.",
   "Assumptions: solution has the density and specific heat capacity of water; no heat is lost.",
 ],
  "equations": [{"lhs": "Q", "rhs": "m × c × θ"}, {"lhs": "Heat per mole", "num": "Q", "den": "moles reacted"}]},
 {"heading": "4. Worked Example: NaOH + HCl", "points": [
   "50 cm^{3} of 2 mol dm^{-3} NaOH + 50 cm^{3} of 2 mol dm^{-3} HCl; θ = 10 °C.",
   "Q = 0.1 × 4200 × 10 = **4200 J**.",
   "Moles = 2 × 0.05 = **0.1 mol**, so heat of reaction = 4200 / 0.1 = **42 kJ mol^{-1}** (experimental; heat losses make it low).",
   "The **physical states** must be stated: NaOH(s) gives a different value from NaOH(aq).",
 ],
  "equations": [{"lhs": "n", "rhs": "C × V", "trail": "(mol dm^{-3} × dm^{3})"}]},
]
if __name__ == "__main__":
    build_notes_twocol(meta, intro, sections, sys.argv[1])
