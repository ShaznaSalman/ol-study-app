# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 10 Science — Part II",
        "chapter": "Chapter 13: Classification of Organisms", "strands": "Biology"}

activities = [
 {"title":"Activity 13.1 — Grouping Organisms",
  "aim":"To show that organisms can be grouped (classified) by their shared characteristics.",
  "materials":["pictures of fifteen different species of organisms","paper to record groups"],
  "steps":["Identify each species in the set of pictures.",
           "Group the organisms using suitable criteria (e.g. habitat, body features, feeding).",
           "Compare your grouping with those of other students and discuss the criteria used."],
  "observation":"Different students group the same organisms in different ways, depending on the criteria chosen.",
  "conclusion":"Grouping organisms by common characteristics is classification; a natural classification uses evolutionary relationships rather than simple features.",
  "setup":"observe"},

 {"title":"Activity 13.2 — Observing Mucor (Fungi) on Bread",
  "aim":"To grow and observe a fungal mycelium under the microscope.",
  "materials":["a slice of bread","water","a glass rod","a glass slide and coverslip","a microscope"],
  "steps":["Add a few drops of water to a slice of bread and leave it for about two days.",
           "A white/grey fungal mycelium (Mucor) grows on the bread.",
           "Pick up a little mycelium with a glass rod and place it on a slide.",
           "Cover with a coverslip and observe under the microscope."],
  "observation":"A branching thread-like mycelium with round reproductive structures is seen.",
  "conclusion":"Fungi (kingdom Fungi) are eukaryotic, grow as a mycelium, feed on organic matter and reproduce by spores.",
  "setup":"microscope"},

 {"title":"Activity 13.3 — Comparing Monocot and Dicot Roots",
  "aim":"To compare the root systems and features of a monocot and a dicot.",
  "materials":["a paddy or grass plant (monocot)","a Kuppameni / Kuppamenia plant (dicot)","water to wash the roots"],
  "steps":["Carefully uproot a paddy/grass plant and a Kuppameni plant.",
           "Wash each root system gently in water.",
           "Compare the roots, stems, leaf venation and flowers of the two plants."],
  "observation":"The paddy has a fibrous root system (no tap root) with parallel-veined leaves; the Kuppameni has a tap root with lateral roots and net (reticulate) venation.",
  "conclusion":"Monocots (1 cotyledon) have fibrous roots and parallel venation; dicots (2 cotyledons) have a tap root, reticulate venation and secondary growth.",
  "setup":"roots_compare"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
