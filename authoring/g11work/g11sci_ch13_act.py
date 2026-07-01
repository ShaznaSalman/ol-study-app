# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 11 Science — Part II", "chapter": "Chapter 13: Electromagnetism and Electromagnetic Induction", "strands": "Physics"}

activities = [
 {"title": "Activity 13.1 — Detecting a Magnetic Field with a Compass",
  "aim": "To show that a magnet produces a magnetic field around it.",
  "materials": ["a compass", "pieces of glass, iron, plastic and wood", "a bar magnet"],
  "steps": ["Place the compass on a table away from metal objects.", "Bring each object close to the compass in turn and watch the needle."],
  "observation": "Only the magnet makes the needle deflect.",
  "conclusion": "A magnet produces a magnetic field around it, which a compass can detect.",
  "setup": "observe"},
 {"title": "Activity 13.2 — Magnetic Effect of a Current (Oersted)",
  "aim": "To show that a current produces a magnetic field.",
  "materials": ["a compass", "a straight copper wire", "a battery", "a switch", "connecting wires"],
  "steps": ["Place the wire along north-south above the compass and connect it to the battery through the switch.",
            "Close the switch and watch the needle; open it again.",
            "Reverse the battery; repeat with the compass above the wire."],
  "observation": "The needle deflects when current flows and returns when it stops; reversing the current or moving the compass to the other side reverses the deflection.",
  "conclusion": "A current produces a magnetic field whose direction depends on the direction of the current (right-hand grip rule).",
  "setup": "conductivity"},
 {"title": "Activity 13.3 — Force on a Current in a Magnetic Field",
  "aim": "To show that a current-carrying conductor in a magnetic field experiences a force.",
  "materials": ["a U-magnet", "two brass rods on a card", "a light conducting rod", "two dry cells", "switch", "wires"],
  "steps": ["Place the light rod across the brass rods between the poles of the magnet.", "Close the switch and observe the rod.", "Reverse the current, then reverse the magnet, observing each time."],
  "observation": "The rod rolls along the brass rods; reversing the current or the magnet reverses the direction of motion.",
  "conclusion": "A force acts on a current in a magnetic field, perpendicular to both; its direction follows Fleming's left-hand rule.",
  "setup": "conductivity"},
 {"title": "Activity 13.4 — Making a Simple DC Motor",
  "aim": "To build a motor and see electrical energy turned into motion.",
  "materials": ["insulated copper wire", "a 1.5 V dry cell", "two sewing needles", "a circular magnet", "clay", "cello tape", "knife"],
  "steps": ["Wind about 30 turns of wire into a coil, leaving straight ends.", "Scrape the insulation from only one half of each end on the same side.",
            "Mount the coil on the needles taped to the cell terminals; fix the magnet on the cell.", "Give the coil a gentle push."],
  "observation": "The coil keeps rotating.",
  "conclusion": "Forces on the coil in the magnetic field form a couple; current flows only in one half-turn so the coil keeps turning one way (a commutator does this in real motors).",
  "setup": "conductivity"},
 {"title": "Activity 13.5 — Electromagnetic Induction with a Coil and Magnet",
  "aim": "To show that a changing magnetic field induces an e.m.f.",
  "materials": ["a coil of copper wire on a thread reel", "a bar magnet", "a centre-zero galvanometer", "wires"],
  "steps": ["Connect the coil to the galvanometer.", "Push the magnet into the coil, hold it still, then pull it out.", "Repeat slowly and quickly; also move the coil instead of the magnet."],
  "observation": "The needle deflects only while the magnet or coil moves; opposite directions for in and out; larger deflection when faster.",
  "conclusion": "An e.m.f. is induced when the field linking the coil changes; its size depends on the speed, the number of turns and the strength of the magnet.",
  "setup": "conductivity"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
