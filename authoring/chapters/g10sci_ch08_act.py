# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 10 Science — Part I",
        "chapter": "Chapter 8: Characteristics of Organisms", "strands": "Biology"}

activities = [
 {"title":"Activity 01 — Observing Micro-organisms",
  "aim":"To observe unicellular organisms and different cells.",
  "materials":["a pond-water sample or hay extraction","a light microscope","prepared slides of different cells"],
  "steps":["Place a drop of pond water / hay extraction on a slide and observe it under the microscope.",
           "Identify the micro-organisms seen (e.g. Amoeba, Euglena, Paramecium) and sketch them.",
           "Observe the prepared slides of different cells and identify them."],
  "observation":"Tiny single-celled organisms and various specialised cells are seen.",
  "conclusion":"Life is organised at the cellular level: unicellular organisms show organelle-level organisation, while multicellular bodies have many cell types.",
  "setup":"microscope"},

 {"title":"Activity 02 — Carbon Dioxide Released in Respiration",
  "aim":"To show that carbon dioxide is given off during respiration.",
  "materials":["lime water","KOH (potassium hydroxide)","water","five bottles with corks and L-shaped glass tubes","a small animal (frog) or germinating seeds","a suction"],
  "steps":["Connect the bottles in series (A–E) with the frog (or germinating seeds) in one bottle.",
           "Draw air through with the suction so it passes A → E.",
           "KOH in the first bottle removes CO2 from the incoming air; observe the lime water bottles.",
           "Use a bottle with no organism as a control."],
  "observation":"The lime water before the organism stays clear, but the lime water after the organism turns milky.",
  "conclusion":"The organism releases carbon dioxide during respiration (which turns lime water milky)."},

 {"title":"Activity 03 — Oxygen Absorbed in Respiration",
  "aim":"To show that oxygen is absorbed during respiration.",
  "materials":["two conical flasks","glass and rubber tubes","a small test tube of KOH","two beakers of coloured water","germinating seeds"],
  "steps":["Put germinating seeds in flask A (with KOH to absorb CO2) and close with a tube into coloured water.",
           "Set up flask B the same way but without seeds as a control.",
           "Let the pressure equalise, tighten the tubes, and watch the coloured-water level."],
  "observation":"In flask A the coloured water is drawn up the tube; in the control B there is no change.",
  "conclusion":"The seeds absorb oxygen for respiration (CO2 is removed by KOH), so the air volume falls and water rises."},

 {"title":"Activity 04 — Measuring Plant Growth (Auxanometer)",
  "aim":"To show that a plant grows, using an auxanometer.",
  "materials":["a potted plant","an auxanometer (stand, pulley, thread, weight, scale and indicator)"],
  "steps":["Tie a thread to the shoot tip of the potted plant.",
           "Pass the thread over the pulley and hang a small weight from its end.",
           "Watch the indicator against the scale over time."],
  "observation":"Although the plant grows very slowly, the indicator moves on the scale by a much larger amount.",
  "conclusion":"The plant is growing (irreversible increase in size) — the auxanometer magnifies the small growth so it can be seen.",
  "setup":"auxanometer"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
