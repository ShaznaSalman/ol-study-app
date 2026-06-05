# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 11 Science — Part I",
        "chapter": "Chapter 1: Living Tissues", "strands": "Biology"}

activities = [
 {"title":"Activity 1.1 — Observing Plant Tissues",
  "aim":"To observe different plant tissues under the microscope.",
  "materials":["thin lower-epidermis peel of a betel leaf","a thin section of a potato tuber","a thin cross-section of a Balsam stem","slides, cover slips","a microscope"],
  "steps":["Prepare temporary slides of each plant material.",
           "Observe each slide under the microscope.",
           "Identify the tissues formed by the cells with your teacher's help."],
  "observation":"Plant tissues appear in different forms — groups of similar cells arranged together.",
  "conclusion":"A tissue is a group of cells of common origin modified for a particular function; plants have several tissue types.",
  "setup":"microscope"},

 {"title":"Activity 1.2 — Growing Tip of a Root",
  "aim":"To relate the appearance of a root tip to its tissues.",
  "materials":["a prop/stilt root (e.g. Banyan, Pandanus or Rampe)","a hand lens"],
  "steps":["Observe the external view of the growing tip of the root.",
           "Use a hand lens to look closely.",
           "Compare the soft, light-coloured tip with the rough, dark mature region."],
  "observation":"The growing tip is soft and light-coloured; the mature part is rough and dark.",
  "conclusion":"The soft tip contains dividing meristematic tissue; the mature region contains permanent tissue.",
  "setup":"observe"},

 {"title":"Activity 1.3 — Tissues in a Dicot Stem",
  "aim":"To identify the different tissues in a plant stem.",
  "materials":["a Pumpkin or Tridax plant stem","a glass slide","a microscope"],
  "steps":["Cut a thin cross-section of the stem.",
           "Observe it under the microscope.",
           "Identify the tissue types present."],
  "observation":"Parenchyma, collenchyma and sclerenchyma are seen, along with the vascular tissues xylem and phloem.",
  "conclusion":"A stem contains simple permanent tissues (parenchyma, collenchyma, sclerenchyma) and complex tissues (xylem, phloem).",
  "setup":"microscope"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
