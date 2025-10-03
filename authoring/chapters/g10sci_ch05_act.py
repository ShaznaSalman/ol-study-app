# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 10 Science — Part I",
        "chapter": "Chapter 5: Friction", "strands": "Physics"}

activities = [
 {"title":"Activity 1 — Finding the Limiting Frictional Force",
  "aim":"To measure the maximum (limiting) frictional force on a block.",
  "materials":["a block of wood (weight 60 N)","a Newton balance","a horizontal table","a small ring"],
  "steps":["Fix a small ring to the block and attach the Newton balance to it.",
           "Place the block on the table and pull with a very small horizontal force (read it on the balance).",
           "Gradually increase the pulling force.",
           "Note the reading at the moment the block just begins to move."],
  "observation":"A small force does not move the block; as the force is increased, the block suddenly starts to move at a certain reading.",
  "conclusion":"The reading just as the block starts to move is the limiting (maximum) frictional force.",
  "setup":"newton_block"},

 {"title":"Activity 2 — Effect of the Nature of the Surfaces",
  "aim":"To find how the roughness of the surfaces affects the limiting friction.",
  "materials":["a block of wood (60 N)","a Newton balance","several sheets of sandpaper of different roughness"],
  "steps":["Cover the bottom of the block with the smoothest sandpaper (rough side out).",
           "Pull until the block just moves and record the limiting friction.",
           "Repeat using rougher and rougher sandpaper, recording the limiting friction each time.",
           "Compare the readings."],
  "observation":"The limiting frictional force increases as rougher sandpaper is used.",
  "conclusion":"Limiting friction depends on the nature (roughness) of the contact surfaces.",
  "setup":"sandpaper_block"},

 {"title":"Activity 3 — Effect of the Surface Area",
  "aim":"To find whether the limiting friction depends on the area of contact.",
  "materials":["a block with faces of different areas (weight 60 N)","a Newton balance","sandpaper of equal roughness"],
  "steps":["Paste equal-roughness sandpaper on the different faces of the block.",
           "Place the largest face on the table and find the limiting friction.",
           "Repeat with each of the other (smaller) faces in contact.",
           "Compare the readings."],
  "observation":"The limiting frictional force is the same for every face of the block.",
  "conclusion":"Limiting friction does NOT depend on the surface area of contact.",
  "setup":"newton_block"},

 {"title":"Activity 4 — Effect of the Normal Reaction",
  "aim":"To find how the normal reaction (weight) affects the limiting friction.",
  "materials":["three blocks of wood, each 20 N","a Newton balance"],
  "steps":["Find the limiting friction for one block on the table.",
           "Place a second block on the first and find the limiting friction again.",
           "Add the third block and record the limiting friction once more."],
  "observation":"The limiting frictional force increases as more blocks (more weight) are stacked.",
  "conclusion":"Limiting friction increases as the normal reaction (weight) between the surfaces increases.",
  "setup":"stacked_blocks"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
