# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs6/"

meta = {"book": "Grade 10 Science \u2014 Part I",
        "chapter": "Chapter 6: Structure & Functions of the Cell",
        "strands": "Biology"}

intro = ("The **cell** is the structural and functional unit of life. Cells contain **organelles**, "
         "each with a special job. **Plant** and **animal** cells differ, and cells multiply by "
         "**mitosis** and **meiosis**.")

sections = [
 {"heading":"1. Cell Theory","points":[
   "**Robert Hooke** (1665) first saw and named **cells** in cork.",
   "Cell theory (**Schleiden, Schwann, Virchow**): the cell is the **unit of life**; all organisms are made of **one or more cells**; new cells come from **pre-existing cells**.",
   "**Unicellular** = one cell; **multicellular** = many cells.",
 ]},
 {"heading":"2. Animal Cell","points":[
   "Boundary = **plasma (cell) membrane** (phospholipids + proteins, semi-permeable).",
   "Has a central **nucleus** and **cytoplasm**; **no** cell wall, chloroplasts or large vacuole.",
 ],
 "images":[(FIG+"cell_animal.png","A typical animal cell")]},
 {"heading":"3. Plant Cell","points":[
   "Extra features: **cell wall** (cellulose, dead), **chloroplasts**, and a **large central vacuole**.",
   "The big vacuole pushes the **cytoplasm to the edge**.",
 ],
 "images":[(FIG+"cell_plant.png","A typical plant cell")]},
 {"heading":"4. Organelles & Their Jobs","points":[
   "**Cell wall** \u2014 shape, support, protection (plant only).",
   "**Plasma membrane** \u2014 controls entry/exit of materials.",
   "**Nucleus** \u2014 controls the cell; holds the **chromosomes**.",
   "**Mitochondrion** \u2014 respiration / energy = **[[power house of the cell]]**.",
   "**Golgi complex** \u2014 production, packaging, secretion.",
   "**Ribosome** \u2014 **protein synthesis** (no membrane).",
   "**Rough ER** \u2192 transports proteins; **Smooth ER** \u2192 makes lipids.",
   "**Vacuole** \u2014 stores cell sap (water, sugar, pigments); membrane = **tonoplast**.",
 ]},
 {"heading":"5. Chromosomes","points":[
   "**Chromosomes** (in the nucleus) carry and pass on **genetic information**.",
   "Human body cell = **[[46 chromosomes (23 pairs)]]**; frog 26; paddy 24.",
   "A **homologous pair** = one chromosome from each parent, same information.",
 ]},
 {"heading":"6. Cell Growth & Division","points":[
   "**Cell growth** = irreversible increase in size / dry mass (up to a limit, then it divides).",
   "In division the **nucleus divides first**, then the cytoplasm.",
   "Two types: **Mitosis** and **Meiosis**.",
 ]},
 {"heading":"7. Mitosis vs Meiosis","points":[
   "**Mitosis**: 1 division \u2192 **2** identical cells, chromosome number kept **[[2n \u2192 2n]]**. Used for **growth, repair, asexual reproduction**.",
   "**Meiosis**: 2 divisions \u2192 **4** cells, chromosome number **[[halved 2n \u2192 n]]**. Happens in **gamete** formation; gives **variation** (evolution).",
   "When gametes fuse: n + n \u2192 **2n** (zygote).",
 ],
 "images":[(FIG+"cell_division.png","Mitosis keeps 2n; meiosis halves to n")]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
