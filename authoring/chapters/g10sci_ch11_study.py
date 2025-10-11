# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs11/"

meta = {"book": "Grade 10 Science \u2014 Part I",
        "chapter": "Chapter 11: Turning Effect of a Force",
        "strands": "Physics"}

intro = ("A force can also **rotate** an object about an axis. This turning effect is the **moment** of the force, "
         "and it depends on both the **force** and its **perpendicular distance** from the axis.")

sections = [
 {"heading":"1. Moment of a Force","points":[
   "The **[[turning effect of a force]]** about an axis is called its **moment**.",
   "The line about which a body turns is the **[[axis of rotation]]** (e.g. a door's hinges).",
   "A moment acts **clockwise** or **anticlockwise**; its unit is the **newton metre (N m)**.",
 ],
 "equations":[{"lhs":"Moment","rhs":"Force \u00d7 perpendicular distance","trail":"(N m)"},
              {"lhs":"Moment","rhs":"F \u00d7 d"}],
 "images":[(FIG+"mo_moment.png","Moment = F \u00d7 d")]},
 {"heading":"2. What the Moment Depends On","points":[
   "A moment is **larger** when the **force** is larger (Activity 2).",
   "A moment is **larger** when the **perpendicular distance** is larger (Activity 3).",
   "This is why a **door handle** is far from the hinge and a **long spanner** loosens a tight nut easily.",
   "A force acting **through** the axis has zero distance \u2192 **zero moment**.",
 ]},
 {"heading":"3. Equilibrium \u2014 Principle of Moments","points":[
   "Taking clockwise as positive: **resultant moment = (F1 \u00d7 d1) \u2212 (F2 \u00d7 d2)**.",
   "A body does **not rotate** (is in **[[equilibrium]]**) when the moments balance.",
   "**[[Principle of moments]]:** clockwise moment = anticlockwise moment (**F1 \u00d7 d1 = F2 \u00d7 d2**).",
   "Everyday example: a **see-saw** \u2014 a heavier child sits closer to the pivot to balance.",
 ],
 "equations":[{"lhs":"For balance","rhs":"F1 \u00d7 d1 = F2 \u00d7 d2"}],
 "images":[(FIG+"mo_balance.png","Principle of moments")]},
 {"heading":"4. Worked Example","points":[
   "A uniform rod is balanced at its centre; a **4 N** weight hangs **0.5 m** from the centre.",
   "Clockwise moment = 4 \u00d7 0.5 = **2 N m**.",
   "To balance with a weight x at **0.4 m**: x \u00d7 0.4 = 4 \u00d7 0.5, so **x = 5 N**.",
 ],
 "equations":[{"lhs":"x","num":"4 \u00d7 0.5","den":"0.4","trail":"= 5 N"}]},
 {"heading":"5. The Couple of Forces","points":[
   "A **[[couple]]** is two **equal, parallel, opposite** coplanar forces on **different** lines of action.",
   "Its **resultant force is zero**, so it causes **rotation but no linear motion**.",
   "**Moment of a couple = one force \u00d7 perpendicular distance between the two lines** (N m).",
   "Uses: turning a **tap**, a **screwdriver**, and a **steering wheel** (both hands).",
 ],
 "equations":[{"lhs":"Moment of couple","rhs":"F \u00d7 d"}],
 "images":[(FIG+"mo_couple.png","A couple of forces")]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
