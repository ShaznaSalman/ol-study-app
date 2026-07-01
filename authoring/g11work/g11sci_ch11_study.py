# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11c11') + '/'
meta = {"book": "Grade 11 Science — Part II", "chapter": "Chapter 11: Electronics", "strands": "Physics"}
intro = ("Electronics uses **semiconductor** devices — diodes, LEDs, solar cells and transistors — to control current in phones, computers, TVs and radios.")
sections = [
 {"heading": "1. Semiconductors", "points": [
   "Conductors (Cu, Al, Fe; alloys brass, nichrome) have **free electrons**; insulators (glass, plastic, dry wood) have very few.",
   "**[[Semiconductors]]**: Si, Ge (group IV); 4 covalent bonds per atom; bonds break at room temperature → **free electron + hole** (hole = + charge).",
   "Carriers: electrons (−) and holes (+); in an **intrinsic** (pure) semiconductor their numbers are equal.",
   "Heating: metal resistance **rises**; semiconductor conductivity **rises**.",
 ]},
 {"heading": "2. n-type and p-type", "points": [
   "**Doping** makes **extrinsic** semiconductors.",
   "**n-type**: group V **donors** (P, As, Sb) → extra free electrons (majority carriers).",
   "**p-type**: group III **acceptors** (B, Al, Ga, In) → holes (majority carriers).",
 ]},
 {"heading": "3. p-n Junction and Diode", "points": [
   "Diffusion and recombination create a **depletion layer** and a **potential barrier**: Si **0.7 V**, Ge **0.3 V**.",
   "**Forward bias** (p to +): layer narrows, current flows (above 0.7 V for Si). **Reverse bias**: layer widens, no current.",
   "**Diode**: anode (A) and cathode (K, marked by a ring); current flows A → K only. Example: 1N-4001.",
 ],
  "images": [(FIG + "g11c11_symbols.png", "Symbols: diode, LED, npn transistor")]},
 {"heading": "4. Rectification", "points": [
   "**[[Rectification]]**: AC → DC. One diode → **half-wave**; four diodes in a **bridge** → **full-wave** (two diodes conduct at a time, about 1.4 V lost).",
   "**Smoothing**: a large capacitor (1000–2000 μF) in parallel with the output reduces ripple; larger capacitance smooths better.",
   "A series diode protects a DC device from a reversed battery.",
 ],
  "images": [(FIG + "g11c11_waves.png", "Rectified output waveforms")]},
 {"heading": "5. LEDs and Solar Cells", "points": [
   "**LED** (e.g. gallium arsenide) emits light when forward biased; longer lead = anode, flat side = cathode; very low power, life about **50 000 h**.",
   "**Solar cell**: a p-n junction that produces an e.m.f. in light; cells in series and parallel form a **solar panel** (first used in satellites); free, clean energy.",
 ]},
 {"heading": "6. Transistors", "points": [
   "Two p-n junctions: **npn** or **pnp**; terminals **emitter, base, collector**; arrow on the emitter shows current direction.",
   "Bias: emitter-base **forward**, base-collector **reverse**; in npn the collector is +.",
   "**Amplifier**: a small base current **IB** controls a large collector current **IC**; also amplifies audio signals.",
   "**Switch**: off when VBE < 0.7 V, on when VBE ≥ 0.7 V (maximum at about 0.8 V).",
   "**Dusk switch**: LDR (about 1 Ω in light, 100 kΩ in dark) + variable resistor as a **potential divider**; darkness raises VBE above 0.7 V → lamp on.",
 ]},
]
if __name__ == "__main__":
    build_notes_twocol(meta, intro, sections, sys.argv[1])
