# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs7/"

meta = {"book": "Grade 10 Science \u2014 Part I",
        "chapter": "Chapter 7: Quantification of Elements and Compounds",
        "strands": "Chemistry"}

intro = ("Atoms are far too light to weigh in grams, so we use **relative masses** (compared with 1/12 "
         "of a carbon-12 atom). The **mole** counts particles: one mole = **6.022 \u00d7 10\u00b2\u00b3** of them.")

sections = [
 {"heading":"1. Relative Atomic Mass (Ar)","points":[
   "**Ar** = how many times an atom is heavier than **1/12 of a carbon-12 atom**.",
   "It has **no units**. Carbon-12 is exactly **12**.",
   "Common values: H 1, C 12, N 14, O 16, Na 23, Mg 24, S 32, Cl 35.5, K 39, Ca 40.",
 ]},
 {"heading":"2. Relative Molecular / Formula Mass (Mr)","points":[
   "**Mr** = the **sum of the Ar** of all the atoms in a molecule (no units).",
   "e.g. H2O = 2(1)+16 = **18**; CO2 = 12+2(16) = **44**; glucose C6H12O6 = **180**.",
   "For ionic lattices (e.g. NaCl), use the **relative formula mass**: NaCl = **58.5**.",
 ]},
 {"heading":"3. The Avogadro Constant","points":[
   "A mass equal to Ar (or Mr) in grams always contains the **same number of particles**.",
   "That number is the **Avogadro constant, L = [[6.022 \u00d7 10\u00b2\u00b3]]**.",
 ],
 "images":[(FIG+"mole_concept.png","1 mole of any substance = 6.022 \u00d7 10\u00b2\u00b3 particles")]},
 {"heading":"4. The Mole & Molar Mass","points":[
   "The **mole** = the SI unit for amount of substance = **6.022 \u00d7 10\u00b2\u00b3** particles.",
   "1 mol of atoms = **Ar in grams**; 1 mol of molecules = **Mr in grams**.",
   "**Molar mass** = mass of one mole; unit **g mol^{-1}** (this one DOES have a unit).",
 ]},
 {"heading":"5. The Mole Formula","points":[
   "Use the triangle: cover the quantity you want.",
 ],
 "equations":[
   {"lhs":"n (moles)","num":"m (mass)","den":"M (molar mass)"},
   {"lhs":"m","rhs":"n \u00d7 M"},
   {"lhs":"M","num":"m","den":"n"},
   {"lhs":"particles","rhs":"n \u00d7 6.022 \u00d7 10\u00b2\u00b3"},
 ],
 "images":[(FIG+"mole_triangle.png","The m, n, M triangle")]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
