# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs14/"

meta = {"book": "Grade 10 Science \u2014 Part II",
        "chapter": "Chapter 14: Reproduction",
        "strands": "Biology"}

intro = ("**Reproduction** keeps life going. It is **asexual** (one parent, identical offspring, no gametes) "
         "or **sexual** (two parents, gametes, mixed characteristics).")

sections = [
 {"heading":"1. Asexual & Vegetative Propagation","points":[
   "**Asexual**: one parent, **no gametes**, offspring identical. **Sexual**: gametes fuse, offspring vary.",
   "**Natural vegetative** parts: **bulbils** (pineapple) and underground stems \u2014 **rhizome** (ginger), **corm** (habarala), **bulb** (onion), **stem tuber** (potato).",
   "**Artificial**: stem **cuttings**, **layering** (ground/aerial), **grafting** (stock + scion, cambium \u2014 dicots only), **tissue culture** (clones from callus).",
 ]},
 {"heading":"2. The Flower","points":[
   "Four whorls: **[[calyx]]** (green sepals, protect), **[[corolla]]** (petals, attract insects), **[[androecium]]** (stamen = filament + anther; **pollen = male**), **[[gynoecium]]** (stigma + style + ovary; **ovules = female**).",
   "**Bisexual** = both parts; **unisexual** = staminate or pistillate.",
   "**Monoecious** = both flowers on one plant (corn); **dioecious** = on separate plants (papaw).",
 ],
 "images":[(FIG+"rp_flower.png","Parts of a flower (LS)")]},
 {"heading":"3. Pollination","points":[
   "**[[Pollination]]** = pollen transferred to a stigma of the same species.",
   "**Self** (same flower) vs **cross** (another plant) \u2014 cross-pollination mixes characters for a stronger generation.",
   "Avoiding self-pollination: unisexual flowers, self-sterility, **hercogamy**, extrose stamens, **dichogamy**.",
   "Agents: **animals** (zoophilous \u2014 colour, scent, nectar), **wind** (anemophilous \u2014 light pollen), **water** (hydrophilous).",
 ],
 "images":[(FIG+"rp_pollination.png","Self vs cross pollination")]},
 {"heading":"4. Fertilization, Dispersal & Germination","points":[
   "Pollen germinates \u2192 **pollen tube** grows down the style \u2192 male gamete fuses with ovum = **[[fertilization]]**.",
   "Then: **ovary \u2192 fruit**, ovary wall \u2192 **pericarp**, **ovule \u2192 seed**, ovule wall \u2192 **testa**. Seedless fruit without fertilization = **parthenocarpy**.",
   "**Dispersal** by animals, wind, water or **explosion** (less competition, new habitats).",
   "**Germination** needs a viable seed, **water, oxygen, optimum temperature**. **Hypogeal** (cotyledon stays in soil \u2014 monocots) vs **epigeal** (cotyledon above soil \u2014 dicots). No germination though conditions suit = **dormancy**.",
 ]},
 {"heading":"5. Human Reproduction","points":[
   "**Puberty** brings secondary sexual characteristics \u2014 **testosterone** (male), **oestrogen + progesterone** (female).",
   "**Male:** sperm made in **seminiferous tubules** of the testes (kept cool in the **scrotum**), stored in the **epididymis**; sperm + gland fluid = **semen**.",
   "**Female:** ova made in the **ovary** (graafian follicle), carried by **fimbria** into the **fallopian tube** \u2192 **uterus**.",
 ]},
 {"heading":"6. Menstrual Cycle & Pregnancy","points":[
   "~**28 days**. Ovary: **follicular** phase (**FSH** \u2192 follicle, oestrogen) then **ovulation** (**LH**) and **luteal** phase (progesterone).",
   "Uterus: **menstrual** (~4 d), **proliferation** (~10 d, oestrogen), **secretory** (~14 d, progesterone).",
   "Fertilization in the **fallopian tube** \u2192 **zygote** \u2192 **morula** \u2192 **implantation** in the uterus.",
   "**Placenta / umbilical cord** exchange nutrients, O2 and wastes \u2014 but **not whole blood**. Birth (**parturition**) ~280 days.",
 ],
 "images":[(FIG+"rp_menstrual.png","Menstrual cycle (~28 days)")]},
 {"heading":"7. Sexually Transmitted Diseases","points":[
   "**Gonorrhoea** \u2014 bacterium Neisseria gonorrhoeae (curable).",
   "**Syphilis** \u2014 bacterium Treponema pallidum.",
   "**Herpes** \u2014 Herpes simplex virus (no permanent cure).",
   "**AIDS** \u2014 **HIV**; fatal, no cure; spreads by sexual secretions and **blood**.",
 ]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
