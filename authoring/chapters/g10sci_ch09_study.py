# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs9/"

meta = {"book": "Grade 10 Science \u2014 Part I",
        "chapter": "Chapter 9: Resultant Force",
        "strands": "Physics"}

intro = ("The **resultant force** is the single force that gives the same result as several forces acting together. "
         "How you combine forces depends on their **directions** and whether they share the same **line of action**.")

sections = [
 {"heading":"1. What is a Resultant Force?","points":[
   "When many forces act on a body, the **[[resultant (net) force]]** is the single force that would give exactly the same effect.",
   "Pushing a stalled car: one person may fail, but **more people pushing the same way** combine into a larger force that moves it.",
   "To get the **biggest resultant**, apply all forces in the **same direction**. Forces in scattered directions are not used productively.",
 ]},
 {"heading":"2. Collinear Forces \u2014 Same Direction","points":[
   "**[[Collinear forces]]** share the same **line of action** (act along one straight line).",
   "Same direction \u2192 the resultant is their **sum**, in the **same direction**.",
   "Example: pulling a fishing net \u2014 many people pulling the same way add up (Activity 1: reading of A = B + C).",
 ],
 "equations":[{"lhs":"Resultant (R)","rhs":"F1 + F2","trail":"(same direction)"},
              {"lhs":"R","rhs":"8 N + 6 N = 14 N","trail":"(worked example)"}],
 "images":[(FIG+"rf_same.png","Same direction: forces add")]},
 {"heading":"3. Collinear Forces \u2014 Opposite Directions","points":[
   "Opposite directions \u2192 the resultant is their **difference**, in the **direction of the larger force**.",
   "**Equal and opposite** forces give a resultant of **zero** \u2192 the body is in **[[equilibrium]]** (does not move).",
   "Tug-of-war: the rope moves toward the **larger** pull (Activity 2 with the trolley).",
 ],
 "equations":[{"lhs":"R","rhs":"F1 \u2212 F2","trail":"(larger \u2212 smaller)"},
              {"lhs":"R","rhs":"5 N \u2212 2 N = 3 N","trail":"(worked example)"}],
 "images":[(FIG+"rf_opp.png","Opposite: forces subtract")]},
 {"heading":"4. Parallel Forces","points":[
   "**[[Parallel forces]]** are parallel but act along **different lines of action** (different points of the body).",
   "Same direction \u2192 the resultant is still their **sum** (Activity 3: wood strip, reading of C = A + B).",
   "Example: two people pushing a car at different points \u2014 150 N + 200 N = **350 N**.",
 ],
 "equations":[{"lhs":"R","rhs":"150 N + 200 N = 350 N","trail":"(parallel, same direction)"}],
 "images":[(FIG+"rf_parallel.png","Parallel: forces add")]},
 {"heading":"5. Inclined Forces & Summary","points":[
   "**[[Inclined forces]]** have lines of action **inclined** to each other \u2014 the body moves in a direction **between** the two forces.",
   "**Same direction** \u2192 add. **Opposite** \u2192 subtract (direction of larger). **Equal & opposite** \u2192 zero (equilibrium).",
   "A handy idea: a single **large force** can be replaced by **many small forces** acting in the same direction.",
   "Forces are measured with a **Newton balance**.",
 ]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
