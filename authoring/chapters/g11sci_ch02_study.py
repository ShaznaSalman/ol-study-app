# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs_g11c2/"
meta = {"book": "Grade 11 Science \u2014 Part I", "chapter": "Chapter 2: Photosynthesis", "strands": "Biology"}
intro = ("**[[Photosynthesis]]** is the process by which green plants make their own food (glucose) from "
         "**carbon dioxide and water**, using **light energy** absorbed by **chlorophyll**.")
sections = [
 {"heading":"1. Factors Needed","points":[
   "**[[Light]]** \u2014 mainly **red and blue** light is absorbed; energy is converted to **chemical energy**.",
   "**[[Chlorophyll]]** \u2014 the green pigment inside **chloroplasts**.",
   "**[[Carbon dioxide]]** \u2014 enters the leaf through the **stomata**, then spreads through **intercellular spaces** to the mesophyll cells.",
   "**[[Water]]** \u2014 absorbed by **root hairs (osmosis)** and carried up by the **xylem**.",
 ]},
 {"heading":"2. The Equation","points":[
   "Light energy is changed to **chemical energy** stored in glucose.",
   "**Glucose** is the main product; **oxygen** is the by-product, released through the **stomata**.",
 ],
 "equations":[{"lhs":"Overall","rhs":"6CO2 + 6H2O → C6H12O6 + 6O2"}],
 "images":[(FIG+"g11c2_overview.png","Inputs and outputs of photosynthesis")]},
 {"heading":"3. Fate of the Products","points":[
   "Glucose is stored temporarily in the leaf as **[[starch]]**.",
   "For transport, starch is changed to **sucrose**, carried by the **phloem** to storing organs.",
   "Oxygen leaves through the stomata.",
 ]},
 {"heading":"4. Starch Test","points":[
   "1. **Boil** the leaf in water \u2014 softens it.",
   "2. Boil in **alcohol in a water bath** \u2014 removes chlorophyll (**water bath** because alcohol is **flammable**).",
   "3. Wash, add **iodine** \u2014 **blue-black** = starch present.",
   "Before experiments, **destarch** the plant by keeping it in the **dark for 48 hours**.",
 ],
 "images":[(FIG+"g11c2_starch.png","Starch test set-up")]},
 {"heading":"5. Experiments","points":[
   "**Light needed** \u2014 part covered with black polythene shows **no colour change**; uncovered part turns **blue-black**.",
   "**CO2 needed** \u2014 leaf in bag with **KOH** (absorbs CO2) shows **no starch**; leaf with water shows starch.",
   "**Chlorophyll needed** \u2014 **variegated leaf**: only green parts turn blue-black.",
   "**Oxygen produced** \u2014 aquatic plant (Hydrilla) under funnel in sunlight; gas collected **relights a glowing splinter**.",
 ]},
 {"heading":"6. Importance","points":[
   "Source of **food** and **oxygen** for almost all living things.",
   "Converts **light energy to chemical energy**; removes CO2 from the air.",
 ]},
]
if __name__ == "__main__":
    build_notes_twocol(meta, intro, sections, sys.argv[1])
