# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11c14') + '/'
meta = {"book": "Grade 11 Science — Part II", "chapter": "Chapter 14: Hydrocarbons and Their Derivatives", "strands": "Chemistry"}
intro = ("**Organic compounds** contain carbon (not CO2, CO or carbonates). The simplest are **[[hydrocarbons]]** (C and H only), the basis of fuels and **polymers**.")
sections = [
 {"heading": "1. Testing for C and H", "points": [
   "Gases from a burning candle pass through **anhydrous CuSO4** (white → **blue**: water, so H present) and **lime water** (**milky**: CO2, so C present).",
 ]},
 {"heading": "2. Alkanes", "points": [
   "Only **single** C–C bonds; each C forms 4 bonds.",
   "CH4 **methane** (biogas, marsh gas), C2H6 **ethane**, C3H8 **propane**, C4H10 **butane**, C5H12 pentane, C8H18 **octane** (petrol).",
   "**LP gas** = propane + butane. Butane and pentane also have branched structures.",
   "Complete combustion → CO2 + H2O; incomplete → **CO** and **soot** (yellow, smoky flame).",
 ],
  "equations": [{"lhs": "Alkanes", "rhs": "C_{n}H_{2n+2}"}, {"lhs": "Methane", "rhs": "CH4 + 2O2 → CO2 + 2H2O"}],
  "images": [(FIG + "g11c14_structures.png", "Structures of methane, ethane and ethene")]},
 {"heading": "3. Alkenes and Ethene Derivatives", "points": [
   "**Alkenes** have a **C=C double bond**; more reactive than alkanes. Simplest: **ethene C2H4**.",
   "**Chloroethene** C2H3Cl (one H replaced by Cl) and **tetrafluoroethene** C2F4 (all H replaced by F).",
 ]},
 {"heading": "4. Polymers", "points": [
   "**[[Polymers]]**: huge molecules of many **monomers** joined by **polymerisation**; the **repeating unit** recurs along the chain (paper-clip model).",
   "Ethene → **polythene**; chloroethene → **PVC** (pipes); tetrafluoroethene → **Teflon** (non-stick pans); polystyrene → Styrofoam.",
 ],
  "images": [(FIG + "g11c14_polymer.png", "Polymerisation of ethene")]},
 {"heading": "5. Types of Polymers", "points": [
   "**Natural**: starch, cellulose, proteins, DNA, **rubber** (from **isoprene**). **Artificial** (plastics): polythene, PVC, nylon, Teflon.",
   "**Linear** vs **cross-linked**. **Vulcanisation**: rubber + sulphur → cross-links → harder, less elastic (tyres, tubes, battery cases).",
 ]},
 {"heading": "6. Polymers and the Environment", "points": [
   "Popular because cheap, light, easily moulded and coloured.",
   "Most are **non-biodegradable** and give **toxic gases** when burnt; manage by reduce, reuse, recycle; new **biodegradable** and **photodegradable** polymers.",
   "Synthetic fabrics do not absorb sweat; mixed with cotton or wool for comfort.",
 ]},
]
if __name__ == "__main__":
    build_notes_twocol(meta, intro, sections, sys.argv[1])
