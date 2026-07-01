# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11c12') + '/'
meta = {"book": "Grade 11 Science — Part II", "chapter": "Chapter 12: Electrochemistry", "strands": "Chemistry"}
intro = ("In an **electrochemical cell** a chemical reaction produces electricity; in **electrolysis** electricity drives a chemical reaction. "
         "**Oxidation** (loss of electrons) happens at the **anode**; **reduction** (gain of electrons) at the **cathode**.")
sections = [
 {"heading": "1. Electrochemical Cells", "points": [
   "Zn in dilute H2SO4: zinc dissolves, H2 bubbles. Half reactions: **Zn → Zn^{2+} + 2e**; **2H^{+} + 2e → H2**.",
   "Zn–Cu cell: electrons flow **Zn → Cu** in the wire; H2 bubbles on copper; ammeter deflects.",
   "Metal **higher** in the activity series = **anode** = **negative** terminal; lower metal = **cathode** = **positive** terminal.",
   "Examples: Fe–Cu cell (Fe anode); Zn–Fe cell (Zn anode, gas at Fe).",
 ],
  "equations": [{"lhs": "Overall (Zn–Cu)", "rhs": "Zn + 2H^{+} → Zn^{2+} + H2"}],
  "images": [(FIG + "g11c12_cells.png", "Electrochemical cell (left) and electrolytic cell (right)")]},
 {"heading": "2. Electrolytes", "points": [
   "**[[Electrolytes]]**: aqueous or molten ionic compounds (NaCl, CuSO4) and acid solutions (HCl, H2SO4).",
   "**Non-electrolytes**: petrol, kerosene, paraffin, ethanol, pure water (covalent, no free ions).",
   "Solid ionic crystals do not conduct (ions fixed); they conduct when **molten** or **dissolved**.",
 ]},
 {"heading": "3. Rules of Electrolysis", "points": [
   "Electrode on the battery's + terminal = **anode** (oxidation); on − = **cathode** (reduction).",
   "**Cations → cathode**; the ion of the element **lower** in the activity series is reduced (H^{+} before Na^{+}; Cu^{2+} before H^{+}).",
   "**Anions → anode** and are oxidised (Cl^{-} → Cl2; OH^{-} → O2). A metal anode (not Pt) **dissolves** instead.",
 ]},
 {"heading": "4. Examples", "points": [
   "**Molten NaCl**: cathode Na^{+} + e → Na; anode 2Cl^{-} → Cl2 + 2e.",
   "**Aqueous NaCl**: cathode **H2**, anode **Cl2**; NaOH remains in solution.",
   "**Aqueous CuSO4** (carbon): cathode **copper deposits**, anode **O2**; blue colour fades.",
   "**Acidulated water**: H2 at cathode, O2 at anode, volume ratio **2 : 1** (2H2O → 2H2 + O2).",
 ]},
 {"heading": "5. Industrial Uses", "points": [
   "**Downs cell**: molten NaCl + about 40% CaCl2 (melting point lowered from 840 °C); steel diaphragm keeps Na and Cl2 apart. Na: yellow street lamps, reactor coolant. Cl2: water disinfection, bleaching, HCl, PVC.",
   "NaOH by the **diaphragm cell**; aluminium from bauxite; **electrolytic refining** of copper.",
   "**[[Electroplating]]**: object = **cathode**; plating metal = **anode**; electrolyte = salt of the plating metal at **low** concentration. Copper-plating: anode Cu → Cu^{2+} + 2e; cathode Cu^{2+} + 2e → Cu.",
 ]},
 {"heading": "6. Corrosion and its Prevention", "points": [
   "**Corrosion**: metals destroyed by air and water; for iron it is **rusting** (hydrated iron(III) oxide); iron is **oxidised**.",
   "Rusting needs **both oxygen and water**; salt speeds it up. Test: boiled water + oil (no air) and CaCl2 (no water) give no rust.",
   "Prevention: **paint, oil, grease**; **galvanising** (zinc); **tin plating**; **sacrificial protection** with Mg or Zn blocks; **stainless steel** (Cr, Ni alloy).",
 ]},
]
if __name__ == "__main__":
    build_notes_twocol(meta, intro, sections, sys.argv[1])
