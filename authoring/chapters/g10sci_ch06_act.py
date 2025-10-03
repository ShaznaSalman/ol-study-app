# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 10 Science — Part I",
        "chapter": "Chapter 6: Structure and Functions of the Plant and Animal Cell",
        "strands": "Biology"}

activities = [
 {"title":"Activity 01 — Studying Animal Cells (Cheek Cells)",
  "aim":"To observe animal cells under the light microscope.",
  "materials":["a sample of cheek cells","a glass slide","a cover slip","a light microscope","water","a (yoghurt) spoon"],
  "steps":["Wash the mouth, then gently scrape the inner side of the cheek with a spoon.",
           "Put a drop of water on a clean glass slide and transfer the specimen onto it.",
           "Lower a cover slip carefully without trapping any air bubbles.",
           "Observe the cells through the light microscope."],
  "observation":"Separate, roughly rounded cells are seen, each with a cell membrane, cytoplasm and a central nucleus (no cell wall).",
  "conclusion":"Animal (cheek) cells have a plasma membrane, cytoplasm and a nucleus but no cell wall, chloroplasts or large vacuole.",
  "setup":"microscope"},

 {"title":"Activity 02 — Studying Plant Cells (Onion Peel)",
  "aim":"To observe plant cells under the light microscope.",
  "materials":["an onion peel (inner fleshy tissue)","a watch glass","a glass slide","a cover slip","a paint brush","a light microscope","water"],
  "steps":["Cut an onion and remove a thin peel from the inner fleshy tissue.",
           "Transfer the peel to a watch glass containing water.",
           "Put a water drop on a clean slide and move the peel onto it with a paint brush.",
           "Cover with a cover slip (no air bubbles) and observe through the microscope."],
  "observation":"Regular, box-shaped cells are seen, each with a cell wall, cytoplasm, a nucleus and a large vacuole.",
  "conclusion":"Plant (onion) cells have a cell wall and a large vacuole in addition to the membrane, cytoplasm and nucleus.",
  "setup":"microscope"},

 {"title":"Activity 03 — Studying Cell Organelles",
  "aim":"To identify cells and organelles using prepared slides and electron micrographs.",
  "materials":["permanent (prepared) slides","electron micrographs of organelles","a light microscope"],
  "steps":["With your teacher's help, observe the permanent slides under the light microscope and identify cells and organelles.",
           "Study the detailed structure of the organelles using the electron micrographs."],
  "observation":"Larger structures (nucleus, cell wall, vacuole) are visible under the light microscope; fine organelles are seen only in the electron micrographs.",
  "conclusion":"Most organelles are too small for the light microscope and need an electron microscope to be seen clearly.",
  "setup":"microscope"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
