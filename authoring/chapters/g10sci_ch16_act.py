# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 10 Science — Part II",
        "chapter": "Chapter 16: Changes in Matter", "strands": "Chemistry"}

activities = [
 {"title":"Activity 16.1 — Physical vs Chemical Changes",
  "aim":"To tell physical changes apart from chemical changes.",
  "materials":["magnesium ribbon","dilute sulphuric acid","sodium hydroxide pellets","a moth ball (naphthalene)","metal spoons","a thermometer","a Bunsen burner","beakers","matches"],
  "steps":["Heat a metal spoon, place a moth ball on it and cover with another spoon; observe the cold surface.",
           "Burn a cleaned magnesium ribbon held in tongs.",
           "Measure the temperature of dilute acid, add NaOH pellets, stir and measure again.",
           "Drop magnesium ribbon into dilute sulphuric acid."],
  "observation":"The moth ball melts, vaporises and re-solidifies (physical). Magnesium burns to a white powder; NaOH warms the acid; magnesium fizzes in acid (all chemical).",
  "conclusion":"Physical changes alter only the state (no new substance); chemical changes form new substances, shown by flame, heat, effervescence, colour change or a precipitate.",
  "setup":"two_tubes"},

 {"title":"Activity 16.6 — Metals with Dilute Acid",
  "aim":"To compare how different metals react with dilute hydrochloric acid.",
  "materials":["dilute hydrochloric acid","identical test tubes","pieces of magnesium, aluminium, zinc, iron and copper"],
  "steps":["Add equal volumes of dilute HCl to several test tubes.",
           "Add a clean piece of a different metal to each tube.",
           "Compare the rate of fizzing (hydrogen bubbles)."],
  "observation":"Magnesium, aluminium and zinc fizz quickly; iron fizzes slowly; copper gives no bubbles.",
  "conclusion":"Metals differ in reactivity with acids (Mg > Al > Zn > Fe > Cu). Reactive metals release hydrogen; copper does not react.",
  "setup":"two_tubes"},

 {"title":"Activity 16.7 — Displacement from a Salt Solution",
  "aim":"To show that a more reactive metal displaces a less reactive one.",
  "materials":["blue copper sulphate solution","a beaker","a clean zinc granule"],
  "steps":["Pour copper sulphate solution into a beaker.",
           "Add a clean zinc granule.",
           "Observe the colour of the solution and the surface of the zinc."],
  "observation":"The blue colour fades and a brown deposit of copper forms on the zinc.",
  "conclusion":"Zinc is more reactive than copper, so it displaces copper: Zn + CuSO4 → ZnSO4 + Cu. Copper cannot displace zinc.",
  "setup":"conductivity"},

 {"title":"Activity 16.8–16.10 — Preparing & Testing Gases",
  "aim":"To prepare and identify hydrogen, oxygen and carbon dioxide.",
  "materials":["zinc + dilute HCl (hydrogen)","potassium permanganate (oxygen)","calcium carbonate + dilute HCl (CO2)","delivery tubes, trough, gas jars/test tubes","lime water, splints, matches"],
  "steps":["Prepare HYDROGEN from zinc + dilute HCl and collect by displacement; test with a lighted splint.",
           "Prepare OXYGEN by heating potassium permanganate and collect over water; test with a glowing splint.",
           "Prepare CARBON DIOXIDE from calcium carbonate + dilute HCl; test with lime water and a lighted splint."],
  "observation":"Hydrogen burns with a squeaky 'pop'; oxygen relights a glowing splint; carbon dioxide turns lime water milky and puts out a flame.",
  "conclusion":"Each gas has a characteristic test: hydrogen → 'pop'; oxygen → relights splint; carbon dioxide → milky lime water.",
  "setup":"two_tubes"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
