# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich, build_notes_twocol

meta = {"book": "Grade 10 Science — Part I",
        "chapter": "Chapter 1: Chemical Basis of Life",
        "strands": "Biology"}

activities = [
 {"title":"Test 1 — Starch (Iodine Test)",
  "aim":"To test for the presence of starch in a food.",
  "materials":["a small amount of food","water","iodine solution","mortar / test tube"],
  "steps":["Grind a small amount of the food well with water.","Add a drop of iodine solution to the mixture."],
  "observation":"A purplish-blue colour appears.",
  "conclusion":"Starch is present in the food.",
  "setup":"simple_tube",
  "result":[["iodine","#7a5a2e"],["purplish blue","#3a2f7a"]]},

 {"title":"Test 2 — Glucose (Benedict's Test)",
  "aim":"To test for glucose (a reducing sugar).",
  "materials":["glucose solution","Benedict's solution","test tube","water bath"],
  "steps":["Take a little glucose solution into a test tube.","Add a few drops of Benedict's solution.","Immerse the test tube in a water bath and heat."],
  "observation":"The colour changes: blue → green → yellow → orange → brick-red precipitate.",
  "conclusion":"Glucose (a reducing sugar) is present.",
  "setup":"waterbath",
  "result":[["blue","#1f6fd6"],["green","#3ea33e"],["yellow","#e6c62e"],["orange","#e8862e"],["brick red","#9e3b26"]]},

 {"title":"Test 3 — Sucrose (Benedict's after Hydrolysis)",
  "aim":"To show that sucrose must first be broken down before it reacts with Benedict's solution.",
  "materials":["sucrose solution","Benedict's solution","dilute sulphuric acid (H2SO4)","test tube","water bath"],
  "steps":["Add Benedict's solution to a sucrose solution and heat — observe.","To a fresh sugar solution add a few drops of dilute sulphuric acid and heat.","Now add a few drops of Benedict's solution and heat again."],
  "observation":"At first there is no colour change; after hydrolysis the colour changes to a brick-red precipitate.",
  "conclusion":"Sucrose is a non-reducing sugar; it must be hydrolysed into reducing sugars before it gives a positive Benedict's test.",
  "setup":"waterbath",
  "result":[["blue (no change)","#1f6fd6"],["brick red","#9e3b26"]]},

 {"title":"Test 4 — Protein (Biuret Test)",
  "aim":"To test for the presence of protein.",
  "materials":["ground dhal or egg-white solution","sodium hydroxide (NaOH)","copper sulphate (CuSO4)","test tube"],
  "steps":["Take the dhal / egg-white solution into a test tube.","Add an excess amount of sodium hydroxide.","Add a few drops of copper sulphate."],
  "observation":"The solution turns purple.",
  "conclusion":"Protein is present in the food.",
  "setup":"simple_tube",
  "result":[["blue (CuSO4)","#1f6fd6"],["purple","#6a2f8a"]]},

 {"title":"Test 5 — Lipid (Sudan III Test)",
  "aim":"To test for the presence of lipids (fats/oils).",
  "materials":["coconut oil or gingelly oil","Sudan III reagent","test tube"],
  "steps":["Add some oil into a test tube.","Add Sudan III reagent into it."],
  "observation":"Red fat globules appear.",
  "conclusion":"Lipid is present.",
  "setup":"globules_tube",
  "result":[["red fat globules","#c0352b"]]},

 {"title":"Activity 01 — Action of Amylase on Starch",
  "aim":"To show that the enzyme amylase breaks down starch.",
  "materials":["starch solution","amylase (filtered juice of ground germinating green gram / mung seedlings)","test tube","white porcelain tile","iodine solution","water","a stop watch"],
  "steps":["Put 2 ml of starch solution into a test tube.","Add 2 ml of amylase and mix well.","After 2 minutes, place a drop of the mixture on a white tile and add a drop of iodine.","Repeat this every 2 minutes for about 20 minutes."],
  "observation":"The blue-black colour given with iodine gradually fades and finally shows only the colour of iodine (yellow/brown).",
  "conclusion":"Amylase converts starch into maltose, so after 20 minutes no starch remains to give the blue colour.",
  "setup":"tile_test",
  "result":[["blue-black","#241f4a"],["yellow-brown","#c79a3a"]]},

 {"title":"Activity 02 — Water as a Constituent of Food",
  "aim":"To show that food contains water.",
  "materials":["meat","egg shell","plant leaves","crucibles","a glass sheet","anhydrous cobalt chloride / anhydrous copper sulphate"],
  "steps":["Dry and crush the meat, egg shell and leaves separately.","Put them separately into crucibles and heat.","Hold a glass sheet above each crucible while heating.","Test the liquid drops on the glass with cobalt chloride / copper sulphate."],
  "observation":"Blue anhydrous cobalt chloride turns pink; white anhydrous copper sulphate turns blue.",
  "conclusion":"Water is formed on the glass sheet, so the food contains water as a constituent.",
  "setup":"crucible_glass",
  "result":[["cobalt → pink","#e36fa0"],["copper → blue","#1f6fd6"]]},

 {"title":"Activity 03 — Carbon in Bio-molecules",
  "aim":"To show that bio-molecules contain carbon.",
  "materials":["several crucibles","spinach stems","a piece of fish","chick pea"],
  "steps":["Make a pulp by crushing each material separately.","Put them separately into crucibles and heat strongly.","Rub the final residue against a white paper."],
  "observation":"Black (coal) lines are seen on the paper.",
  "conclusion":"The food contains carbon (C).",
  "setup":"crucible_paper",
  "result":[["black carbon residue","#222222"]]},

 {"title":"Activity 04 — Nitrogen in Bio-molecules",
  "aim":"To show that bio-molecules (proteins) contain nitrogen.",
  "materials":["two test tubes","sodium hydroxide solution","copper sulphate solution","egg white","a piece of fish"],
  "steps":["Crush the fish thoroughly, add water, mix and filter.","Put 2 ml of the fish extract and egg white into separate test tubes.","Add an equal volume of sodium hydroxide to each.","Add a few drops of copper sulphate."],
  "observation":"A purple colour appears in the solution.",
  "conclusion":"Protein is present; since nitrogen is a constituent of protein, the tissue contains nitrogen.",
  "setup":"two_tubes",
  "result":[["colourless","#eeeeee"],["purple","#6a2f8a"]]},
]

intro = ("All living bodies are built from chemical compounds formed by about **25** of the "
         "**92** natural elements. The four commonest are [[Carbon, Hydrogen, Oxygen and Nitrogen]]. "
         "Compounds are **organic** (contain carbon) or **inorganic** (no carbon).")

sections = [
 {"heading":"1. Elements of Life","points":[
   "About **25** of the **92** natural elements are found in living bodies.",
   "Four commonest elements: [[Carbon, Hydrogen, Oxygen, Nitrogen]].",
   "By mass: [[Oxygen 65%]], Carbon 18%, Hydrogen 10%, Nitrogen 3%, others 4%.",
   "Other essential elements: **S, P, Na, K, Ca, Mg, Fe, Cl** (and trace **I**).",
 ]},
 {"heading":"2. Organic & Inorganic Compounds","points":[
   "**Organic** = contain carbon; **Inorganic** = do not contain carbon.",
   "Carbon-containing but inorganic: [[CO2, CO, carbonates, bicarbonates]].",
   "Four main bio-molecules: [[Carbohydrates, Proteins, Lipids, Nucleic acids]] (vitamins are organic too).",
   "Essential inorganic substances: **water, minerals, gases**.",
 ]},
 {"heading":"3. Carbohydrates","points":[
   "**Most abundant** organic compound on earth; made in **photosynthesis**.",
   "Contain C, H, O with [[H:O = 2:1]]; general formula **Cx(H2O)y**.",
   "**Monosaccharides** (glucose, C6H12O6) → **Disaccharides** (maltose, sucrose, lactose; C12H22O11) → **Polysaccharides** (cellulose, starch, glycogen).",
   "[[Starch = plant store]]; [[Glycogen = animal store]]; **Cellulose** = plant cell wall (not digested, prevents constipation).",
   "**Lactose** is the only sugar absent in plants.",
 ]},
 {"heading":"4. Proteins","points":[
   "Always contain [[C, H, O, N]] (sometimes **S**); **~17%** of the mature human body.",
   "Made of [[20 different amino acids]]; simplest is **Glycine** (R = H).",
   "Each amino acid has an **amino group (NH2)** and a **carboxyl group (COOH)**.",
   "**Essential amino acids** must be taken in food.",
   "Uses: energy, structure (**keratin**), **enzymes**, hormones, antibodies.",
 ]},
 {"heading":"5. Lipids","points":[
   "**Fats** (solid) and **oils** (liquid); contain C, H, O but **less oxygen** than carbohydrates.",
   "Insoluble in water; soluble in organic solvents. Formed from [[fatty acids + glycerol]].",
   "**Saturated** = single bonds (solid); **unsaturated** = double bonds (liquid).",
   "Uses: energy ([[most energy]]), cell membrane (phospholipids, cholesterol), insulation, protecting organs, some hormones.",
 ]},
 {"heading":"6. Nucleic Acids","points":[
   "Polymers of **nucleotides**; contain [[C, H, O, N, P]].",
   "Nucleotide = **nitrogenous base + pentose sugar + phosphate**.",
   "[[DNA]] transfers genetic characters to the next generation; [[RNA]] carries out protein synthesis.",
 ]},
 {"heading":"7. Water, Minerals & Vitamins","points":[
   "Water is [[~2/3 of body weight]]; properties: good solvent, coolant (high specific heat), cohesion/adhesion, ice floats.",
   "Minerals **~7%** of body weight (¾ is **Ca and P**); **macro-** vs **trace** elements.",
   "Deficiencies: **Fe → anaemia**, **Ca → osteoporosis**, **I → affects thyroxin/intelligence**.",
   "[[B & C are water-soluble]]; [[A, D, E, K are fat-soluble]].",
   "Deficiencies: **A → night blindness**, **B → beriberi**, **C → scurvy**, **D → rickets**, **K → poor blood clotting**.",
 ]},
 {"heading":"Quick Test Table","points":[
   "Starch + iodine → [[purplish blue]].",
   "Glucose + Benedict's (heat) → [[brick-red precipitate]].",
   "Protein + NaOH + CuSO4 (Biuret) → [[purple]].",
   "Lipid + Sudan III → [[red fat globules]].",
   "Water: cobalt chloride blue→pink; copper sulphate white→blue.",
 ]},
]

if __name__ == "__main__":
    base = sys.argv[1] if len(sys.argv) > 1 else "."
    build_activities_rich(meta, activities, os.path.join(base, "G10-Sci-I - Chapter 01 - Activities.pdf"))
    build_notes_twocol(meta, intro, sections, os.path.join(base, "G10-Sci-I - Chapter 01 - Short Notes.pdf"))
