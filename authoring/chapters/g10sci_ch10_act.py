# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 10 Science — Part I",
        "chapter": "Chapter 10: Chemical Bonds", "strands": "Chemistry"}

activities = [
 {"title":"Activity 03 — Electrical Conductivity of Solutions",
  "aim":"To find out whether solutions of ionic and covalent compounds conduct electricity.",
  "materials":["four equal beakers (A, B, C, D)","two carbon rods (electrodes)","two bulbs","two batteries (six dry cells)","connecting wires","common-salt solution","copper sulphate solution","sugar solution","distilled water"],
  "steps":["Label four beakers A, B, C, D and add salt solution to A, copper sulphate to B, sugar solution to C and distilled water to D.",
           "Dip two carbon rods into a solution and complete the circuit with the bulb and battery.",
           "Note whether the bulb lights for each solution.",
           "Wash the carbon rods well before moving to the next solution."],
  "observation":"The bulb lights for the salt and copper sulphate solutions, but NOT for the sugar solution or distilled water.",
  "conclusion":"Ionic compounds (salt, copper sulphate) conduct electricity in solution; covalent compounds (sugar, water) do not. Ionic compounds also conduct when molten, but not as solids.",
  "setup":"conductivity"},

 {"title":"Assignment 10-1 — Model of the Sodium Chloride Lattice",
  "aim":"To build a model showing how Na+ and Cl− ions are packed in an ionic lattice.",
  "materials":["coloured clay, or plastic balls of two colours","short sticks or wire to join them","(one colour = Na+, the other = Cl−)"],
  "steps":["Choose one colour for the sodium ions (Na+) and another for the chloride ions (Cl−).",
           "Join the balls in a regular three-dimensional arrangement so that each ion is surrounded by ions of the opposite charge.",
           "Check that six ions of opposite charge surround every ion.",
           "Display the completed lattice model in class."],
  "observation":"The ions form a neat, repeating 3-D pattern (a crystal lattice).",
  "conclusion":"In sodium chloride a huge number of oppositely charged ions pack into a regular ionic lattice — that is why it is a hard, high-melting crystalline solid.",
  "setup":"lattice"},

 {"title":"Activity 01 — Displaying Covalent Bonds",
  "aim":"To show how electrons are shared in covalent molecules.",
  "materials":["a styrofoam sheet","beads of different colours (for electrons)","markers","glue"],
  "steps":["On the styrofoam, draw the molecules studied: H2, F2, O2, N2, H2O, NH3, CH4, HCl and CCl4.",
           "Use beads of one colour for one atom's electrons and another colour for the other atom's electrons.",
           "Glue the beads in shared pairs between the atoms to show each covalent bond (single, double or triple).",
           "Display your creative model in class."],
  "observation":"Each bond appears as a shared pair (or pairs) of beads between two atoms.",
  "conclusion":"In a covalent bond atoms SHARE electron pairs — one shared pair = single bond, two pairs = double bond (O2), three pairs = triple bond (N2)."},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
