# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 10 Science — Part I",
        "chapter": "Chapter 9: Resultant Force", "strands": "Physics"}

activities = [
 {"title":"Activity 01 — Resultant of Two Forces in the Same Direction",
  "aim":"To show that the resultant of two collinear forces acting in the same direction is the SUM of the two forces.",
  "materials":["a trolley","three Newton balances (A, B, C)","two pulleys","a ring","strong string"],
  "steps":["Fix a ring to one side of the trolley and tie two strings to it; fix the other end of the trolley to the wall through Newton balance A.",
           "Pass the two strings over two pulleys and attach Newton balances B and C to their ends.",
           "Apply forces with balances B and C (pulling in the same direction) and record the readings of B and C.",
           "Record the reading of balance A as well.",
           "Repeat with different forces on B and C and compare A with (B + C) each time."],
  "observation":"The reading of balance A is always equal to the SUM of the readings of B and C.",
  "conclusion":"When two collinear forces act in the same direction, the resultant equals the sum of the two forces, acting in the same direction. (e.g. 8 N + 6 N = 14 N)",
  "setup":"trolley_band"},

 {"title":"Activity 02 — Resultant of Two Forces in Opposite Directions",
  "aim":"To show that the resultant of two collinear forces in opposite directions is their DIFFERENCE, in the direction of the larger force.",
  "materials":["a trolley","two Newton balances (A, B)","two smooth pulleys","measuring weights","string"],
  "steps":["Tie a string to each end of the trolley; pass each over a pulley and attach Newton balances A and B so they pull in opposite directions.",
           "Apply a 4 N force on each balance and record the motion of the trolley.",
           "Now apply 4 N on A and 6 N on B; record the motion.",
           "Finally apply 6 N on A and 6 N on B; record the motion."],
  "observation":"With equal forces (4 N & 4 N, or 6 N & 6 N) the trolley stays still (equilibrium). With 4 N & 6 N it moves towards B, pulled by a net 2 N.",
  "conclusion":"Two equal, opposite forces give a resultant of zero (equilibrium). Unequal opposite forces give a resultant equal to their difference, in the direction of the larger force.",
  "setup":"trolley_band"},

 {"title":"Activity 03 — Resultant of Two Parallel Forces",
  "aim":"To show that the resultant of two parallel forces acting in the same direction is their SUM.",
  "materials":["a strip of wood with three holes (X, Y, Z)","three Newton balances (A, B, C)"],
  "steps":["Drill three holes X, Y and Z along the strip of wood and attach Newton balances A, B and C.",
           "Pull balances A and B on one side and balance C on the other, keeping the strip at rest and perpendicular to the balances.",
           "Read the forces on A, B and C and compare the reading of C with (A + B)."],
  "observation":"When the strip is at rest, the reading of C equals the sum of the readings of A and B.",
  "conclusion":"The resultant of two parallel forces acting in the same direction equals their sum (e.g. 8 N + 16 N = 24 N). Here C balances the resultant of A and B.",
  "setup":"newton_block"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
