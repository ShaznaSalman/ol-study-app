# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs5/"

meta = {"book": "Grade 10 Science \u2014 Part I",
        "chapter": "Chapter 5: Friction",
        "strands": "Physics"}

intro = ("**Friction** is a resistive force between surfaces in contact that always **opposes motion** "
         "(or the tendency to move). It can be **static, limiting** or **dynamic**, and has both useful "
         "and harmful effects.")

sections = [
 {"heading":"1. Nature of Friction","points":[
   "**Friction** = a force between two surfaces in contact that **opposes relative motion** (or the tendency to move).",
   "It makes moving objects slow down and stop; a smoother surface \u2192 object travels farther.",
   "Friction is **self-adjusting**: it grows to balance the applied force, up to a maximum.",
   "Energy lost to friction appears as **[[heat]]**.",
 ],
 "images":[(FIG+"fr_forces.png","Forces on a block: friction opposes the motion")]},
 {"heading":"2. Static, Limiting & Dynamic","points":[
   "**Static friction** \u2014 acts **before** the body moves; equal and opposite to the applied force.",
   "**Limiting friction** \u2014 the **maximum** friction, just as the body begins to move.",
   "**Dynamic friction** \u2014 acts while the body is **moving**; slightly **less** than limiting friction.",
   "Order: static (grows) \u2192 [[limiting (max)]] \u2192 dynamic (a bit lower).",
 ],
 "images":[(FIG+"fr_graph.png","Friction vs applied force")]},
 {"heading":"3. Factors Affecting Limiting Friction","points":[
   "**Depends on** the **nature (roughness)** of the contact surfaces \u2014 rougher \u2192 more friction.",
   "**Depends on** the **normal reaction (R)** \u2014 heavier \u2192 more friction. On a flat surface **R = weight**.",
   "**Does NOT depend on** the **[[surface area]]** of contact.",
 ]},
 {"heading":"4. Reducing Friction (Harmful Effects)","points":[
   "Harmful effects: **energy loss as heat**, rise in temperature, and **wear** of machine parts.",
   "Reduce it by: **polishing** surfaces, using **lubricants** (graphite, oil, grease), and **ball bearings** (rolling).",
 ]},
 {"heading":"5. Uses of Friction (Advantages)","points":[
   "Lets us **walk**, grip and hold things (little friction \u2192 we slip on wet/oily floors).",
   "**Tyre grooves** increase grip and channel away water (worn tyres \u2192 skid on wet roads).",
   "**Brakes** stop vehicles \u2014 friction between pads and the rim/disc.",
   "**Coir ropes** hold because of friction between the fibres.",
 ]},
 {"heading":"Key Points to Remember","points":[
   "Friction **always opposes motion**.",
   "Limiting friction depends on **surface nature + normal reaction**, NOT on area.",
   "Dynamic friction **< limiting friction**.",
   "Friction is sometimes a **help** (walking, braking, grip) and sometimes a **nuisance** (heat, wear).",
 ]},
 {"heading":"Key Relationships","equations":[
   {"lhs":"Normal reaction, R","rhs":"W  (weight, on a flat surface)"},
   {"lhs":"Limiting friction","rhs":"∝ normal reaction R","trail":"(rougher surfaces → more)"},
   {"lhs":"dynamic friction","rhs":"< limiting friction"},
 ]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
