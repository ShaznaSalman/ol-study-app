# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 10 Science — Part II",
        "chapter": "Chapter 15: Hydrostatic Pressure & its Applications", "strands": "Physics"}

activities = [
 {"title":"Activity 15.1 — Pressure & the Shape of the Column",
  "aim":"To show that liquid pressure depends only on the vertical height, not the shape of the column.",
  "materials":["five transparent tubes of different shapes (a–e)","a PVC tube with closed ends","water"],
  "steps":["Fix the five differently shaped tubes onto the common PVC tube.",
           "Fill the whole system with water.",
           "Record the vertical height of the water column in each tube."],
  "observation":"The water rises to the SAME vertical height in every tube, whatever its shape.",
  "conclusion":"Liquid pressure depends only on the vertical height of the column (and density) — not on the shape or amount of liquid. Pressure is equal at equal levels.",
  "setup":"utube"},

 {"title":"Activity 15.2 — Pressure of a Compressed Gas",
  "aim":"To show that a compressed gas exerts a pressure.",
  "materials":["a U-tube","water","an air-filled balloon","thread"],
  "steps":["Pour water into the U-tube so the levels in arms X and Y are equal.",
           "Tie an air-filled balloon and connect it to arm X.",
           "Slowly undo the knot and watch the water levels in X and Y."],
  "observation":"The water level in arm X falls and the level in arm Y rises.",
  "conclusion":"The compressed air in the balloon adds extra pressure on arm X — showing that a compressed gas exerts pressure.",
  "setup":"utube"},

 {"title":"Activity 15.3 — Demonstrating Upthrust",
  "aim":"To show that a liquid exerts an upward force (upthrust) on an immersed object.",
  "materials":["a piece of metal","a spring balance","a beaker of water"],
  "steps":["Hang the metal on the spring balance and read its weight in air.",
           "Push down on the object — the reading increases (downward force adds).",
           "Push up on the object — the reading decreases (upward force subtracts).",
           "Now lower the object into the water and read the balance again."],
  "observation":"The spring-balance reading DECREASES when the object is immersed in water, just as it does when an upward force is applied.",
  "conclusion":"A liquid exerts an upward force (upthrust) on an immersed object, so the object seems to weigh less in water.",
  "setup":"spring_water"},

 {"title":"Activity 15.4/15.5 — Archimedes' Principle",
  "aim":"To show that the upthrust equals the weight of the liquid displaced.",
  "materials":["a cubic metal block","a spring balance","a beaker and water","a container to catch displaced water"],
  "steps":["Weigh the block in air with the spring balance.",
           "Lower it step by step into the water and record the balance reading and the weight of water displaced at each stage.",
           "Work out the upthrust (weight in air − apparent weight) at each stage.",
           "Compare the upthrust with the weight of water displaced."],
  "observation":"At every stage the upthrust equals the weight of the water displaced; a floating object's weight equals the upthrust, while a sinking object's weight is greater than the upthrust.",
  "conclusion":"Archimedes' principle: the upthrust on an immersed object equals the weight of the fluid it displaces. Floats if weight ≤ upthrust; sinks if weight > upthrust.",
  "setup":"spring_water"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
