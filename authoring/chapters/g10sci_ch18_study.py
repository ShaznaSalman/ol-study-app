# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs18/"

meta = {"book": "Grade 10 Science \u2014 Part II",
        "chapter": "Chapter 18: Work, Energy and Power",
        "strands": "Physics"}

intro = ("**Work** is done when a force moves an object. **Energy** is the ability to do work, and **power** is "
         "how fast work is done. All three are closely linked.")

sections = [
 {"heading":"1. Work","points":[
   "**[[Work]]** is done when a force moves an object in the direction of the force.",
   "**1 joule (J)** = work done by a **1 N** force moving an object **1 m**.",
   "Lifting work = weight \u00d7 height = **mgh**.",
 ],
 "equations":[{"lhs":"Work (W)","rhs":"Force \u00d7 distance","trail":"(in the force's direction)"},
              {"lhs":"W","rhs":"F \u00d7 d","trail":"(unit: J)"}],
 "images":[(FIG+"en_work.png","Work = force \u00d7 distance")]},
 {"heading":"2. Energy & its Forms","points":[
   "**[[Energy]]** = the ability to do work; also measured in **joules**.",
   "Forms: **heat, electric, magnetic, mechanical, light, sound**.",
   "**Mechanical energy** = **kinetic** + **potential** energy.",
 ]},
 {"heading":"3. Kinetic Energy","points":[
   "**[[Kinetic energy]]** = energy due to **motion**; depends on **mass** and **velocity**.",
   "Doubling the speed makes KE **four times** larger (v is squared).",
 ],
 "equations":[{"lhs":"Kinetic energy","rhs":"\u00bd m v\u00b2"},
              {"lhs":"KE","rhs":"\u00bd \u00d7 6 \u00d7 4\u00b2 = 48 J","trail":"(6 kg at 4 m/s)"}]},
 {"heading":"4. Potential Energy","points":[
   "**[[Potential energy]]** = energy stored due to **position** or **shape**.",
   "**Gravitational PE = mgh** (mass \u00d7 g \u00d7 height). Activities 18.1/18.2: deeper dent in clay with greater **height** and **mass**.",
   "A stretched spring/rubber band stores **elastic potential energy**.",
 ],
 "equations":[{"lhs":"Potential energy","rhs":"m g h"},
              {"lhs":"PE","rhs":"7.5 \u00d7 10 \u00d7 4 = 300 J","trail":"(7.5 kg at 4 m)"}]},
 {"heading":"5. Energy Transformation","points":[
   "Energy is not lost \u2014 it **changes form**. On a **swing** or hill, **KE \u2194 PE**.",
   "Going up: KE \u2192 PE (slows, rises). Coming down: PE \u2192 KE (speeds, falls).",
   "Uses: **hydro-electricity** (water's PE \u2192 KE \u2192 electricity), **pile driver**, **sledgehammer**.",
 ],
 "images":[(FIG+"en_swing.png","Kinetic \u2194 potential energy")]},
 {"heading":"6. Power","points":[
   "**[[Power]]** = the **rate of doing work** (work done per unit time).",
   "**Power = work \u00f7 time**. Unit: **watt (W) = 1 J/s**.",
   "The **same** work done in **less time** means **more power**.",
 ],
 "equations":[{"lhs":"Power","num":"Work done","den":"Time taken"},
              {"lhs":"Power","rhs":"400 \u00f7 10 = 40 W","trail":"(400 J in 10 s)"}]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
