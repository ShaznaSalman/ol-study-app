# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 11 Science — Part I",
        "chapter": "Chapter 2: Photosynthesis", "strands": "Biology"}

activities = [
 {"title":"Activity 2.2 — Testing a Leaf for Starch",
  "aim":"To test whether photosynthesis has taken place by testing for starch.",
  "materials":["a leaf from a plant kept in sunlight","a beaker, test tube, tripod, Bunsen burner","water","alcohol","iodine solution"],
  "steps":["Boil the leaf in water for a few minutes (to soften it).",
           "Put the leaf in a boiling tube with alcohol and boil it in a WATER BATH to remove the chlorophyll.",
           "Wash the pale leaf and add a few drops of iodine solution.",
           "Observe the colour change."],
  "observation":"The alcohol turns green, the leaf turns pale, and with iodine the leaf turns blue-black / dark purple.",
  "conclusion":"A blue-black colour shows starch is present — so photosynthesis has taken place. (Alcohol is heated in a water bath because it is flammable.)",
  "setup":"waterbath"},

 {"title":"Activity 2.3 — Light is Needed",
  "aim":"To show that light is needed for photosynthesis.",
  "materials":["a potted plant destarched (kept in the dark 48 h)","black polythene","colourless polythene","starch-test materials"],
  "steps":["Cover part of leaf A with black polythene and part of leaf B with colourless polythene.",
           "Keep the plant in sunlight for 3–5 hours.",
           "Carry out the starch test on both leaves."],
  "observation":"The area under black polythene shows no colour change; the area under colourless polythene turns blue-black.",
  "conclusion":"Only the part that received light made starch — so light is needed for photosynthesis.",
  "setup":"observe"},

 {"title":"Activity 2.4 — Carbon Dioxide is Needed",
  "aim":"To show that carbon dioxide is needed for photosynthesis.",
  "materials":["a destarched potted plant","two transparent polythene bags","potassium hydroxide (KOH)","water","starch-test materials"],
  "steps":["Enclose leaf D in a bag with KOH (which absorbs CO2) and leaf C in a bag with water.",
           "Make both bags airtight and keep the plant in sunlight for 3–5 hours.",
           "Do the starch test on both leaves."],
  "observation":"Leaf D (with KOH) shows no colour change; leaf C (with water) turns blue-black.",
  "conclusion":"Only the leaf that received CO2 made starch — so carbon dioxide is needed for photosynthesis.",
  "setup":"two_tubes"},

 {"title":"Activity 2.5 — Chlorophyll is Needed",
  "aim":"To show that chlorophyll is needed for photosynthesis.",
  "materials":["a variegated (mosaic) leaf (e.g. Croton/Hibiscus)","white paper","starch-test materials"],
  "steps":["Sketch the leaf, marking its green and white areas.",
           "Carry out the starch test on the whole leaf.",
           "Compare the colour change in the green and white areas."],
  "observation":"The GREEN areas turn blue-black; the white areas show no colour change.",
  "conclusion":"Only the parts with chlorophyll (green areas) made starch — so chlorophyll is needed for photosynthesis.",
  "setup":"observe"},

 {"title":"Activity 2.6 — Oxygen is Produced",
  "aim":"To show that oxygen is released during photosynthesis.",
  "materials":["a trough of water","a glass funnel","a boiling tube","an aquatic plant (Hydrilla / Vallisneria)"],
  "steps":["Place the aquatic plant under the funnel in the water trough.",
           "Fill a boiling tube with water and invert it over the funnel stem.",
           "Place the set-up in sunlight and let gas collect in the tube.",
           "When about 3/4 full, remove the tube and insert a glowing splinter."],
  "observation":"Gas bubbles rise and collect in the tube; a glowing splinter relights with a bright flame.",
  "conclusion":"The gas given off in photosynthesis is oxygen (it relights a glowing splinter).",
  "setup":"aquatic_o2"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
