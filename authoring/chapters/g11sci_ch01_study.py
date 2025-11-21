# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs_g11c1/"

meta = {"book": "Grade 11 Science \u2014 Part I",
        "chapter": "Chapter 1: Living Tissues",
        "strands": "Biology"}

intro = ("A **tissue** is a group of cells of common origin modified for one function. This chapter covers the "
         "**plant tissues** and the four **animal tissues**.")

sections = [
 {"heading":"1. Plant Tissues \u2014 Overview","points":[
   "A **[[tissue]]** = cells of common origin doing a particular function.",
   "By the ability to divide: **meristematic** (dividing) and **permanent** (specialised).",
 ],
 "images":[(FIG+"g11c1_plants.png","Classification of plant tissues")]},
 {"heading":"2. Meristematic Tissue","points":[
   "Cells **divide by mitosis** \u2192 responsible for **growth**; small, undifferentiated, **no chloroplasts**, no large vacuole.",
   "**Apical** (tips \u2014 increase height), **intercalary** (nodes \u2014 internode length), **lateral** (**cambium** \u2014 increase diameter).",
 ]},
 {"heading":"3. Simple Permanent Tissues","points":[
   "**Parenchyma** \u2014 living, large vacuole, **most abundant**; does **photosynthesis, food & water storage, support**.",
   "**Collenchyma** \u2014 living, **thickened corners**; gives **support** to young dicot stems and leaf veins.",
   "**Sclerenchyma** \u2014 **dead**, **lignified** walls (sclereids & fibres); gives **mechanical support** (coconut, agave fibres).",
 ]},
 {"heading":"4. Complex Permanent Tissues","points":[
   "**[[Xylem]]** (vessel elements, tracheids, fibres, parenchyma) \u2014 carries **water & minerals** up + support; most cells **dead** (lignified).",
   "**[[Phloem]]** (sieve tube elements, companion cells, fibres, parenchyma) \u2014 **translocates food (sucrose)**.",
   "**Sieve plates** are the cross walls; a **companion cell** controls the (nucleus-less) sieve tube element.",
 ]},
 {"heading":"5. Animal Tissues","points":[
   "Four types: **epithelial, connective, muscle, nervous**.",
   "**Epithelial** \u2014 lines free surfaces; on a **basement membrane**, nerve but **no blood supply**; protection, absorption, secretion, filtration.",
   "**Connective** \u2014 cells + fibres in a **matrix** (blood, bone); **blood** = plasma + **erythrocytes/leucocytes/platelets**; transport & protection.",
 ]},
 {"heading":"6. Muscle & Nervous Tissue","points":[
   "**Smooth** \u2014 spindle, 1 nucleus, no striations, involuntary (gut, bladder).",
   "**Skeletal** \u2014 long, striated, multinucleate, voluntary (movement). **Cardiac** \u2014 short, striated, **intercalated discs**, never tires, heart only.",
   "**Nervous** \u2014 the **[[neuron]]**: **dendrites** (receive) \u2192 cell body \u2192 **axon** (sends); **myelin sheath** (gaps = **nodes of Ranvier**) speeds impulses.",
 ],
 "images":[(FIG+"g11c1_neuron.png","Structure of a neuron")]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
