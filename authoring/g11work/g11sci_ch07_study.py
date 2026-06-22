# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11c7') + '/'
meta = {"book": "Grade 11 Science — Part I", "chapter": "Chapter 7: Acids, Bases and Salts", "strands": "Chemistry"}
intro = ("An **[[acid]]** releases **H+ ions** in water; a **[[base]]** increases the **OH- ion** concentration. "
         "Acids and bases react to form a **salt and water** (**neutralisation**).")
sections = [
 {"heading": "1. Acids", "points": [
   "Laboratory acids: **HCl, HNO3, H2SO4**; everyday: lime juice, vinegar (acetic acid), vitamin C.",
   "**Strong acids** ionise **completely** (HCl, H2SO4, HNO3); **weak acids** ionise **partly** (CH3COOH, H2CO3, H3PO4).",
   "Properties: **sour**, **corrosive**, turn **blue litmus red**.",
   "Metal (above H) + acid → salt + **hydrogen**: Mg + 2HCl → MgCl2 + H2.",
   "Carbonate + acid → salt + water + **CO2**: CaCO3 + 2HCl → CaCl2 + H2O + CO2.",
   "Uses: rust removal, fertilisers, battery acid (H2SO4), **aqua regia** (conc. HNO3 : HCl = 1 : 3) dissolves gold, drying gases, coagulating latex.",
 ],
  "equations": [{"lhs": "Strong acid", "rhs": "HCl → H+ + Cl-"}]},
 {"heading": "2. Bases and Alkalis", "points": [
   "Examples: NaOH, KOH, NH4OH, milk of magnesia, soap, lime.",
   "**Strong bases** ionise completely (NaOH, KOH); **weak bases** partly (ammonia solution).",
   "**[[Alkalis]]** are bases that dissolve readily in water.",
   "Properties: **slimy** to touch, turn **red litmus blue**, react with acids to give salt + water.",
   "Uses: soap, paper and artificial silk (NaOH); antacid (Mg(OH)2); refining petroleum; purifying molasses.",
 ],
  "equations": [{"lhs": "Strong base", "rhs": "NaOH → Na+ + OH-"}]},
 {"heading": "3. Indicators and pH", "points": [
   "Litmus: acid **red**, base **blue**. Methyl orange: acid **red**, base **yellow**. Phenolphthalein: acid **colourless**, base **pink**.",
   "**[[pH scale]]** 0–14: below 7 acidic, **7 neutral**, above 7 basic. **pH paper** is a mixture of indicators and shows strength.",
 ],
  "images": [(FIG + "g11c7_ph.png", "The pH scale")]},
 {"heading": "4. Salts", "points": [
   "Acid + base → **salt + water**: NaOH + HCl → NaCl + H2O; 2NaOH + H2SO4 → Na2SO4 + 2H2O; Mg(OH)2 + 2HNO3 → Mg(NO3)2 + 2H2O.",
   "Strong acid + strong base → **neutral salt**; salts may also be acidic or basic depending on the acid and base.",
   "Salts are **crystalline solids**, mostly soluble, with high melting points.",
   "**NaCl**: flavour, preservative, making Cl2, HCl, NaOH, Na2CO3 (**Solvay process**). **CuSO4**: fungicide, Benedict's and Fehling's reagents, electroplating, paints.",
 ]},
 {"heading": "5. Neutralisation", "points": [
   "**[[Neutralisation]]**: H+ from the acid combines with OH- from the base to form water; acidic and basic properties disappear.",
   "Antacids (weak bases) treat stomach acidity; **quicklime or ash** corrects acidic soil.",
   "**Bee sting** (acidic): apply baking soda NaHCO3 or CaCO3. **Wasp sting** (basic): apply vinegar or lime juice.",
   "Safety: never taste or touch laboratory acids and bases; always **add acid to water**.",
 ],
  "equations": [{"lhs": "Neutralisation", "rhs": "H+ + OH- → H2O"}]},
]
if __name__ == "__main__":
    build_notes_twocol(meta, intro, sections, sys.argv[1])
