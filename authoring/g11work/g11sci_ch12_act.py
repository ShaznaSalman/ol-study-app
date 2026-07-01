# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 11 Science — Part II", "chapter": "Chapter 12: Electrochemistry", "strands": "Chemistry"}

activities = [
 {"title": "Activity 12.1.2 — A Simple Zinc-Copper Cell",
  "aim": "To show that a chemical reaction can produce an electric current.",
  "materials": ["a beaker", "zinc and copper strips", "dilute sulphuric acid", "connecting wires", "an ammeter"],
  "steps": ["Dip the zinc and copper strips into the acid without touching.", "Connect them through the ammeter.", "Observe the ammeter and both strips."],
  "observation": "The ammeter deflects; the zinc slowly dissolves; hydrogen bubbles form on the copper.",
  "conclusion": "Zn → Zn^{2+} + 2e (oxidation, anode, −); electrons flow to copper where 2H^{+} + 2e → H2 (reduction, cathode, +).",
  "setup": "conductivity"},
 {"title": "Activity 12.2.1 — Which Liquids Conduct Electricity?",
  "aim": "To classify liquids as electrolytes or non-electrolytes.",
  "materials": ["carbon electrodes", "two 1.5 V cells", "ammeter", "wires", "beakers of coconut oil, kerosene, distilled water, acidified water, salt solution, ethanol"],
  "steps": ["Dip the electrodes into each liquid in turn, rinsing between tests.", "Note whether the ammeter deflects."],
  "observation": "Only acidified water and salt solution give a deflection.",
  "conclusion": "Solutions containing mobile ions are electrolytes; covalent liquids and pure water are non-electrolytes.",
  "setup": "conductivity"},
 {"title": "Electrolysis of Aqueous Sodium Chloride and Copper Sulphate",
  "aim": "To identify the products of electrolysis of two aqueous solutions.",
  "materials": ["carbon rods", "9 V battery", "wires", "salt solution", "copper sulphate solution", "beakers"],
  "steps": ["Pass current through salt solution between carbon rods; observe both electrodes.",
            "Repeat with copper sulphate solution and watch the cathode and the colour of the solution."],
  "observation": "Salt: gas at both electrodes (chlorine smell at the anode). Copper sulphate: copper coats the cathode, bubbles at the anode, blue colour fades.",
  "conclusion": "Brine gives H2 (cathode) and Cl2 (anode) leaving NaOH; CuSO4 gives Cu (cathode) and O2 (anode).",
  "setup": "conductivity"},
 {"title": "Electrolysis of Acidulated Water",
  "aim": "To show that water decomposes into hydrogen and oxygen.",
  "materials": ["plastic cup with two carbon rods sealed through the base", "water with a little dilute H2SO4", "two test tubes", "9 V battery"],
  "steps": ["Fill the cup and two inverted test tubes with acidulated water over the rods.", "Pass current and collect the gases.", "Compare the volumes and test with a burning and a glowing splinter."],
  "observation": "Gas collects in both tubes; the cathode tube has about twice the volume; it pops with a burning splinter; the other relights a glowing splinter.",
  "conclusion": "2H2O → 2H2 (cathode) + O2 (anode); hydrogen and oxygen form in the ratio 2 : 1.",
  "setup": "conductivity"},
 {"title": "Copper-Plating an Iron Spoon",
  "aim": "To electroplate an object with copper.",
  "materials": ["clean iron spoon", "copper plate", "copper sulphate solution", "9 V battery", "wires"],
  "steps": ["Connect the spoon to the negative terminal and the copper plate to the positive terminal.", "Dip both into the copper sulphate solution together.", "Leave for some minutes and observe."],
  "observation": "A pink-brown copper layer forms on the spoon; the copper plate slowly wears away.",
  "conclusion": "Anode: Cu → Cu^{2+} + 2e; cathode: Cu^{2+} + 2e → Cu. The object to be plated is the cathode.",
  "setup": "conductivity"},
 {"title": "Conditions Needed for Rusting",
  "aim": "To find whether air and water are needed for iron to rust.",
  "materials": ["three boiling tubes", "iron nails cleaned in dilute HCl", "tap water", "boiled water", "coconut oil", "anhydrous calcium chloride", "stoppers"],
  "steps": ["Tube A: nail in tap water (air and water).", "Tube B: nail in freshly boiled water covered with a layer of oil (no air).", "Tube C: nail with anhydrous calcium chloride in a stoppered tube (no water).", "Leave for two days and observe."],
  "observation": "Only the nail in tube A rusts.",
  "conclusion": "Both oxygen (air) and water are needed for iron to rust.",
  "setup": "two_tubes"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
