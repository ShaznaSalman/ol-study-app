# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 10 Science — Part II",
        "chapter": "Chapter 14: Reproduction", "strands": "Biology"}

activities = [
 {"title":"Activity 14.2 — Ground Layering",
  "aim":"To propagate a plant by rooting a low branch while still attached to the parent.",
  "materials":["a suitable plant with a low flexible branch (e.g. jasmine, lemon)","a knife","soil"],
  "steps":["Make a small cut on the underside of a selected low twig.",
           "Bend the twig down and bury the cut part under the soil.",
           "After a few weeks, uproot the buried part and observe the new roots.",
           "Separate the rooted twig from the parent and plant it."],
  "observation":"New roots develop on the buried part of the twig while it is still attached to the parent.",
  "conclusion":"Layering is an artificial vegetative method that gives new plants identical to the parent, useful for plants that do not set seed easily.",
  "setup":"grafting"},

 {"title":"Activity 14.3 — Grafting / Budding",
  "aim":"To join a scion of a good variety onto a strong rooted stock.",
  "materials":["a rooted stock plant (a dicot, with cambium)","a healthy scion twig or bud","a grafting (or sharp) knife","polythene strips"],
  "steps":["Cut matching surfaces on the stock and the scion.",
           "Place the scion on the stock so that their CAMBIUM layers are in contact.",
           "Wrap the join firmly with polythene from bottom to top.",
           "Remove the wrap once the scion is seen to be growing."],
  "observation":"The two cambium layers fuse and the scion grows on the stock.",
  "conclusion":"Grafting works only on dicots (which have cambium). It gives disease-resistant plants with a strong root system and the good qualities of the scion.",
  "setup":"grafting"},

 {"title":"Activity 14.4 — Examining the Parts of a Flower",
  "aim":"To identify the four whorls of a flower.",
  "materials":["fresh flowers (e.g. shoe flower / hibiscus)","a hand lens","a sharp blade"],
  "steps":["Observe the flower with a hand lens and identify the outer whorls.",
           "Invert a shoe flower and cut it longitudinally through the stalk.",
           "Identify the calyx, corolla, androecium and gynoecium.",
           "Draw a labelled longitudinal-section diagram."],
  "observation":"From outside in: green sepals (calyx), colourful petals (corolla), stamens (androecium) and the central pistil (gynoecium).",
  "conclusion":"A flower is the sexual structure of a plant: stamens bear pollen (male) and the pistil contains ovules (female).",
  "setup":"observe"},

 {"title":"Activity 14.5 — Factors for Seed Germination",
  "aim":"To find out which external factors are needed for seeds to germinate.",
  "materials":["several similar seeds (e.g. green gram / bean)","containers with cotton wool or soil","water"],
  "steps":["Set up several containers of the same seeds.",
           "In each, remove ONE factor at a time — no water, no air (seeds under boiled water/oil), or cold temperature — and keep one complete set as a control.",
           "Keep all other conditions the same and wait a few days.",
           "Record which sets germinate."],
  "observation":"Only the control (with water, air and a warm temperature) germinates well; removing any one factor stops or slows germination.",
  "conclusion":"Seed germination needs a viable seed, water (moisture), air (oxygen) and an optimum temperature.",
  "setup":"germinate"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
