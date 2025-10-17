# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs17/"

meta = {"book": "Grade 10 Science \u2014 Part II",
        "chapter": "Chapter 17: Rate of Reactions",
        "strands": "Chemistry"}

intro = ("The **rate of a reaction** is how much change happens in unit time. Reactions go faster when "
         "reactant particles **collide more often** \u2014 which four key factors control.")

sections = [
 {"heading":"1. Rate of Reaction","points":[
   "**[[Rate of reaction]]** = the amount of change in **unit time**.",
   "Measured as the **reactants used up** (or **products formed**) per unit time.",
   "Found by measuring the amount of change in a given **time**, or the **time** for a given amount of change.",
   "Reactions vary: **fast** (cracker blast, Zn + acid) to **slow** (rusting, ripening, digestion).",
 ],
 "equations":[{"lhs":"Rate","num":"amount of change","den":"time taken"}]},
 {"heading":"2. Collision Theory","points":[
   "For a reaction, reactant particles must **collide** to break old bonds and form new ones.",
   "Anything that increases the **number of collisions per unit time** increases the rate.",
 ]},
 {"heading":"3. Surface Area","points":[
   "A solid reacts on its **surface**; breaking it into **powder** gives a **larger surface area**.",
   "Activity 17.1: CaCO3 **powder** reacts faster than **chips** with acid.",
   "Bigger surface \u2192 more collisions \u2192 **faster** reaction (split firewood, chew food).",
 ],
 "images":[(FIG+"rt_collisions.png","Surface area & collisions")]},
 {"heading":"4. Temperature","points":[
   "A **higher temperature** makes the reaction **faster** (Activity 17.2 \u2014 heated tube decolourises first).",
   "Hotter particles have more **kinetic energy**, so they collide **more often**.",
   "Lower temperature slows reactions \u2014 why a **fridge/freezer** preserves food.",
 ]},
 {"heading":"5. Concentration & Pressure","points":[
   "A **higher concentration** gives more particles per unit volume \u2192 more collisions \u2192 **faster** (Activity 17.3).",
   "For **gaseous** reactants, increasing the **pressure** (smaller volume) speeds the reaction the same way.",
 ]},
 {"heading":"6. Catalysts & Summary","points":[
   "A **[[catalyst]]** speeds up a reaction **without being used up** (e.g. **MnO2** on H2O2 in Activity 17.4).",
   "A substance that **slows** a reaction is an **[[inhibitor]]**.",
   "The four factors \u2014 **surface area, temperature, concentration/pressure, catalyst** \u2014 all work by changing the number of collisions.",
 ],
 "images":[(FIG+"rt_factors.png","Factors affecting rate")]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
