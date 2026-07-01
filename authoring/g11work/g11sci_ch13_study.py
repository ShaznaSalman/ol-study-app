# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11c13') + '/'
meta = {"book": "Grade 11 Science — Part II", "chapter": "Chapter 13: Electromagnetism and Electromagnetic Induction", "strands": "Physics"}
intro = ("A current produces a **magnetic field**; a current in a field feels a **force** (motor effect); and a **changing** field induces an **e.m.f.** "
         "(electromagnetic induction). These ideas run motors, loudspeakers, generators and transformers.")
sections = [
 {"heading": "1. Magnets and Fields", "points": [
   "Magnetic materials: iron, steel, nickel. **Electromagnets** (only with current) vs **permanent magnets**.",
   "**[[Magnetic field]]**: region of influence; has magnitude and direction; shown by a **compass** (points N-S on its own). Field lines go N → S outside a magnet.",
   "Uses: motors, magnetic cards, MRI, lifting scrap iron.",
 ]},
 {"heading": "2. Magnetic Effect of a Current", "points": [
   "**Oersted**: a current in a wire deflects a compass; reversing the current reverses the deflection.",
   "Field lines round a straight wire are **concentric circles**.",
   "**Corkscrew rule** and **right-hand grip rule** (thumb = current, fingers = field).",
   "A dot in a circle = field out of the page; a cross in a circle = field into the page.",
 ]},
 {"heading": "3. The Motor Effect", "points": [
   "A current-carrying conductor in a field feels a **force**, perpendicular to both current and field.",
   "Force increases with **current**, **length** in the field and **field strength**; reverses if current or field reverses.",
   "**[[Fleming's left-hand rule]]**: first finger field, second finger current, thumb force.",
   "**Loudspeaker**: varying current in a coil in a ring magnet vibrates the cone.",
   "**DC motor**: coil (**armature**) experiences a **couple**; **split-ring commutator** + **brushes** reverse the current each half turn; electrical → kinetic energy.",
 ],
  "images": [(FIG + "g11c13_rules.png", "Fleming's left-hand and right-hand rules")]},
 {"heading": "4. Electromagnetic Induction", "points": [
   "**Faraday (1831)**: an e.m.f. is induced when the magnetic field lines linking a coil **change** (magnet moved in or out). No change, no current.",
   "Size of e.m.f. increases with **number of turns**, **magnet strength**, **speed** of motion.",
   "**[[Fleming's right-hand rule]]**: thumb motion, first finger field, second finger induced current.",
   "Uses: magnetic cards, generating most of the world's electricity.",
 ]},
 {"heading": "5. Generators and Transformers", "points": [
   "**AC generator**: rotating coil, **slip rings**, carbon **brushes**; kinetic → electrical; current reverses every half turn. With a commutator it gives DC.",
   "**[[Transformer]]**: primary and secondary coils on a **soft iron core**; works only on **AC**. Step-up: Ns > Np; step-down: Ns < Np.",
   "Example: 400 → 20 turns, 230 V in → **11.5 V** out (step-down, phone chargers).",
   "High-voltage transmission means low current and less heat loss in cables.",
 ],
  "equations": [{"lhs": "Vs / Vp", "rhs": "Ns / Np"}],
  "images": [(FIG + "g11c13_transformer.png", "A transformer")]},
]
if __name__ == "__main__":
    build_notes_twocol(meta, intro, sections, sys.argv[1])
