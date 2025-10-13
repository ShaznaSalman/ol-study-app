# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs13/"

meta = {"book": "Grade 10 Science \u2014 Part II",
        "chapter": "Chapter 13: Classification of Organisms",
        "strands": "Biology"}

intro = ("**Classification** groups organisms by shared characteristics so they are easier to study. "
         "Modern classification uses **three domains** and a **hierarchy** from Domain down to Species.")

sections = [
 {"heading":"1. Classification Basics","points":[
   "**[[Classification]]** = grouping organisms by common characteristics (easier study, shows relationships).",
   "**Artificial** classification uses simple features (wings, habitat); **[[natural classification]]** shows **evolutionary** relationships.",
   "History: **Aristotle** (first), **Linnaeus** (18th C.), **Whittaker** (5 kingdoms, 1969), **Woese** (3 domains, 1990).",
 ]},
 {"heading":"2. The Taxonomic Hierarchy","points":[
   "Levels run **Domain \u2192 Kingdom \u2192 Phylum/Division \u2192 Class \u2192 Order \u2192 Family \u2192 Genus \u2192 Species**.",
   "**Domain** is the broadest; **species** is the most specific.",
   "In plants, 'Division' replaces 'Phylum'.",
 ],
 "images":[(FIG+"cl_hierarchy.png","Taxonomic hierarchy")]},
 {"heading":"3. The Three Domains","points":[
   "**Archaea:** prokaryotes of extreme places (hot springs, salt); **not** sensitive to most antibiotics (methanogens, halophiles).",
   "**Bacteria:** prokaryotes, sensitive to antibiotics, often pathogenic; includes **bacteria & cyanobacteria**.",
   "**Eukarya:** eukaryotes \u2014 four kingdoms: **Protista, Fungi, Plantae, Animalia**.",
   "A **virus** is not truly living \u2014 its only living feature is **reproduction inside a host cell**.",
 ]},
 {"heading":"4. Protista & Fungi","points":[
   "**Protista:** eukaryotic, uni/multicellular **without tissues** (algae, protozoa). Uses: **agar**, alginic acid, lichens; diseases: **malaria**.",
   "**Fungi:** **chitin** cell walls, eukaryotic, grow as a **mycelium**, **decompose** matter; uses: mushrooms (protein), **yeast** (fermentation), **Penicillium** (antibiotics).",
 ]},
 {"heading":"5. Kingdom Plantae","points":[
   "Multicellular, **cellulose** cell walls, **chlorophyll**, photosynthetic.",
   "**Non-flowering:** seedless (ferns, Selaginella \u2014 a **thallus**) and **gymnosperms** (naked seeds: Cycas, Pinus).",
   "**Flowering (angiosperms):** seeds covered by a fruit \u2014 split into **monocots** and **dicots**.",
   "**Monocot:** 1 cotyledon, fibrous roots, parallel venation. **Dicot:** 2 cotyledons, tap root, reticulate venation, secondary growth.",
 ],
 "images":[(FIG+"cl_plants.png","Plant classification")]},
 {"heading":"6. Kingdom Animalia","points":[
   "Multicellular, **heterotrophic**; split by the **vertebral column** into invertebrates and vertebrates.",
   "**Invertebrate phyla:** Cnidaria (radial, diploblastic), Annelida (segmented, coelom), Mollusca (soft body + CaCO3 shell), **Arthropoda** (jointed limbs, most species), Echinodermata (penta-radial, tube feet).",
   "**Vertebrate classes:** Pisces (gills, 2-chamber heart), Amphibia (metamorphosis, 3-chamber), Reptilia (dry scales), Aves (feathers, 4-chamber, warm), Mammalia (hair, milk, 4-chamber, warm).",
 ],
 "images":[(FIG+"cl_animals.png","Animal classification")]},
 {"heading":"7. Binomial Nomenclature","points":[
   "**[[Binomial nomenclature]]** = two-name scientific naming, introduced by **Linnaeus (1753)**.",
   "Two epithets: **generic (genus)** + **specific**; written in **Latin/Greek**.",
   "Genus starts with a **capital**; names are **italicized** (printed) or **underlined** (written). e.g. Homo sapiens, Mangifera indica.",
   "Rules set by **ICBN** (plants) and **ICZN** (animals).",
 ]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
