# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 10 Science — Part I",
        "chapter": "Chapter 12: Equilibrium of Forces", "strands": "Physics"}

activities = [
 {"title":"Activity 01 — Equilibrium of a Ring Under Two Forces",
  "aim":"To find the conditions for a body to stay in equilibrium under two forces.",
  "materials":["a ring","two spring balances"],
  "steps":["Place the ring on a table and pull it with the two balances in opposite directions.",
           "Vary the pull but keep the ring at rest each time, and read both balances.",
           "Now try to balance the ring with the two forces NOT in the same line."],
  "observation":"The ring stays still only when the two readings are equal; balancing it with the forces off the same line is impossible.",
  "conclusion":"For equilibrium under two forces they must be (1) equal in size, (2) opposite in direction and (3) along the same line of action.",
  "setup":"two_pull"},

 {"title":"Activity 02 — Pulling a Block in Two Directions",
  "aim":"To confirm that a body is in equilibrium only when the resultant force is zero.",
  "materials":["a cubic block of wood","two Newton balances","two rings fixed to opposite faces"],
  "steps":["Fix a ring to the centre of two opposite faces of the block.",
           "Attach a Newton balance to each ring and pull in opposite directions with various forces.",
           "Note when the block moves and when it stays still."],
  "observation":"The block moves whenever there is a non-zero resultant, and stays still only when the two opposite forces are equal.",
  "conclusion":"A body is in equilibrium under two forces only when the forces are equal and opposite, giving zero resultant.",
  "setup":"two_pull"},

 {"title":"Activity 03 — Metre Ruler Under Three Parallel Forces",
  "aim":"To investigate equilibrium under three coplanar parallel forces.",
  "materials":["two spring balances","a metre ruler","two rubber bands"],
  "steps":["Measure the weight of the metre ruler.",
           "Suspend it at its two ends with the rubber bands and balances, keeping it horizontal and in equilibrium.",
           "Read both balances and compare their sum with the weight of the ruler."],
  "observation":"The sum of the two balance readings equals the weight of the ruler; equilibrium holds only while the ruler and balances are in the same plane.",
  "conclusion":"Under three parallel forces, the body is in equilibrium when the forces are coplanar, one is opposite to the other two, and the resultant of any two balances the third.",
  "setup":"ruler_three"},

 {"title":"Activity 04 — Finding the Centre of Gravity of a Lamina",
  "aim":"To locate the centre of gravity of a flat sheet and show three forces meeting at a point.",
  "materials":["a thin rectangular lamina (metal sheet or cardboard)","a string","a pin/support"],
  "steps":["Hang the lamina freely from one point and mark the vertical line of the string on it.",
           "Repeat from two more points, marking the vertical each time.",
           "The three lines cross at one point — the centre of gravity.",
           "Hang the lamina by two strings and mark their lines and the vertical through the centre of gravity."],
  "observation":"The three vertical lines all meet at a single point; when hung by two strings the lines of the forces meet at a common point.",
  "conclusion":"The centre of gravity is where the whole weight acts. Three non-parallel forces are in equilibrium only when they are coplanar and their lines of action meet at a common point.",
  "setup":"lamina_cog"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
