# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 10 Science — Part I",
        "chapter": "Chapter 3: Structure of Matter", "strands": "Chemistry"}

activities = [
 {"title":"Activity 1 — Observing Sodium Metal",
  "aim":"To observe the physical properties and reactivity of sodium metal. (Do this only under your teacher's directions.)",
  "materials":["a piece of sodium metal (stored under paraffin oil / kerosene)","forceps","a knife","a dry surface"],
  "steps":["Observe and note how the sodium is stored in the laboratory.",
           "Using forceps, take out a small piece of sodium and place it on a dry surface.",
           "Cut the piece with a knife and observe the freshly cut surface.",
           "Leave it in the air for about five minutes and note the change."],
  "observation":"Sodium is soft and easily cut; the freshly cut surface is silvery and shiny, but it tarnishes (loses its lustre) after a few minutes in air.",
  "conclusion":"Sodium is a soft, very reactive metal; it reacts quickly with oxygen in the air, so it is stored under paraffin oil / kerosene.",
  "setup":"observe"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
