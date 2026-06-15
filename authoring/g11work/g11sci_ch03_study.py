# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/Shazna Salman/OneDrive/Desktop/OL classes/ol-app/authoring/g11work/figs/figs_g11c3/"

meta = {"book": "Grade 11 Science \u2014 Part I", "chapter": "Chapter 3: Mixtures", "strands": "Chemistry"}

intro = ("A **[[mixture]]** is matter made of two or more components that are **not chemically combined** and can be "
         "**separated by physical methods**. Each component keeps its own properties.")

sections = [
 {"heading": "1. Types of Mixtures", "points": [
   "**[[Homogeneous]]** \u2014 uniform composition, colour, transparency and density throughout; also called a **solution** (salt water, sugar water, brass).",
   "**[[Heterogeneous]]** \u2014 composition varies from place to place (clay in water, fruit salad, cement mortar).",
   "Named by the states of the components: e.g. **oil + water** = liquid-liquid heterogeneous; **alcohol + water** = liquid-liquid homogeneous; **brass** (65% Cu, 35% Zn) = solid-solid homogeneous.",
 ]},
 {"heading": "2. Solute, Solvent and Solubility", "points": [
   "**Solute + solvent = solution**; the component in excess is the **[[solvent]]**.",
   "**[[Solubility]]** = mass of solute that dissolves in **100 g of solvent** at a given temperature.",
   "Factors: **temperature**, **nature of the solute**, **nature of the solvent**.",
   "**[[Like dissolves like]]**: polar in polar (ethanol, ammonia in water); non-polar in non-polar (grease, jak glue in kerosene).",
   "Polar organic: alcohol, acetone. Non-polar organic: hexane, benzene, CCl4. Polar inorganic: water, ammonia, HCl. Non-polar inorganic: CS2, liquid CO2.",
 ]},
 {"heading": "3. Solubility of Gases", "points": [
   "Gas solubility **decreases as temperature rises** (bubbles when water is heated).",
   "Gas solubility **increases with pressure** (CO2 forced into soda water under high pressure).",
 ]},
 {"heading": "4. Composition as Fractions", "points": [
   "Fractions have **no units**; the fractions of all components add up to **1**.",
   "Percentage = fraction \u00d7 100; **ppm** = fraction \u00d7 1 000 000.",
   "Example: 40 g NaOH (1 mol) in 180 g water (10 mol) \u2192 mole fraction of NaOH = 1/11.",
 ],
  "equations": [{"lhs": "Mass fraction of A", "num": "mass of A", "den": "total mass of mixture"},
                {"lhs": "Volume fraction of A", "num": "volume of A", "den": "total volume"},
                {"lhs": "Mole fraction of A", "num": "moles of A", "den": "total moles"}]},
 {"heading": "5. Concentration", "points": [
   "**m/v** = mass of solute per unit volume (e.g. 5 g dm^{-3} in a saline-type solution).",
   "**[[Concentration]] (C)** = moles of solute per dm^{3} of solution, unit **mol dm^{-3}**.",
   "1 dm^{3} = 1000 cm^{3} = 1000 ml = 1 litre.",
   "Example: 18 g glucose (0.1 mol) in 250 cm^{3} \u2192 C = 0.1 / 0.25 = **0.4 mol dm^{-3}**.",
 ],
  "equations": [{"lhs": "C", "num": "n (mol)", "den": "V (dm^{3})"}, {"lhs": "n", "num": "mass (g)", "den": "molar mass"}]},
 {"heading": "6. Standard Solutions and Dilution", "points": [
   "A **[[standard solution]]** has an accurately known concentration; made in a **volumetric flask**.",
   "Steps: calculate mass \u2192 weigh accurately \u2192 transfer through funnel, washing in all traces \u2192 dissolve in 2/3 of the water \u2192 make up to the mark at eye level \u2192 mix.",
   "**Dilution** lowers concentration by adding solvent. Always **add acid to water** (strongly exothermic).",
 ]},
 {"heading": "7. Separation Methods", "points": [
   "**Mechanical**: winnowing and sifting (density), sieving (particle size), floating (dud seeds), magnetic separation (mineral sands).",
   "**Evaporation**: salt from sea water; gold from gold **amalgam** (mercury evaporates).",
   "**Filtration**: insoluble solid stays as **residue**; liquid passes as **filtrate**.",
   "**Crystallisation**: concentrating a saturated solution until crystals form (sugar, salt). **Recrystallisation**: dissolve hot, filter hot, cool \u2192 pure crystals.",
   "**Solvent extraction**: iodine moves from water into immiscible CCl4 (violet layer).",
 ]},
 {"heading": "8. Distillation and Chromatography", "points": [
   "**Simple distillation**: volatile liquid from non-volatile solutes (distilled water) using a **Liebig condenser**.",
   "**Fractional distillation**: several volatile liquids with different boiling points (crude oil, liquid air: N2 \u2212196 \u00b0C, O2 \u2212183 \u00b0C).",
   "**Steam distillation**: essential oils (cinnamon, citronella) distil with steam **below 100 \u00b0C** without decomposing.",
   "**[[Chromatography]]**: paper = stationary phase, solvent = mobile phase; components less attracted to the paper move further.",
 ],
  "images": [(FIG + "g11c3_tower.png", "Fractionating tower for crude oil")]},
 {"heading": "9. Salt Production in a Saltern", "points": [
   "Needs flat coastal land, clayey soil, dry hot sunny windy weather and little rain.",
   "Salts crystallise in order: **CaCO3 \u2192 CaSO4 \u2192 NaCl**; the remaining **[[bittern]]** contains MgCl2 and MgSO4.",
   "Salt is stored about **six months** so MgCl2 and MgSO4 absorb moisture and drain away (they make salt bitter and damp).",
 ],
  "images": [(FIG + "g11c3_saltern.png", "Stages in a saltern")]},
]

if __name__ == "__main__":
    build_notes_twocol(meta, intro, sections, sys.argv[1])
