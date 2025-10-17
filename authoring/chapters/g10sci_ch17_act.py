# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 10 Science — Part II",
        "chapter": "Chapter 17: Rate of Reactions", "strands": "Chemistry"}

activities = [
 {"title":"Activity 17.1 — Effect of Surface Area",
  "aim":"To show that a larger surface area speeds up a reaction.",
  "materials":["calcium carbonate chips and powder of equal mass","dilute hydrochloric acid","two beakers","a stop watch"],
  "steps":["Add equal volumes of dilute acid to two beakers.",
           "Add calcium carbonate CHIPS to one and time how long they take to disappear.",
           "Repeat with the same mass of calcium carbonate POWDER.",
           "Compare the two times."],
  "observation":"Gas bubbles evolve faster with the powder, and the powder disappears in a shorter time.",
  "conclusion":"A larger surface area (powder) gives more collisions between particles, so the rate of reaction is faster.",
  "setup":"two_tubes"},

 {"title":"Activity 17.2 — Effect of Temperature",
  "aim":"To show that a higher temperature speeds up a reaction.",
  "materials":["two iron nails","dilute potassium permanganate solution","dilute sulphuric acid","a stop watch","two test tubes","a burner"],
  "steps":["Put equal volumes of dilute, acidified potassium permanganate into two test tubes.",
           "Heat ONE test tube to a fairly high temperature.",
           "Add an equal, clean iron nail to each tube.",
           "Time how long the purple colour takes to disappear in each."],
  "observation":"The colour disappears faster in the HEATED tube.",
  "conclusion":"A higher temperature gives the particles more kinetic energy, so they collide more often — the rate increases with temperature.",
  "setup":"two_tubes"},

 {"title":"Activity 17.3 — Effect of Concentration",
  "aim":"To show that a higher concentration speeds up a reaction.",
  "materials":["three pieces of magnesium ribbon of equal surface area","three test tubes","dilute hydrochloric acid","water"],
  "steps":["Mark the same level on three tubes; add 2.5 ml, 5.0 ml and 7.5 ml of acid, then top each up to the mark with water.",
           "Add an equal piece of magnesium ribbon to each tube.",
           "Compare the speed of fizzing."],
  "observation":"The tube with the MOST concentrated acid (7.5 ml) fizzes the fastest.",
  "conclusion":"A higher concentration means more reactant particles in a unit volume, giving more collisions — so the rate increases with concentration.",
  "setup":"two_tubes"},

 {"title":"Activity 17.4 — Effect of a Catalyst",
  "aim":"To show that a catalyst speeds up a reaction without being used up.",
  "materials":["two test tubes","fresh hydrogen peroxide solution","0.2 g of manganese dioxide"],
  "steps":["Add equal volumes of fresh hydrogen peroxide to two test tubes.",
           "Add 0.2 g of manganese dioxide to ONE tube.",
           "Compare the speed at which oxygen bubbles evolve.",
           "After the reaction, filter, dry and re-weigh the manganese dioxide."],
  "observation":"Oxygen evolves faster in the tube with manganese dioxide, and its mass is unchanged afterwards.",
  "conclusion":"Manganese dioxide speeds up the decomposition of hydrogen peroxide (2H2O2 → 2H2O + O2) without being consumed — it is a catalyst.",
  "setup":"two_tubes"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
