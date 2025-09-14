# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'images', 'ICT', 'G10', 'ch07') + '/'

meta = {"book": "Grade 10 ICT",
        "chapter": "Chapter 7: Electronic Spreadsheet",
        "strands": "ICT"}

intro = ("An **electronic spreadsheet** (Excel, LibreOffice Calc) is a grid of rows and columns used for "
         "calculations, functions and charts.")

sections = [
 {"heading":"1. Worksheet & Cells","points":[
   "A **worksheet** is a grid of **cells**; **columns** are **letters**, **rows** are **numbers**.",
   "A **cell address** = column letter + row number (e.g. **D3**); the **active cell** has a thick border.",
   "**Name box** shows the active cell's address; the **formula bar** shows its contents.",
 ],
 "images":[(FIG+"ic7_worksheet.png","Parts of a worksheet")]},
 {"heading":"2. Data & Ranges","points":[
   "**Labels** = text (left-aligned); **values** = numbers (right-aligned); **formulae** start with **=**.",
   "A **range** is written first:last cell, e.g. **B2:B5** (a column) or **A3:C3** (a row).",
 ]},
 {"heading":"3. Operators & Precedence","points":[
   "Operators: **+ - * /** and **^** (power).",
   "Order: **brackets \u2192 ^ \u2192 * and / \u2192 + and -** (left to right at the same level).",
   "e.g. =2+4*3 = **14**;  =(2+4)*3 = **18**;  =4*3^2 = **36**.",
 ],
 "images":[(FIG+"ic7_operators.png","Operator order")]},
 {"heading":"4. Functions","points":[
   "**=SUM()** adds, **=AVERAGE()** averages, **=MAX()** largest, **=MIN()** smallest, **=COUNT()** counts number cells.",
   "**=SUM(A1:A10)** is far simpler than =A1+A2+\u2026+A10 \u2014 give only the first & last cell.",
 ]},
 {"heading":"5. Relative & Absolute References","points":[
   "**Relative (A1):** changes when a formula is copied.",
   "Use **$** to fix a part: **A$1** (row fixed), **$A1** (column fixed), **$A$1** (both fixed).",
   "Copy formulae with the **fill handle** (black corner square) or **Ctrl+C/Ctrl+V**.",
 ]},
 {"heading":"6. Charts","points":[
   "Charts make data easy to compare. **Insert \u2192 Chart**.",
   "**Pie** = parts of a whole (%); **line** = trend over time; **column/bar** = compare groups; **XY scatter** = pairs of values.",
 ]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
