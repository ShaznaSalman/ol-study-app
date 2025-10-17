# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs16/"

meta = {"book": "Grade 10 Science \u2014 Part II",
        "chapter": "Chapter 16: Changes in Matter",
        "strands": "Chemistry"}

intro = ("A **physical change** alters only the state; a **chemical change** makes new substances. "
         "This chapter covers the four reaction types, balancing equations, metal reactivity and the common gases.")

sections = [
 {"heading":"1. Physical & Chemical Changes","points":[
   "**Physical change:** state changes, no new substance (melting wax, naphthalene subliming).",
   "**Chemical change (reaction):** new substances form \u2014 shown by **flame, heat, effervescence, colour change or a precipitate**.",
   "**[[Reactants]]** turn into **[[products]]** during a reaction.",
 ]},
 {"heading":"2. The Four Reaction Types","points":[
   "**[[Combination]]** (A + B \u2192 C): e.g. 2Mg + O2 \u2192 2MgO.",
   "**[[Decomposition]]** (A \u2192 B + C): e.g. CaCO3 \u2192 CaO + CO2.",
   "**[[Single displacement]]** (A + BC \u2192 AC + B): e.g. Zn + CuSO4 \u2192 ZnSO4 + Cu.",
   "**[[Double displacement]]** (AB + CD \u2192 AD + CB): e.g. BaCl2 + Na2SO4 \u2192 BaSO4 + 2NaCl.",
 ],
 "images":[(FIG+"ch_reactions.png","The four reaction types")]},
 {"heading":"3. Chemical Equations","points":[
   "An equation uses **formulae**: reactants on the **left**, products on the **right**, with an arrow.",
   "By the **law of conservation of mass**, atoms are neither made nor destroyed \u2014 so equations must be **balanced**.",
   "Balance by adjusting coefficients (the **inspection method**), e.g. 2Al + 6HCl \u2192 2AlCl3 + 3H2.",
   "State symbols: **(s) solid, (l) liquid, (g) gas, (aq) aqueous**.",
 ]},
 {"heading":"4. Reactivity of Metals","points":[
   "**With air:** Na reacts fast (tarnishes); Mg, Zn, Fe, Cu form oxides on heating; **Ag, Pt, Au do not**.",
   "**With water:** Na reacts violently with cold water (NaOH + H2, turns litmus blue); Mg with hot water/steam; Fe only with steam; noble metals not at all.",
   "**With dilute acid:** reactive metals give **hydrogen** (Mg > Al > Zn > Fe); **copper does not react**.",
   "A **more reactive** metal displaces a **less reactive** one from its salt solution.",
 ]},
 {"heading":"5. The Activity Series","points":[
   "Metals arranged in **descending reactivity**: K Na Ca Mg Al Zn Fe Sn Pb (H) Cu Hg Ag Pt Au.",
   "Uses: storage (**Na, K under kerosene**), preventing rust (coat iron with **zinc**), choosing an **extraction** method.",
   "**Reactive** metals (Na, K) \u2192 **electrolysis**; **moderate** (Fe, Zn) \u2192 **reduction**; **unreactive** (Au, Ag) \u2192 found **native**.",
 ],
 "images":[(FIG+"ch_activity.png","The activity series")]},
 {"heading":"6. Extraction of Iron","points":[
   "Iron is extracted in a **blast furnace** (\u224860 m tall, 1000\u20131900 \u00b0C).",
   "Raw materials: **haematite (Fe2O3)**, **limestone (CaCO3)** and **coke (C)**.",
   "Key reactions: C + O2 \u2192 CO2; CO2 + C \u2192 2CO; **Fe2O3 + 3CO \u2192 2Fe + 3CO2** (CO reduces the ore).",
   "Limestone \u2192 CaO, which removes impurities as **slag** (floats on the molten iron).",
 ]},
 {"heading":"7. The Three Gases","points":[
   "**Hydrogen:** lightest, less dense than air; made from metal + acid; test \u2014 **burns with a 'pop'**; used as rocket fuel & to make margarine.",
   "**Oxygen:** ~20% of air, supports combustion; made by heating **KMnO4**; test \u2014 **relights a glowing splint**; used in respiration & welding.",
   "**Carbon dioxide:** denser than air, does not support combustion; made from **CaCO3 + acid**; test \u2014 **turns lime water milky**; solid CO2 = **dry ice**.",
 ],
 "images":[(FIG+"ch_gastests.png","Tests for the three gases")]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
