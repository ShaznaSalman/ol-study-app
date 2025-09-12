# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'images', 'ICT', 'G10', 'ch03') + '/'

meta = {"book": "Grade 10 ICT",
        "chapter": "Chapter 3: Data Representation Methods",
        "strands": "ICT"}

intro = ("Computers store everything as **binary** (0s and 1s). This chapter covers the four **number systems**, "
         "how to **convert** between them, **storage units** and **coding systems**.")

sections = [
 {"heading":"1. Number Systems","points":[
   "**Binary** (base 2: 0,1), **Octal** (base 8: 0\u20137), **Decimal** (base 10: 0\u20139), **Hexadecimal** (base 16: 0\u20139, A\u2013F).",
   "In a circuit, **1 = ON** (high voltage), **0 = OFF** (low voltage).",
   "In hex, **A=10, B=11, C=12, D=13, E=14, F=15**.",
 ],
 "images":[(FIG+"ic3_bases.png","The four number systems")]},
 {"heading":"2. Positional Value & Significance","points":[
   "A digit's value depends on its **position**; the positional values (2^0, 2^1 \u2026) are **weighting factors**.",
   "**MSD / MSB** = left-most (most significant); **LSD / LSB** = right-most (least significant).",
 ]},
 {"heading":"3. Converting to Decimal","points":[
   "Multiply each digit by its **weighting factor** and add.",
   "e.g. 1011 (binary) = (1\u00d78)+(0\u00d74)+(1\u00d72)+(1\u00d71) = **11**.",
   "Octal 236 = (2\u00d764)+(3\u00d78)+(6\u00d71) = **158**; Hex 1F = 16+15 = **31**.",
 ]},
 {"heading":"4. Converting from Decimal","points":[
   "**Decimal \u2192 binary:** divide by 2 repeatedly, read remainders **bottom-up**.",
   "e.g. 13 \u2192 1101.",
 ]},
 {"heading":"5. Binary \u2194 Octal \u2194 Hex","points":[
   "**Binary \u2192 octal:** group bits in **3s** (111011 = 73).",
   "**Binary \u2192 hex:** group bits in **4s** (11101101 = ED).",
   "**Hex \u2192 binary:** each digit = 4 bits; **octal \u2192 binary:** each digit = 3 bits.",
 ]},
 {"heading":"6. Data Storage Units","points":[
   "**Bit** (smallest, 0/1) \u2192 **nibble** (4 bits) \u2192 **byte** (8 bits).",
   "**1 KB = 1024 bytes**, 1 MB = 1024 KB, 1 GB = 1024 MB, 1 TB = 1024 GB (1024 = 2^10).",
 ],
 "images":[(FIG+"ic3_storage.png","Storage units")]},
 {"heading":"7. Coding Systems","points":[
   "**BCD** \u2014 4 bits per decimal digit (16 symbols).",
   "**ASCII** \u2014 7-bit, **128** characters (text; by ANSI).",
   "**EBCDIC** \u2014 8-bit, **256** characters (IBM mainframes).",
   "**Unicode** \u2014 16-bit, **65,536** characters (all languages: Sinhala, Tamil, etc.).",
 ]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
