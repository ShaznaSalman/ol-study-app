# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs20/"

meta = {"book": "Grade 10 Science \u2014 Part II",
        "chapter": "Chapter 20: Inheritance",
        "strands": "Biology"}

intro = ("**Inherited characters** pass from parents to offspring through **genes** on chromosomes. "
         "**Mendel** worked out the rules using the garden pea.")

sections = [
 {"heading":"1. Diversity & Inheritance","points":[
   "**Inherited characters** transmit from generation to generation; members of a species still show **variation**.",
   "Common human traits: **tongue-folding, earlobes, dimples, hair type**; rare: **widow's peak, albinism, polydactyly**.",
   "**Gregor Mendel** is the **father of genetics**.",
 ]},
 {"heading":"2. Mendel's Monohybrid Cross","points":[
   "Mendel used the **garden pea** (clear contrasting characters, pure-breeding, self-pollinating).",
   "Pure **tall (TT) \u00d7 short (tt)** \u2192 **F1 all tall (Tt)**; the F1 self-cross gives **F2 = 3 tall : 1 short**.",
   "The character seen in F1 is **[[dominant]]** (T); the hidden one is **[[recessive]]** (t), reappearing in F2.",
 ],
 "images":[(FIG+"ge_punnett.png","Monohybrid Punnett square")]},
 {"heading":"3. Genes, Genotype & Phenotype","points":[
   "A **[[gene]]** is a segment of DNA for a character; the **dominant** gene is a capital, the **recessive** a small letter.",
   "**Homozygous** = two same genes (TT, tt); **heterozygous** = two different (Tt).",
   "**[[Phenotype]]** = the visible feature; **[[genotype]]** = the gene make-up. F2 genotype ratio = **1 TT : 2 Tt : 1 tt**.",
 ]},
 {"heading":"4. DNA & Chromosomes","points":[
   "The genetic material is **DNA**; its **double helix** was found by **Watson & Crick (1953)**.",
   "DNA bases pair **A\u2013T** and **C\u2013G**; the base **sequence** stores the genetic information.",
   "Genes sit at fixed places on **chromosomes**; a species has a **constant** chromosome number (human **46**, pea **14**).",
 ],
 "images":[(FIG+"ge_dna.png","DNA double helix")]},
 {"heading":"5. Sex Determination","points":[
   "Humans have **23 pairs** of chromosomes: **22 autosome pairs + 1 sex pair**.",
   "**Female = XX**, **Male = XY** (Y is smaller). Eggs carry **X**; sperm carry **X or Y**.",
   "**XX \u2192 girl**, **XY \u2192 boy** \u2014 the **father** decides the sex; 50% chance each.",
 ],
 "images":[(FIG+"ge_sex.png","Sex determination")]},
 {"heading":"6. Inherited Disorders & Genetic Engineering","points":[
   "**Sex-linked recessive** (more common in males): **haemophilia** (blood won't clot) and **colour blindness**.",
   "**Mutations**: **albinism** (no melanin, autosomal recessive) and **thalassemia** (faulty haemoglobin \u2192 anaemia).",
   "**Genetic engineering** (recombinant DNA): **golden rice**, pest-resistant crops; **insulin** from E. coli; **gene therapy**; forensic DNA.",
 ]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
