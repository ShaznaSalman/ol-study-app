# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs19/"

meta = {"book": "Grade 10 Science \u2014 Part II",
        "chapter": "Chapter 19: Current Electricity",
        "strands": "Physics"}

intro = ("**Current** is a flow of charge. A **potential difference** drives it, **resistance** opposes it, "
         "and **Ohm's law (V = IR)** ties them together.")

sections = [
 {"heading":"1. Static & Current Electricity","points":[
   "**Static charges** sit on insulators and do not flow (rub a straw/comb to pick up paper).",
   "Atoms have **protons (+)**, **electrons (\u2212)** and **neutrons (0)**; only **electrons** move easily.",
   "Losing electrons \u2192 **positive**; gaining them \u2192 **negative**. Moving charges make an **[[electric current]]**.",
 ]},
 {"heading":"2. Current in Conductors","points":[
   "**Conductors** (metals) have **free electrons** that carry the current.",
   "Electrons flow from the **\u2212 to the + terminal**; **conventional current** is the opposite (+ to \u2212).",
   "Current is measured in **amperes (A)** with an **ammeter** connected **in series**.",
 ],
 "images":[(FIG+"ce_circuit.png","A simple circuit")]},
 {"heading":"3. Potential Difference & EMF","points":[
   "**[[Potential difference]]** (voltage) is the electric 'pressure' that drives current; unit **volt (V)**.",
   "Measured by a **voltmeter** connected **across** (in parallel with) the component.",
   "**EMF** = the push a cell gives electrons; equals the terminal PD when **no current** is drawn.",
   "A current flows only when there is a **potential difference** across the conductor (Activity 19.2).",
 ]},
 {"heading":"4. Ohm's Law","points":[
   "**[[Ohm's law]]:** at constant temperature, current is **proportional** to voltage (I \u221d V).",
   "So **V / I = constant = resistance (R)**; unit **ohm (\u03a9)**. A V\u2013I graph is a **straight line**.",
   "**Ohm-meter** measures resistance.",
 ],
 "equations":[{"lhs":"Ohm's law","rhs":"V = I R"},
              {"lhs":"R","num":"V","den":"I","trail":"(unit: \u03a9)"}],
 "images":[(FIG+"ce_ohmgraph.png","Ohm's law graph")]},
 {"heading":"5. Resistance & Resistors","points":[
   "Resistance depends on **length** (\u2191 length \u2192 \u2191 R), **cross-section** (\u2191 area \u2192 \u2193 R) and the **material** (resistivity).",
   "A **[[resistor]]** controls current \u2014 bigger R gives a smaller current (dimmer bulb).",
   "Types: **fixed**, **variable** (rheostat), and **LDR** (low R in light, high R in dark).",
   "**Colour code** (4 bands): first two = digits, third = \u00d7 power of ten, fourth = tolerance.",
 ]},
 {"heading":"6. Combining Resistors","points":[
   "**Series:** same current; **R = R1 + R2 + R3** (e.g. 10 + 2 = 12 \u03a9).",
   "**Parallel:** current divides; **1/R = 1/R1 + 1/R2 + 1/R3** (e.g. 12 \u03a9 \u2225 6 \u03a9 = 4 \u03a9).",
   "The parallel equivalent is always **smaller** than the smallest resistor.",
   "Safety: a shock needs a **complete circuit** and a **voltage difference** between two contact points.",
 ],
 "images":[(FIG+"ce_series_parallel.png","Series & parallel")]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
