# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs3/"

meta = {"book": "Grade 10 Science \u2014 Part I",
        "chapter": "Chapter 3: Structure of Matter",
        "strands": "Chemistry"}

intro = ("Matter is made of **atoms**. An atom has a tiny positive **nucleus** (protons + neutrons) "
         "with **electrons** in shells around it. The **periodic table** arranges elements by atomic "
         "number and electronic configuration.")

sections = [
 {"heading":"1. Sub-atomic Particles","points":[
   "**Proton** +1 charge (in nucleus); **Neutron** 0 charge (in nucleus); **Electron** \u22121 charge (in shells).",
   "Electron mass \u2248 [[1/1840 of a proton]] \u2014 so almost all the atom's mass is in the nucleus.",
   "In a neutral atom: **number of protons = number of electrons**.",
 ],
 "images":[(FIG+"a_bohr_na.png","Sodium atom: nucleus + shells (2, 8, 1)")]},
 {"heading":"2. Atomic Number & Mass Number","points":[
   "**Atomic number (Z)** = number of protons (unique to each element).",
   "**Mass number (A)** = protons + neutrons.",
   "**Number of neutrons = A \u2212 Z**.",
   "Notation: A on top-left, Z on bottom-left of the symbol.",
 ],
 "images":[(FIG+"a_az.png","Standard A/Z notation of sodium")]},
 {"heading":"3. Energy Levels & Configuration","points":[
   "Shells (energy levels): **K, L, M, N** hold a maximum of **[[2, 8, 18, 32]]** electrons.",
   "The last (outer) occupied shell holds a **maximum of 8**.",
   "**Electronic configuration** = how electrons fill the shells, e.g. Na = **2, 8, 1**.",
 ]},
 {"heading":"4. The Periodic Table","points":[
   "First proposed by **Mendeleev**; modern table is based on **atomic number + configuration**.",
   "**Periods** = horizontal rows = **number of shells** with electrons.",
   "**Groups** = vertical columns = **number of valence (outer) electrons**.",
   "Find position: Mg (2,8,2) \u2192 [[Period 3, Group II]]; K (2,8,8,1) \u2192 [[Period 4, Group I]].",
 ]},
 {"heading":"5. Isotopes","points":[
   "**Isotopes** = atoms of the same element with **different mass numbers** (same protons, different neutrons).",
   "Hydrogen: **protium (0n), deuterium (1n), tritium (2n)**.",
   "Chlorine: **Cl-35 (75%)** and **Cl-37 (25%)** \u2014 percentage abundance.",
 ],
 "images":[(FIG+"a_isotopes.png","Isotopes of hydrogen: same protons, different neutrons")]},
 {"heading":"6. Periodic Trends","points":[
   "**First ionisation energy** = energy to remove 1 electron from a gaseous atom (per mole).",
   "Across a period \u2192 ionisation energy & electronegativity **[[increase]]**.",
   "Down a group \u2192 ionisation energy & electronegativity **[[decrease]]**.",
   "**Fluorine** has the highest electronegativity (Pauling scale); noble gases are not assigned.",
 ]},
 {"heading":"7. Metals, Non-metals, Metalloids","points":[
   "**Metals**: lustrous, sonorous, malleable & ductile, good conductors; form **positive ions** & **basic oxides**.",
   "**Non-metals**: dull, brittle, poor conductors (except graphite); form **negative ions** & **acidic oxides**.",
   "**Metalloids** (Si, B): properties in between.",
   "Sodium stored in **kerosene**, floats on water; Magnesium burns with a **white flame**.",
 ]},
 {"heading":"8. Oxides Across a Period","points":[
   "Left \u2192 right across Period 3: oxides go **basic \u2192 amphoteric \u2192 acidic**.",
   "Na2O strongly basic \u2026 Al2O3 **amphoteric** \u2026 Cl2O7 very strongly acidic.",
   "So across a period: **basicity decreases, acidity increases**.",
 ]},
 {"heading":"9. Valency & Chemical Formulae","points":[
   "**Valency** = combining power of an atom (relative to hydrogen) = number of valence electrons lost/gained/shared.",
   "Valencies: H 1, O 2, N 3, C 4, Na 1, Mg 2, Al 3, Ca 2.",
   "Write a formula by **crossing over the valencies**: Ca(2) + Cl(1) \u2192 **CaCl2**; Mg(2) + N(3) \u2192 **Mg3N2**.",
   "**Radicals** (polyatomic ions): NH4+ , NO3- , OH- , CO3 2- , SO4 2- , PO4 3- \u2014 bracket them if more than one, e.g. **(NH4)3PO4**.",
 ]},
 {"heading":"Matter at a Glance","points":[
   "Matter = **pure substances** (elements, compounds) + **mixtures** (homogeneous, heterogeneous).",
 ],
 "images":[(FIG+"a_matter.png","Classification of matter")]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
