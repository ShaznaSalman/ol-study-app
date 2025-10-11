# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 10 Science — Part I",
        "chapter": "Chapter 11: Turning Effect of a Force", "strands": "Physics"}

activities = [
 {"title":"Activity 01 — Force Needed to Open a Door",
  "aim":"To show that the force needed to turn a door depends on the perpendicular distance from the hinge.",
  "materials":["a hinged door","a Newton balance","a rubber-sucker clamp","four marked points A, B, C, D at the same height"],
  "steps":["Mark four points A, B, C, D along the door at the same height.",
           "Attach the Newton balance to point A with the rubber-sucker clamp and pull perpendicular to the door until it just moves; record the force.",
           "Repeat at B, C and D and record each force.",
           "Work out force × perpendicular distance for each point."],
  "observation":"The nearer the point is to the hinge, the LARGER the force needed; far from the hinge the force is small. The product force × distance is about the same each time.",
  "conclusion":"The turning effect (moment) depends on the perpendicular distance from the axis — that is why handles are placed far from the hinges.",
  "setup":"door_moment"},

 {"title":"Activity 02 — Moment Depends on the Force",
  "aim":"To show that, for a fixed distance, a larger moment needs a larger force.",
  "materials":["a long calibrated strip of wood (holes O, A, B, C, D 15 cm apart)","two rubber washers","a screw nail","a drill","a Newton balance","a table or plank"],
  "steps":["Clamp the strip to the table at O with the washers and screw.",
           "Hook the Newton balance at D and pull perpendicular to the strip; record the force that just moves it.",
           "Tighten the screw half a turn and again record the force needed.",
           "Tighten it a full turn and record the force again (distance kept the same)."],
  "observation":"As the screw is tightened the force needed rises (e.g. 2 N → 5 N → 9 N), while the distance stays constant.",
  "conclusion":"When the distance is fixed, a larger moment requires a larger force — the moment depends on the magnitude of the force.",
  "setup":"pivot_stick"},

 {"title":"Activity 03 — Moment Depends on the Distance",
  "aim":"To show that, for a fixed force, a larger moment needs a larger perpendicular distance.",
  "materials":["the clamped strip of wood from Activity 2","a Newton balance","a thread loop"],
  "steps":["Loop the balance near A and find the force F1 that just turns the strip.",
           "Tighten the screw a quarter turn; keeping the SAME force F1, slide the loop towards D until the strip just turns; measure the distance from O.",
           "Tighten another quarter turn and repeat, measuring the new distance for the same force F1.",
           "Tabulate force and distance."],
  "observation":"To keep turning the tightened strip with the same force, the balance had to be moved farther from O (e.g. 15 cm → 32 cm → 55 cm).",
  "conclusion":"When the force is fixed, a larger moment requires a larger perpendicular distance — the moment depends on the distance from the axis.",
  "setup":"pivot_stick"},

 {"title":"Activity 04 — Demonstrating a Couple of Forces",
  "aim":"To show that two equal opposite forces (a couple) turn an object more easily.",
  "materials":["a strip of wood pierced at its centre and screwed to a table","two Newton balances"],
  "steps":["Screw the strip to the table through its centre so it can rotate.",
           "Attach ONE balance and measure the force F that just rotates the strip.",
           "Now attach a balance at EACH end (A and B) pulling in opposite directions, and measure the force needed at each."],
  "observation":"With two opposite forces, the force needed at each end is only about F/2.",
  "conclusion":"A couple (two equal opposite coplanar forces) rotates a body without any linear motion, and turns it more easily than a single force — as when turning a tap, screwdriver or steering wheel.",
  "setup":"couple_bar"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
