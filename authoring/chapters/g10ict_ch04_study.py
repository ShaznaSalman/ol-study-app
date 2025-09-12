# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'images', 'ICT', 'G10', 'ch04') + '/'

meta = {"book": "Grade 10 ICT",
        "chapter": "Chapter 4: Logic Gates with Boolean Functions",
        "strands": "ICT"}

intro = ("**Logic gates** make decisions using binary (0/1). The CPU is built from millions of them. "
         "Each gate has a symbol, a Boolean expression and a truth table. (A' = NOT A.)")

sections = [
 {"heading":"1. Logic Gates","points":[
   "A **logic gate** gives a 0/1 **output** from one or more 0/1 **inputs**.",
   "Built from **transistors, diodes & resistors**; the **CPU** is a huge collection of gates.",
   "Two kinds: **basic** (AND, OR, NOT) and **combinational** (NAND, NOR \u2026).",
 ]},
 {"heading":"2. Basic Gates","points":[
   "**AND** (Q = A.B): output **1 only when ALL inputs are 1** (series switches).",
   "**OR** (Q = A+B): output **1 when AT LEAST ONE input is 1** (parallel switches).",
   "**NOT** (Q = A'): gives the **complement** \u2014 0\u21921, 1\u21920 (one input).",
 ],
 "images":[(FIG+"ic4_gates.png","Logic gate symbols & truth tables")]},
 {"heading":"3. Combinational Gates","points":[
   "**NAND** (Q = (A.B)') = NOT of AND: output **0 only when all inputs are 1**.",
   "**NOR** (Q = (A+B)') = NOT of OR: output **1 only when all inputs are 0**.",
 ]},
 {"heading":"4. Truth Tables","points":[
   "A **truth table** lists every input combination and its output.",
   "Number of rows = **2^n** (n = number of inputs): 2 inputs \u2192 **4 rows**, 3 inputs \u2192 **8 rows**.",
   "Boolean symbols: **. = AND**, **+ = OR**, **' (bar) = NOT**.",
 ]},
 {"heading":"5. Circuits & Applications","points":[
   "A **Boolean expression** (e.g. Q = A.(A+B)+B) can be built as a **circuit** of connected gates.",
   "**Integrated Circuits (ICs)** pack many gates (transistors, resistors, diodes) into a small chip; a **microprocessor** is made of ICs.",
   "Everyday uses: washing machines, microwaves, digital clocks; a **burglar alarm** using **OR gates** triggers when any door/window opens.",
 ]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
