# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 11 Science — Part II", "chapter": "Chapter 14: Hydrocarbons and Their Derivatives", "strands": "Chemistry"}

activities = [
 {"title": "Activity 14.1 — Carbon and Hydrogen in Candle Wax",
  "aim": "To show that candle wax contains carbon and hydrogen.",
  "materials": ["a candle", "an inverted funnel", "U-tube with anhydrous copper sulphate", "test tube of lime water", "connecting tubes", "aspirator"],
  "steps": ["Light the candle under the funnel.", "Connect the funnel to the U-tube, then to the lime water and the aspirator.", "Draw air through the apparatus for some minutes."],
  "observation": "The anhydrous copper sulphate turns from white to blue; the lime water turns milky.",
  "conclusion": "Water and carbon dioxide are formed when wax burns, so wax contains hydrogen and carbon.",
  "setup": "two_tubes"},
 {"title": "Assignment 14.2 — Making Models of Hydrocarbons",
  "aim": "To build models of alkanes and ethene and understand their bonding.",
  "materials": ["balls or clay of two colours (C and H)", "sticks"],
  "steps": ["Make models of methane, ethane, propane, butane and pentane using single bonds.",
            "Make a model of ethene using two sticks for the double bond.",
            "Join several ethene models (opening the double bonds) to model polythene."],
  "observation": "Each carbon has four bonds; alkanes have only single C-C bonds; ethene has a C=C bond that opens to link units.",
  "conclusion": "Alkanes follow CnH2n+2; polymerisation of ethene joins many monomers into a polythene chain.",
  "setup": "lattice"},
 {"title": "Observing Complete and Incomplete Combustion",
  "aim": "To compare complete and incomplete combustion of a fuel (teacher demonstration).",
  "materials": ["Bunsen burner", "white porcelain dish", "tongs"],
  "steps": ["Close the air hole and hold the dish briefly in the yellow flame.", "Open the air hole fully and hold a clean dish in the blue flame."],
  "observation": "The yellow flame leaves black soot on the dish; the blue flame leaves no soot.",
  "conclusion": "With plenty of oxygen fuels burn completely to CO2 and water; with too little oxygen they produce soot and carbon monoxide.",
  "setup": "simple_tube"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
