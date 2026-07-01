# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11c10') + '/'
meta = {"book": "Grade 11 Science — Part II", "chapter": "Chapter 10: Power and Energy of Electric Appliances", "strands": "Physics"}
intro = ("**[[Power]]** is the rate of using electrical energy (watts). The energy used depends on the power and the **time**. "
         "Homes receive **230 V, 50 Hz AC** through a protected domestic circuit.")
sections = [
 {"heading": "1. Power and Energy", "points": [
   "Examples: 12 V, 2 A bulb → **24 W**; 2000 W oven on 230 V → I = 8.7 A.",
   "50 W headlamp for 1.5 h → E = 50 × 5400 = **270 000 J**; 6 V, 0.6 A for 5 min → **1080 J**.",
 ],
  "equations": [{"lhs": "P", "rhs": "V × I", "trail": "(W = V × A)"}, {"lhs": "E", "rhs": "P × t = V I t", "trail": "(J = W × s)"}]},
 {"heading": "2. Efficiency and Saving Energy", "points": [
   "**LED** bulbs give the same light for the least power and last longest (high initial cost).",
   "Efficient: **immersion heater**, rice cooker, **microwave** (heat made inside food), **induction cooker**; LED-LCD TVs; table fans.",
   "If 40% is lost as heat, efficiency = **60%**. Iron all clothes at once; switch off unused lights.",
 ]},
 {"heading": "3. The Grid and Domestic Circuit", "points": [
   "Power stations → **step-up** to 132 or 220 kV → sub-stations 33 or 11 kV → **230 V** to homes.",
   "Order: **overload breaker** (~40 A, or service fuse of lead-tin) → **meter** (kWh) → **isolator** (30 A, double pole) → **[[RCCB]]** → **distribution box** with **MCBs**.",
   "**RCCB** trips at about **35 mA** leakage (or about 30 A): protects **people** from shock; works by electromagnetic induction; test it often.",
   "**MCBs/fuses** protect **cables** from overheating: 6 A lighting circuits, 13 A socket circuits (old fuses 5 A and 15 A).",
 ],
  "images": [(FIG + "g11c10_circuit.png", "Layout of a domestic circuit")]},
 {"heading": "4. Wiring and Earthing", "points": [
   "Neutral is earthed (≈ 0 V); **live** is at 230 V. 50 mA through the body is a major shock; **100 mA can kill**.",
   "Colours: **live brown**, **neutral blue**, **earth green** (old: red and black).",
   "Switches and fuses in the **live** wire. Bulbs and sockets in **parallel**. 1 mm^{2} cable for 6 A; 1.5 mm^{2} (7-strand) for 13 A; ring circuits.",
   "**Three-pin plug**: large pin = earth, connected to the metal case → leakage trips the RCCB. Two-pin plugs only for plastic-cased appliances.",
   "Safety: rubber mat when ironing; dry hands; switch off mains before changing bathroom bulbs; unplug during lightning; no wires in sockets; do not overload multi-plugs.",
 ]},
 {"heading": "5. Kilowatt Hours and Bills", "points": [
   "**[[1 kWh]]** = energy used by a **1 kW** appliance in **1 hour** = **3.6 × 10^{6} J** = 1 unit.",
   "Example: four 100 W bulbs × 3 h + five 60 W bulbs × 4 h = 2.4 kWh/day → **72 kWh** in 30 days.",
   "Bill: 60 units × Rs. 7.50 + 15 units × Rs. 10.00 = **Rs. 600** for 75 units.",
 ],
  "equations": [{"lhs": "Energy (kWh)", "rhs": "power (kW) × time (h)"}]},
]
if __name__ == "__main__":
    build_notes_twocol(meta, intro, sections, sys.argv[1])
