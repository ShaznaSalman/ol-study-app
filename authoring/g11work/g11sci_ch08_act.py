# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 11 Science — Part I", "chapter": "Chapter 8: Heat Changes in Chemical Reactions", "strands": "Chemistry"}

activities = [
 {"title": "Activity 8.1 — Heat Changes on Dissolving",
  "aim": "To show that dissolving can release or absorb heat.",
  "materials": ["two 100 cm^{3} beakers", "thermometer", "glass rod", "solid sodium hydroxide", "solid ammonium chloride", "water"],
  "steps": ["Half fill a beaker with water and record its temperature.",
            "Add a little solid NaOH, stir and record the temperature again.",
            "Repeat with fresh water and solid NH4Cl."],
  "observation": "The temperature rises with NaOH and falls with NH4Cl.",
  "conclusion": "Dissolving NaOH releases heat (exothermic); dissolving NH4Cl absorbs heat (endothermic).",
  "setup": "beaker_stir"},
 {"title": "Activity 8.2 — Magnesium and Hydrochloric Acid",
  "aim": "To find whether the reaction of magnesium with dilute acid is exothermic or endothermic.",
  "materials": ["small beaker", "about 10 cm^{3} dilute HCl", "2 cm magnesium ribbon", "thermometer"],
  "steps": ["Record the temperature of the acid.", "Add the magnesium ribbon.", "Record the temperature when the reaction stops."],
  "observation": "The magnesium fizzes and the temperature rises.",
  "conclusion": "Mg + 2HCl → MgCl2 + H2 + heat; the reaction is exothermic (products have less energy than reactants).",
  "setup": "beaker_stir"},
 {"title": "Activity 8.3 — Citric Acid and Sodium Bicarbonate",
  "aim": "To observe an endothermic reaction.",
  "materials": ["citric acid solution", "sodium bicarbonate solution", "small beaker", "thermometer", "glass rod"],
  "steps": ["Record the temperatures of both solutions.", "Mix about 10 cm^{3} of each in the beaker and stir.", "Record the lowest temperature reached."],
  "observation": "The mixture fizzes (CO2) and the temperature falls.",
  "conclusion": "The reaction absorbs heat from the surroundings: it is endothermic (products have more energy than reactants).",
  "setup": "two_beakers"},
 {"title": "Activity 8.4 — Heat of Neutralisation of NaOH and HCl",
  "aim": "To determine the heat released per mole when NaOH reacts with HCl.",
  "materials": ["50 cm^{3} of 2 mol dm^{-3} NaOH", "50 cm^{3} of 2 mol dm^{-3} HCl", "two 100 cm^{3} beakers", "measuring cylinder", "thermometer (0 to 100 °C)", "polystyrene cup", "glass rod"],
  "steps": ["Measure the two solutions into separate beakers and record their temperatures (wash the thermometer between them).",
            "Pour both into the polystyrene cup, stir and record the maximum temperature.",
            "Find θ = maximum temperature - mean initial temperature.",
            "Calculate Q = mcθ with m = 0.1 kg and c = 4200 J kg^{-1} °C^{-1}; divide by 0.1 mol to get the heat per mole."],
  "observation": "The temperature rises, for example by about 10 to 13 °C.",
  "conclusion": "Neutralisation is exothermic. Example: θ = 10 °C gives Q = 4200 J for 0.1 mol, that is 42 kJ mol^{-1} (lower than the true value because of heat losses).",
  "setup": "beaker_stir"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
