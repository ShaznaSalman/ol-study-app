# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 11 Science — Part II", "chapter": "Chapter 11: Electronics", "strands": "Physics"}

activities = [
 {"title": "Activity 11.1 — Forward and Reverse Bias of a Diode",
  "aim": "To show that a diode conducts in one direction only.",
  "materials": ["1N-4001 diode", "2.5 V torch bulb", "two 1.5 V cells", "switch", "circuit board", "wires"],
  "steps": ["Connect the diode, bulb, switch and battery in series with the anode towards the positive terminal.",
            "Close the switch and observe the bulb.",
            "Reverse only the battery and close the switch again."],
  "observation": "The bulb lights in the first case but not when the battery is reversed.",
  "conclusion": "A diode conducts when forward biased and blocks current when reverse biased.",
  "setup": "conductivity"},
 {"title": "Activity 11.2 — Rectifying the Output of a Dynamo",
  "aim": "To convert alternating current into direct current.",
  "materials": ["bicycle dynamo or AC generator", "four 1N-4001 diodes", "centre-zero galvanometer", "100 Ω rheostat", "solder"],
  "steps": ["Connect the dynamo directly to the galvanometer through the rheostat and turn it slowly; note the needle.",
            "Build a bridge of four diodes and connect the dynamo to its input and the galvanometer to its output.",
            "Turn the dynamo again."],
  "observation": "Without the bridge the needle swings both ways; with the bridge it deflects in one direction only.",
  "conclusion": "The bridge rectifier makes both half-cycles flow the same way through the load: full-wave rectification.",
  "setup": "conductivity"},
 {"title": "Activity 11.4 — Current Amplification by a Transistor",
  "aim": "To show that a small base current controls a large collector current.",
  "materials": ["2SD-400 transistor", "two 2.5 V bulbs", "two battery holders with cells", "two switches", "10 kΩ variable resistor", "circuit board"],
  "steps": ["Build the input circuit (switch S1, 3 V battery, variable resistor, bulb L1) to the base and the output circuit (switch S2, 6 V battery, bulb L2) to the collector.",
            "Adjust the variable resistor so that L1 just glows.",
            "Close and open S1 and S2 in turn and record the brightness of each bulb."],
  "observation": "L2 lights only when S1 is closed; L1 glows dimly while L2 glows brightly.",
  "conclusion": "A collector current flows only when there is a base current; a small IB gives a large IC (current amplification).",
  "setup": "conductivity"},
 {"title": "Activity 11.6 — Automatic Dusk Switch with an LDR",
  "aim": "To build a circuit that switches a lamp on when it gets dark.",
  "materials": ["D-400 transistor", "LDR", "10 kΩ variable resistor", "2.5 V bulb", "3 V battery", "circuit board"],
  "steps": ["Connect the variable resistor and LDR as a potential divider feeding the base; connect the bulb in the collector circuit.",
            "Cover the LDR with a finger and adjust the variable resistor until the bulb just lights.",
            "Remove the finger to let light fall on the LDR."],
  "observation": "The bulb lights when the LDR is covered and goes off in light.",
  "conclusion": "In darkness the LDR resistance rises, the base voltage exceeds 0.7 V and the transistor switches the lamp on: an automatic switch.",
  "setup": "conductivity"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
