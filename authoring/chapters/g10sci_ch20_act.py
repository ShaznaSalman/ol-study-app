# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 10 Science — Part II",
        "chapter": "Chapter 20: Inheritance", "strands": "Biology"}

activities = [
 {"title":"Activity 20.1 — Family Inherited Characteristics",
  "aim":"To show that characteristics are inherited from one generation to the next.",
  "materials":["a table of inherited traits (earlobes, tongue-folding, dimples, hair type, thumb position)","information from relatives on both sides"],
  "steps":["List the common inherited traits in a table.",
           "Record the trait for your mother's and father's relatives.",
           "Mark your own trait for each one.",
           "Look for traits that passed to you and any that seem to skip a generation."],
  "observation":"Most of the parents' traits appear in the next generation; a few traits may be absent in you but present in earlier generations.",
  "conclusion":"Characteristics are inherited and passed from generation to generation — and a trait can 'skip' a generation (recessive), reappearing later.",
  "setup":"observe"},

 {"title":"Activity 20.2 — The Bead (Probability) Experiment",
  "aim":"To model how gametes combine randomly and obtain the 1 : 2 : 1 ratio.",
  "materials":["two vessels, each with 50 white (W) and 50 red (R) beads","a tally sheet"],
  "steps":["Take one bead from EACH vessel at the same time and note the colour pair (RR, RW, WR, WW) with a tally mark.",
           "Return the beads to the SAME vessels and mix.",
           "Repeat 50 times and tabulate the tallies.",
           "Count each pair and work out the probabilities."],
  "observation":"RR ≈ 1/4, WW ≈ 1/4, and RW + WR ≈ 2/4 — giving a ratio close to 1 : 2 : 1.",
  "conclusion":"Random pairing of gametes gives the 1 : 2 : 1 ratio, matching the F2 genotype ratio (TT : Tt : tt) of Mendel's monohybrid cross."},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
