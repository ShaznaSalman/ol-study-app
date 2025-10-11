# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs10/"

meta = {"book": "Grade 10 Science \u2014 Part I",
        "chapter": "Chapter 10: Chemical Bonds",
        "strands": "Chemistry"}

intro = ("Atoms bond to reach the **stable octet** of a noble gas. They do this by **transferring** electrons "
         "(**ionic bonds**) or by **sharing** electrons (**covalent bonds**).")

sections = [
 {"heading":"1. Why Atoms Bond","points":[
   "The **[[valence shell]]** is the outermost shell carrying electrons.",
   "**Noble gases** (Ne 2,8; Ar 2,8,8) have a full, stable outer shell \u2014 so they rarely react.",
   "Other atoms **lose, gain or share** electrons to reach the stable **[[octet of 8 electrons]]**.",
   "The forces holding the rearranged atoms/ions together are **chemical bonds**.",
 ]},
 {"heading":"2. Ionic Bonds","points":[
   "Formed by **transfer** of electrons from a metal (low electronegativity) to a non-metal (high).",
   "A **[[cation (+)]]** forms by LOSING electrons (Na \u2192 Na+); an **[[anion (\u2013)]]** forms by GAINING electrons (Cl \u2192 Cl-).",
   "An **[[ionic bond]]** is the strong electrostatic attraction between + and \u2013 ions (also called an electrovalent bond).",
   "Ions pack into a regular 3-D **ionic lattice** \u2014 six Na+ around each Cl- and vice-versa.",
 ],
 "images":[(FIG+"ion_transfer.png","Ionic bond \u2014 electron transfer")]},
 {"heading":"3. Covalent Bonds","points":[
   "A **[[covalent bond]]** forms by **sharing** a pair of electrons so each atom gains a noble-gas configuration.",
   "**Homoatomic** molecules: same element (H2, O2, N2). **Heteroatomic**: different elements (H2O, NH3, CH4).",
   "Shared pairs: **single** (H2, Cl2), **double** (O2 \u2014 2 pairs), **triple** (N2 \u2014 3 pairs).",
 ],
 "images":[(FIG+"covalent_share.png","Covalent bond \u2014 sharing")]},
 {"heading":"4. Lewis Diagrams & Octet","points":[
   "**Dot-and-cross** diagrams show one atom's electrons as **dots** and the other's as **crosses**.",
   "In a **Lewis structure** a **bond pair** = a line; a **[[lone pair]]** = dots not used in bonding.",
   "Most atoms complete an **octet**; exceptions: **AlCl3** (Al has only 6) and **PCl5** (P has 10).",
 ],
 "images":[(FIG+"bond_types.png","Single, double & triple bonds")]},
 {"heading":"5. Atomic Lattices (Carbon)","points":[
   "**Graphite** and **diamond** are **[[allotropes]]** of carbon with giant atomic lattices (high m.p./b.p.).",
   "**Graphite**: each C bonded to 3 others in sliding layers \u2192 acts as a **lubricant**.",
   "**Diamond**: each C bonded to 4 others in 3-D \u2192 the **hardest** natural substance.",
 ]},
 {"heading":"6. Polarity & Intermolecular Bonds","points":[
   "**[[Electronegativity]]** = an atom's pull on bonding electrons.",
   "Equal pull \u2192 **non-polar** bond (H2). Unequal pull \u2192 **polar covalent** bond (HF, H2O).",
   "Water is **angular** and polar: O is **\u03b4\u2013**, H is **\u03b4+**.",
   "**Intermolecular forces** (weaker than covalent bonds) make water a liquid and give it a high boiling point, high specific heat, and ice less dense than water.",
 ],
 "images":[(FIG+"water_polar.png","Polar water molecule")]},
 {"heading":"7. Ionic vs Covalent Properties","points":[
   "**Ionic**: crystalline solids, **high** m.p./b.p., **conduct when molten or dissolved** (not solid), mostly water-soluble.",
   "**Covalent**: usually liquids/gases, **low** m.p./b.p., solutions **do not conduct**, some water-soluble.",
   "**Conductivity test**: salt & copper sulphate light the bulb (ionic); sugar & distilled water do not (covalent).",
 ]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
