# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs15/"

meta = {"book": "Grade 10 Science \u2014 Part II",
        "chapter": "Chapter 15: Hydrostatic Pressure & its Applications",
        "strands": "Physics"}

intro = ("**Pressure** is the perpendicular force on unit area. Solids, liquids and gases all exert pressure; "
         "liquids follow **P = h\u03c1g**, and immersed objects feel an **upthrust**.")

sections = [
 {"heading":"1. Pressure","points":[
   "**[[Pressure]]** = perpendicular force \u00f7 area. Unit: **pascal (Pa) = N/m\u00b2** (after Blaise Pascal).",
   "Pressure is a **scalar**. The same force over a **smaller area** gives a **larger pressure** (sharp knife, needle).",
 ],
 "equations":[{"lhs":"Pressure (P)","num":"Force (F)","den":"Area (A)"},
              {"lhs":"P","rhs":"400 / 0.2 = 2000 Pa","trail":"(example)"}]},
 {"heading":"2. Hydrostatic Pressure","points":[
   "Liquid pressure acts in **every direction** and **increases with depth**.",
   "At the **same level** the pressure is **equal**; it depends only on the **vertical height** (and density), not the shape.",
   "**P = h\u03c1g** \u2014 h = height, \u03c1 = density, g = gravity.",
 ],
 "equations":[{"lhs":"P","rhs":"h \u03c1 g"},
              {"lhs":"P","rhs":"1.5 \u00d7 1000 \u00d7 10 = 15 000 Pa","trail":"(1.5 m deep)"}],
 "images":[(FIG+"pr_depth.png","Pressure increases with depth")]},
 {"heading":"3. Transmission of Pressure","points":[
   "Liquids are **incompressible**, so an applied pressure is **transmitted equally** (Pascal's principle).",
   "A **hydraulic press** multiplies force: 20 N on a small piston (10 cm\u00b2) gives 2 N/cm\u00b2, which on a 200 cm\u00b2 piston gives **400 N**.",
   "Uses: **hydraulic jack, vehicle hoist, car brakes** (master \u2192 slave cylinder).",
 ],
 "images":[(FIG+"pr_hydraulic.png","Hydraulic force multiplication")]},
 {"heading":"4. Gas & Atmospheric Pressure","points":[
   "Gases exert pressure by their weight or when **compressed** (U-tube + balloon activity).",
   "**Atmospheric pressure** = weight of the air column; first measured by **Torricelli**.",
   "A **mercury barometer** reads **76 cm Hg** at sea level, with a **vacuum** above the column (\u2248 103 360 Pa).",
   "Pressure **decreases with altitude** (Everest \u2248 25 cm Hg). The **aneroid barometer** uses an evacuated metal cavity (no liquid).",
   "Uses: drinking **straw**, **siphon**, **rubber sucker**.",
 ],
 "images":[(FIG+"pr_barometer.png","Mercury barometer")]},
 {"heading":"5. Floatation & Upthrust","points":[
   "A fluid exerts an upward **[[upthrust]]** on an immersed object, so it seems lighter in water.",
   "**[[Archimedes' principle]]:** upthrust = weight of the fluid **displaced**.",
   "**Law of floatation:** a floating object displaces its own weight of liquid.",
   "If upthrust **< weight** \u2192 sinks; **= weight** \u2192 floats fully submerged; **> weight** \u2192 floats partly submerged.",
   "A **hydrometer** uses this to measure a liquid's density (sinks less in a dense liquid).",
 ],
 "equations":[{"lhs":"Upthrust","rhs":"weight in air \u2212 apparent weight"}],
 "images":[(FIG+"pr_upthrust.png","Upthrust & Archimedes")]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
