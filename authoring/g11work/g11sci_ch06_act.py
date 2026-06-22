# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 11 Science — Part I", "chapter": "Chapter 6: Human Body Processes", "strands": "Biology"}

activities = [
 {"title": "Starch Digestion in the Mouth",
  "aim": "To show that saliva begins the digestion of starch.",
  "materials": ["a piece of bread or a little cooked rice", "two test tubes", "starch solution", "iodine solution", "saliva (diluted)", "warm water bath"],
  "steps": ["Chew bread or rice for a few minutes and notice the taste.",
            "Put equal starch solution in two tubes; add diluted saliva to one and water to the other.",
            "Keep both in warm water for 15 minutes and then add iodine to each."],
  "observation": "The food becomes sweet on chewing. The tube with water turns blue-black; the tube with saliva shows little or no blue-black colour.",
  "conclusion": "Salivary amylase digests starch into maltose, which tastes sweet; digestion starts in the mouth.",
  "setup": "two_tubes"},
 {"title": "Activity 6.1 — Model of Breathing (Bell Jar)",
  "aim": "To demonstrate how air enters and leaves the lungs.",
  "materials": ["small bell jar", "Y-shaped glass tube", "cork with a bore", "two balloons", "rubber sheet", "rubber bands"],
  "steps": ["Fix the balloons to the Y-tube, pass it through the cork and fit it into the bell jar.",
            "Tie the rubber sheet across the open base.",
            "Pull the sheet down, then release it, and observe the balloons."],
  "observation": "When the sheet is pulled down the balloons inflate; when it is released they deflate.",
  "conclusion": "Increasing the volume of the chest lowers the pressure and air enters the lungs (inhalation); decreasing it pushes air out (exhalation). The sheet acts like the diaphragm.",
  "setup": "lung_model"},
 {"title": "Activity 6.2 — Internal Structure of a Kidney",
  "aim": "To identify the parts of a kidney.",
  "materials": ["a goat or cow kidney (or a model)", "dissecting tray", "scalpel (teacher)", "hand lens"],
  "steps": ["Observe the external shape and the renal artery, renal vein and ureter.",
            "With the teacher's help, cut the kidney lengthwise.",
            "Identify the cortex, medulla, pyramids and pelvis."],
  "observation": "An outer darker cortex, an inner medulla with cone-shaped pyramids, and a hollow pelvis leading to the ureter are seen.",
  "conclusion": "Nephrons in the cortex and medulla filter blood; urine collects in the pelvis and passes down the ureter.",
  "setup": "specimen"},
 {"title": "Activity 6.3 — Blood Flow in Capillaries",
  "aim": "To observe blood moving through capillaries.",
  "materials": ["a small live fish or tadpole", "glass slide", "wet cotton wool", "light microscope"],
  "steps": ["Place the fish on the slide and cover the gills with wet cotton wool.",
            "Observe the thin tail fin under the low power of the microscope.",
            "Return the fish to water quickly."],
  "observation": "Blood cells are seen moving in single file through very fine vessels.",
  "conclusion": "Blood flows continuously through capillaries, where exchange with the tissues takes place.",
  "setup": "fish_slide"},
 {"title": "Activity 6.4 — Structure of the Heart",
  "aim": "To observe the external and internal structure of a mammalian heart.",
  "materials": ["a goat heart or a model", "dissecting tray", "scalpel (teacher)"],
  "steps": ["Identify the aorta, pulmonary artery, vena cava and pulmonary veins.",
            "Cut open the heart (teacher) and identify the four chambers and the valves.",
            "Compare the thickness of the walls of the atria and ventricles."],
  "observation": "There are two thin-walled atria and two thick-walled ventricles; the left ventricle wall is the thickest; bicuspid and tricuspid valves lie between atria and ventricles.",
  "conclusion": "The left ventricle has the thickest muscle because it pumps blood to the whole body; valves keep blood flowing one way.",
  "setup": "specimen"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
