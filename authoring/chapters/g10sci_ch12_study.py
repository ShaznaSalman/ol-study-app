# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs12/"

meta = {"book": "Grade 10 Science \u2014 Part I",
        "chapter": "Chapter 12: Equilibrium of Forces",
        "strands": "Physics"}

intro = ("A body is in **equilibrium** when the **resultant force** on it is **zero** \u2014 it stays at rest. "
         "This chapter looks at equilibrium under **two**, **three parallel**, and **three non-parallel** forces.")

sections = [
 {"heading":"1. What is Equilibrium?","points":[
   "**[[Equilibrium]]** = the resultant (net) force is **zero**, so the body stays at rest.",
   "**Weight** acts vertically **down**; **[[tension]]** (string) and **[[perpendicular reaction]]** (surface) act to balance it.",
   "A tug-of-war rope with **equal** pulls, a book on a table, and a sphere on a string are all in equilibrium.",
 ],
 "images":[(FIG+"eq_two.png","Two-force equilibrium")]},
 {"heading":"2. Equilibrium Under Two Forces","points":[
   "Shown by the **ring + two spring balances** activity: the ring rests only when both readings are **equal**.",
   "**Three conditions:** the two forces must be (1) **equal** in size, (2) **opposite** in direction, (3) along the **same line of action**.",
   "Example: a book on a table \u2014 weight down = perpendicular reaction up.",
 ],
 "equations":[{"lhs":"At balance","rhs":"Force 1 = Force 2","trail":"(opposite, same line)"}]},
 {"heading":"3. Three Coplanar Parallel Forces","points":[
   "**[[Coplanar]]** = in the same plane; **parallel** = lines of action parallel.",
   "**Metre-ruler activity:** the sum of the two balance readings equals the **weight** of the ruler.",
   "**Conditions:** (i) the forces are coplanar, (ii) one force is opposite to the other two, (iii) the resultant of any two balances the third.",
   "Examples: a **child on a swing** (F1 + F2 = weight), a rod on two supports, bananas on a light rod.",
 ],
 "equations":[{"lhs":"On a swing","rhs":"F1 + F2 = W"}],
 "images":[(FIG+"eq_parallel.png","Three parallel forces")]},
 {"heading":"4. Three Non-Parallel Forces","points":[
   "A **hanging picture frame**: two string tensions (F1, F2) and the weight W are coplanar but **not parallel**.",
   "**Conditions:** the three forces must be **coplanar**, their lines of action must **meet at a common point**, and the resultant of any two must **balance the third**.",
 ],
 "images":[(FIG+"eq_nonpar.png","Three non-parallel forces")]},
 {"heading":"5. Centre of Gravity & Many Forces","points":[
   "The **[[centre of gravity]]** is the point where the whole **weight** of a body may be taken to act.",
   "Found by hanging a **lamina** from three points in turn \u2014 the three verticals meet at the centre of gravity.",
   "Equilibrium is also possible under **more than three** forces \u2014 e.g. a plank held by **four strings** (five forces in all).",
 ]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
