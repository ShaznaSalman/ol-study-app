# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 10 Science — Part I",
        "chapter": "Chapter 4: Newton's Laws of Motion", "strands": "Physics"}

activities = [
 {"title":"Activity 1 — Verifying Newton's Second Law (Trolley)",
  "aim":"To show that the acceleration of a trolley increases with force and decreases with mass.",
  "materials":["a trolley","a horizontal surface","identical rubber bands","extra masses"],
  "steps":["Attach a rubber band to the trolley and stretch it to the far end of the trolley.",
           "Release and move your hand with the trolley, keeping the extension the same — the trolley accelerates.",
           "Repeat with two, then three rubber bands (2× and 3× the force), keeping the same extension.",
           "Now add a mass to the trolley and repeat with one rubber band."],
  "observation":"More rubber bands (more force) give a larger acceleration; adding mass gives a smaller acceleration.",
  "conclusion":"Acceleration is directly proportional to the force and inversely proportional to the mass (a ∝ F, a ∝ 1/m), i.e. F = ma.",
  "setup":"trolley_band"},

 {"title":"Activity 2 — Action and Reaction (Balloon)",
  "aim":"To demonstrate Newton's third law using an inflated balloon.",
  "materials":["a balloon","(optional) a straw, a long wire and sticky tape"],
  "steps":["Inflate the balloon and hold the opening closed.",
           "Release the opening and let the air rush out.",
           "(Optional) Tape a straw to the balloon, thread a wire through the straw, and release the air."],
  "observation":"The balloon shoots off in the direction opposite to the escaping air.",
  "conclusion":"The balloon pushes the air out (action) and the air pushes the balloon the opposite way (reaction) — equal and opposite forces.",
  "setup":"balloon"},

 {"title":"Activity 3 — Two Children Pushing (Third Law)",
  "aim":"To show action and reaction using two children on low-friction planks.",
  "materials":["two planks of wood","several glass balls (marbles)","two children"],
  "steps":["Rest the two planks on the glass balls so they can slide easily.",
           "Let one child sit on each plank, facing each other.",
           "Ask them to push each other with their palms and observe what happens."],
  "observation":"Both children move apart — in opposite directions.",
  "conclusion":"Each child exerts a force on the other (action) and feels an equal and opposite force back (reaction), so they move apart — Newton's third law."},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
