# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 10 Science — Part II",
        "chapter": "Chapter 19: Current Electricity", "strands": "Physics"}

activities = [
 {"title":"Activity 19.1 — Current from Static Charge",
  "aim":"To show that moving electrostatic charges make an electric current.",
  "materials":["a PVC rod","a piece of polythene","a neon bulb","connecting wires","a stand"],
  "steps":["Connect the neon bulb with wires; earth one terminal.",
           "Charge the PVC rod by rubbing it with polythene.",
           "Touch the bulb's terminal with the charged rod.",
           "Repeat several times and watch the bulb."],
  "observation":"The neon bulb flashes/lights as the stored charges flow through it.",
  "conclusion":"When stored electrostatic charges begin to flow through a conductor, they form an electric current."},

 {"title":"Activity 19.2 — A Potential Difference is Needed",
  "aim":"To show that a current flows only when there is a potential difference.",
  "materials":["two dry cells","connecting wires","a voltmeter","an ammeter","a bulb"],
  "steps":["Connect the cells to the bulb in three ways: (1) both + terminals to the bulb, (2) both − terminals, (3) one + and one −.",
           "For each, read the voltmeter (across the bulb) and the ammeter (current).",
           "Note whether the bulb lights."],
  "observation":"The bulb lights only in connection 3 — the only case with a potential difference across it.",
  "conclusion":"A current flows through a conductor only when there is a potential difference across it."},

 {"title":"Activity 19.3 — Ohm's Law",
  "aim":"To show that V/I is constant for a conductor at constant temperature.",
  "materials":["a nichrome wire coil","a voltmeter","an ammeter","a rheostat","two dry cells","a switch","connecting wires"],
  "steps":["Connect the coil with the ammeter in series and the voltmeter across it; use the rheostat to vary the current.",
           "Close the switch briefly, read V and I, then open it quickly (to keep the temperature constant).",
           "Adjust the rheostat and take at least five sets of readings.",
           "Work out V/I for each set."],
  "observation":"The ratio V/I is the same for every reading (at constant temperature).",
  "conclusion":"At constant temperature the current is proportional to the voltage (Ohm's law); the constant V/I is the resistance R, so V = IR."},

 {"title":"Activity 19.4/19.5 — Resistance Factors & Resistors",
  "aim":"To find what the resistance of a wire depends on, and how a resistor controls current.",
  "materials":["nichrome wires of different thickness and length","copper and iron wires","dry cells, ammeter, switch","a bulb and resistors of 5, 10 and 20 "+"Ω"],
  "steps":["Pass current through nichrome wires of different cross-section, then different length, then through copper and iron of the same size; compare the currents.",
           "Then connect resistors of 5 Ω, 10 Ω and 20 Ω in turn in series with the bulb.",
           "Observe the brightness of the bulb for each resistor."],
  "observation":"Current changes with cross-section, length and material; the bulb grows dimmer as the resistor value increases.",
  "conclusion":"Resistance depends on length, cross-sectional area and material. A larger resistance gives a smaller current (dimmer bulb)."},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
