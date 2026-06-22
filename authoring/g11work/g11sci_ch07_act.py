# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 11 Science — Part I", "chapter": "Chapter 7: Acids, Bases and Salts", "strands": "Chemistry"}

activities = [
 {"title": "Activity 7.1 — Identifying Acids and Bases with Indicators",
  "aim": "To classify solutions as acidic or basic using indicators.",
  "materials": ["blue and red litmus", "methyl orange", "phenolphthalein", "lime juice", "vinegar", "dilute HCl", "dilute H2SO4", "dilute NaOH", "soap solution", "test tubes or a white tile"],
  "steps": ["Put a small amount of each solution in separate tubes or on a white tile.",
            "Test each with blue and red litmus.",
            "Add a drop of methyl orange to one sample and phenolphthalein to another.",
            "Record the colours in a table."],
  "observation": "Lime juice, vinegar, HCl and H2SO4 turn blue litmus red, methyl orange red, phenolphthalein colourless. NaOH and soap turn red litmus blue, methyl orange yellow and phenolphthalein pink.",
  "conclusion": "Indicators change colour to show whether a solution is acidic or basic, but they do not show how strong it is.",
  "setup": "tile_test"},
 {"title": "Measuring pH with Universal Indicator Paper",
  "aim": "To find the approximate pH of common solutions.",
  "materials": ["pH paper and colour chart", "glass rod", "lime juice", "vinegar", "tap water", "soap solution", "dilute NaOH"],
  "steps": ["Dip a clean glass rod in a solution and touch it on a strip of pH paper.",
            "Compare the colour with the chart and record the pH.",
            "Clean the rod and repeat for each solution."],
  "observation": "Lime juice about 2, vinegar about 3, water about 7, soap about 10, NaOH about 13.",
  "conclusion": "pH below 7 is acidic, 7 is neutral and above 7 is basic; the further from 7, the stronger the acid or base.",
  "setup": "tile_test"},
 {"title": "Reactions of Acids with Metals and Carbonates",
  "aim": "To show that acids give hydrogen with metals and carbon dioxide with carbonates.",
  "materials": ["dilute HCl", "magnesium ribbon or zinc granules", "marble chips (CaCO3)", "test tubes", "splinter", "lime water"],
  "steps": ["Add magnesium to dilute HCl and test the gas with a burning splinter.",
            "Add marble chips to dilute HCl and pass the gas into lime water."],
  "observation": "Magnesium fizzes; the gas burns with a 'pop'. Marble chips fizz; the gas turns lime water milky.",
  "conclusion": "Acid + metal → salt + hydrogen; acid + carbonate → salt + water + carbon dioxide.",
  "setup": "two_tubes"},
 {"title": "Neutralisation of an Acid by a Base",
  "aim": "To show that an acid and a base neutralise each other.",
  "materials": ["dilute NaOH", "dilute HCl", "phenolphthalein", "dropper", "beaker", "glass rod", "evaporating dish"],
  "steps": ["Put dilute NaOH in a beaker and add two drops of phenolphthalein.",
            "Add dilute HCl drop by drop with stirring until the pink colour just disappears.",
            "Evaporate a little of the solution in a dish."],
  "observation": "The pink colour disappears at the neutral point; white crystals (sodium chloride) remain after evaporation.",
  "conclusion": "H+ from the acid combines with OH- from the base to form water; the salt NaCl is left. NaOH + HCl → NaCl + H2O.",
  "setup": "beaker_stir"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
