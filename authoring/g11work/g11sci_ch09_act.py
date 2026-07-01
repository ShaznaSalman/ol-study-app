# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 11 Science — Part II", "chapter": "Chapter 9: Heat", "strands": "Physics"}

activities = [
 {"title": "Heat Flow and Thermal Equilibrium",
  "aim": "To show that heat flows from a hotter body to a colder body until their temperatures are equal.",
  "materials": ["a heated iron block", "a vessel of cold water", "thermometer", "stirrer"],
  "steps": ["Measure the temperature of the cold water.", "Put the hot iron block into the water and stir.", "Record the temperature every minute until it stops changing."],
  "observation": "The water temperature rises and then becomes steady; the iron block cools.",
  "conclusion": "Heat flows from the hotter iron to the colder water until both reach the same temperature (thermal equilibrium).",
  "setup": "beaker_stir"},
 {"title": "Activity 9.2 — Comparing Heat Capacities",
  "aim": "To show that different substances and different masses need different amounts of heat for the same temperature rise.",
  "materials": ["three identical beakers", "water", "coconut oil", "three thermometers", "three identical burners or candles", "stirrer"],
  "steps": ["Put a measured volume of water in beaker A, an equal volume of coconut oil in beaker B and twice the volume of water in beaker C.",
            "Record the starting temperatures.",
            "Heat all three equally for about 5 minutes and record the temperatures again."],
  "observation": "The coconut oil shows the greatest temperature rise; the larger mass of water shows the smallest rise.",
  "conclusion": "The temperature rise depends on the substance (specific heat capacity) and the mass: Q = mcθ.",
  "setup": "two_beakers"},
 {"title": "Activity 9.3 — Expansion of Solids (Ball and Ring)",
  "aim": "To show that solids expand on heating and contract on cooling.",
  "materials": ["a metal ball with a holder", "a ring through which the cold ball just passes", "Bunsen burner"],
  "steps": ["Check that the cold ball passes through the ring.", "Heat the ball strongly and try again.", "Let the ball cool and try again."],
  "observation": "The hot ball does not pass through; after cooling it passes again.",
  "conclusion": "The ball expanded when heated and contracted when cooled.",
  "setup": "ball_ring"},
 {"title": "Activity 9.4 — Expansion of Liquids",
  "aim": "To show that liquids expand when heated.",
  "materials": ["test tube or flask filled with coloured water", "stopper with a narrow glass tube", "vessel of warm water"],
  "steps": ["Fit the stopper and tube so the coloured water rises into the tube; mark the level.", "Place the tube in warm water and watch the level."],
  "observation": "The level first falls slightly, then rises well above the mark.",
  "conclusion": "The glass expands first (level falls), then the liquid expands more than the glass (level rises). Liquids expand on heating; thermometers use this.",
  "setup": "simple_tube"},
 {"title": "Activity 9.5 — Expansion of Gases",
  "aim": "To show that air expands when heated.",
  "materials": ["an empty plastic bottle", "a balloon", "ice", "hot water", "two vessels"],
  "steps": ["Cool the open bottle in ice, then fit the balloon over its mouth.", "Stand the bottle in hot water.", "Take it out and leave it in the room."],
  "observation": "The balloon inflates in hot water and shrinks again as the bottle cools.",
  "conclusion": "Air expands when heated and contracts when cooled.",
  "setup": "bottle_balloon"},
 {"title": "Convection Currents in Water",
  "aim": "To show heat transfer by convection.",
  "materials": ["beaker of water", "a potassium permanganate crystal", "Bunsen burner", "tripod and gauze"],
  "steps": ["Drop a crystal gently to one side of the bottom of the beaker.", "Heat the water gently just below the crystal.", "Watch the purple colour."],
  "observation": "Purple water rises above the heated region, moves across the top and sinks on the other side.",
  "conclusion": "Heated water expands, becomes less dense and rises; cooler water sinks to replace it, forming a convection current.",
  "setup": "convection"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
