# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs4/"

meta = {"book": "Grade 10 Science \u2014 Part I",
        "chapter": "Chapter 4: Newton's Laws of Motion",
        "strands": "Physics"}

intro = ("A **force** is a push or a pull \u2014 a **vector**. Newton's **three laws** describe how forces "
         "change motion. **Momentum** = mass \u00d7 velocity, and **weight** = mass \u00d7 g.")

sections = [
 {"heading":"1. Force & Friction","points":[
   "A **force** can push, pull, lift or compress; it is a **vector** (magnitude + direction).",
   "The line showing a force's direction is its **line of action**.",
   "**Friction** = resistive force opposing motion on a surface.",
   "**Balanced** forces \u2192 net force 0 \u2192 [[no motion]]; **unbalanced** force \u2192 [[motion / acceleration]].",
 ],
 "images":[(FIG+"f_balanced.png","Balanced vs unbalanced forces")]},
 {"heading":"2. Newton's First Law (Inertia)","points":[
   "Until an **unbalanced force** acts, a body at rest **stays at rest** and a moving body keeps moving at **uniform velocity**.",
   "Carom disc + talcum powder: less friction \u2192 travels farther.",
   "Bus brakes \u2192 standing passenger falls **forward**; bus starts \u2192 falls **backward**.",
   "**Seat belts** keep the whole body moving together, preventing a forward lurch.",
 ]},
 {"heading":"3. Newton's Second Law (F = ma)","points":[
   "Acceleration is **directly proportional to force** (a \u221d F) and **inversely proportional to mass** (a \u221d 1/m).",
   "So **[[F = m a]]**. One newton gives a 1 kg mass an acceleration of **1 m s^{-2}** (1 N = 1 kg m s^{-2}).",
   "Trolley + rubber bands: more bands (more force) \u2192 bigger a; more mass \u2192 smaller a.",
 ],
 "images":[(FIG+"f_fma.png","Force, mass and acceleration")]},
 {"heading":"4. Newton's Third Law","points":[
   "For every **action** there is an **equal and opposite reaction**.",
   "The two forces are **equal in size, opposite in direction**, and act on **different objects**.",
   "Examples: rowing, swimming, a balloon/rocket, a recoiling gun, walking.",
 ],
 "images":[(FIG+"f_action.png","Action and reaction")]},
 {"heading":"5. Momentum","points":[
   "**Momentum** = a measure of how hard it is to stop a moving body; depends on **mass and velocity**.",
   "**[[p = m v]]**; unit **kg m s^{-1}**; it is a **vector**.",
   "At rest, momentum = 0; faster or heavier \u2192 more momentum.",
 ]},
 {"heading":"6. Mass & Weight","points":[
   "**Mass** = amount of matter (unit **kg**, a scalar) \u2014 the **same everywhere**.",
   "**Weight** = force of gravity on the object = **[[W = m g]]** (unit **N**, a vector).",
   "Weight acts at the **centre of gravity**; on the moon weight \u2248 **1/6** of earth (mass unchanged).",
 ],
 "images":[(FIG+"f_weight.png","Weight = m g")]},
 {"heading":"Key Equations","equations":[
   {"lhs":"F","rhs":"m \u00d7 a","trail":"(Newton's 2nd law)"},
   {"lhs":"a","num":"F","den":"m"},
   {"lhs":"m","num":"F","den":"a"},
   {"lhs":"p","rhs":"m \u00d7 v","trail":"(momentum)"},
   {"lhs":"W","rhs":"m \u00d7 g","trail":"(weight)"},
   {"lhs":"1 N","rhs":"1 kg m s^{-2}"},
 ]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
