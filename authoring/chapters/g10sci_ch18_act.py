# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 10 Science — Part II",
        "chapter": "Chapter 18: Work, Energy and Power", "strands": "Physics"}

activities = [
 {"title":"Activity 18.1 — Potential Energy & Height",
  "aim":"To show that the potential energy of an object increases with its height.",
  "materials":["a layer of clay (≈3 cm thick) on the floor","a fairly heavy weight","a measuring scale"],
  "steps":["Spread clay about 3 cm thick on the floor.",
           "Release the weight from a height of about 0.5 m onto the clay and note the depth of the dent.",
           "Repeat from several different heights, letting the same part of the weight hit the clay.",
           "Compare the depth of the dent each time."],
  "observation":"The dent in the clay gets DEEPER as the release height increases.",
  "conclusion":"A higher object does more work on the clay, so the potential energy of an object increases with its height (PE = mgh).",
  "setup":"germinate"},

 {"title":"Activity 18.2 — Potential Energy & Mass",
  "aim":"To show that the potential energy of an object increases with its mass.",
  "materials":["a plastic bottle","sand","a clay surface"],
  "steps":["Partly fill the bottle with sand and drop it from about 1 m onto the clay; note the dent.",
           "Half-fill the bottle with sand and drop it from the same height; note the dent.",
           "Completely fill the bottle with sand and drop it from the same height; note the dent."],
  "observation":"The dent gets DEEPER as more sand (mass) is added, for the same drop height.",
  "conclusion":"The potential energy of an object increases with its mass (PE = mgh) — both mass and height raise the stored energy.",
  "setup":"germinate"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
