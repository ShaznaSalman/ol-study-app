# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 11 Science — Part II", "chapter": "Chapter 15: Biosphere", "strands": "Biology"}

activities = [
 {"title": "Activity 15.1 — Surveying Waste in the School",
  "aim": "To identify and classify pollutants found in the school premises.",
  "materials": ["gloves", "notebook", "collection bags", "a data table"],
  "steps": ["Walk around the school and list the waste materials found.",
            "Classify them as biodegradable or non-biodegradable, and as paper, plastic, glass, metal or food waste.",
            "Count the items in each group and decide which waste bins are most needed."],
  "observation": "Plastic, polythene and paper waste are usually the most common; food waste is biodegradable.",
  "conclusion": "Sorting waste at its source helps recycling and reduces pollution; bins should match the most common waste.",
  "setup": "waste_bins"},
 {"title": "Investigating the Acidity of Rain Water",
  "aim": "To compare the pH of normal rain and the first rain after a dry period.",
  "materials": ["two clean beakers", "pH paper or universal indicator", "rain water samples"],
  "steps": ["Collect the first rain after a drought in one beaker and later rain in another.",
            "Dip pH paper into each sample and compare the colour with the chart.",
            "Record the pH values."],
  "observation": "The first rain after the dry period has a lower pH (more acidic) than later rain, which is about pH 5.6.",
  "conclusion": "Gases such as SO2 and NO2 collect in the air during dry periods and dissolve in rain, making it more acidic.",
  "setup": "two_beakers"},
 {"title": "Building a Food Web of a Home Garden",
  "aim": "To show the feeding relationships of organisms in a garden.",
  "materials": ["notebook", "chart paper", "coloured pens"],
  "steps": ["Observe the plants and animals in a garden and note what each one eats.",
            "Draw food chains starting from a producer.",
            "Join the chains into a food web and label the trophic levels."],
  "observation": "Several food chains share organisms, forming a web; producers are always at the start.",
  "conclusion": "A food web lets organisms depend on several food sources, which helps keep the ecosystem stable.",
  "setup": "food_web"},
 {"title": "Calculating a Food Mile",
  "aim": "To find how far the foods for a breakfast have travelled.",
  "materials": ["food labels", "a map", "a table"],
  "steps": ["List the breakfast foods and where each was produced.",
            "Find the distance from each place of production to your home.",
            "Add the distances and suggest how to shorten the total."],
  "observation": "Imported or far-away foods add large distances; local foods add little.",
  "conclusion": "Choosing locally grown food shortens the food mile and reduces the carbon footprint.",
  "setup": "map_route"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
