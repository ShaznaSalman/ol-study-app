# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_practical import build_practical

meta = {"book": "Grade 10 ICT",
        "chapter": "Chapter 7: Electronic Spreadsheet"}

intro = ("Practise evaluating formulae, writing functions and using cell references. "
         "Operator order: brackets first, then ^ (power), then * and /, then + and -.")

sections = [
 {"heading":"1. Evaluating Formulae (precedence)",
  "method":["Do brackets first, then powers (^), then * and /, then + and - (left to right at the same level)."],
  "worked":[("Evaluate =5+2*3^2/6-3",
             ["= 5 + 2*9/6 - 3   (power first)",
              "= 5 + 18/6 - 3     (then *)",
              "= 5 + 3 - 3         (then /)",
              "= 8 - 3 = 5"],
             "5")],
  "practice":[("Evaluate =2+4*3","14"),
              ("Evaluate =(2+4)*3","18"),
              ("Evaluate =4*3^2","36"),
              ("Evaluate =(4*3)^2","144"),
              ("Evaluate =20/(2+3)","4"),
              ("Evaluate =3+4*2-1","10"),
              ("Evaluate =12/4/3","1"),
              ("Evaluate =2*(5-3)^2","8")]},

 {"heading":"2. Writing Functions",
  "method":["=SUM(range) adds; =AVERAGE(range) averages; =MAX / =MIN find largest/smallest; =COUNT counts cells.",
            "Give only the first and last cell of the range, separated by a colon (:)."],
  "worked":[("Cells B2:B6 hold marks 40, 55, 70, 65, 80. Write and evaluate functions for the total and average.",
             ["Total: =SUM(B2:B6) = 40+55+70+65+80 = 310",
              "Average: =AVERAGE(B2:B6) = 310/5 = 62"],
             "Total 310, Average 62")],
  "practice":[("Write a function to add the values in C2 to C10.","=SUM(C2:C10)"),
              ("If A1=10, A2=20, A3=30, give =SUM(A1:A3).","60"),
              ("For the same cells, give =AVERAGE(A1:A3).","20"),
              ("For the same cells, give =MAX(A1:A3) and =MIN(A1:A3).","30 and 10"),
              ("Write a function to count the number cells in D1:D20.","=COUNT(D1:D20)")]},

 {"heading":"3. Relative & Absolute References",
  "method":["Relative (A1): both parts change when copied. $ fixes a part.",
            "A$1 = row fixed; $A1 = column fixed; $A$1 = both fixed."],
  "worked":[("A pencil's unit price is in B$2. In C2 write a formula for (number in A2) × (unit price) that copies down correctly.",
             ["Number A2 must change (A3, A4 …) but the price stays in B2.",
              "So fix the row of B2: =A2*B$2"],
             "=A2*B$2")],
  "practice":[("What does the $ sign do to a cell reference?","Makes that part absolute (fixed when copied)"),
              ("Write a fully absolute reference to cell C1.","$C$1"),
              ("In =A$1, which part is fixed?","The row (1)"),
              ("When =A1+B1 is copied down to row 2, what does it become?","=A2+B2")]},

 {"heading":"4. Choosing a Chart",
  "method":["Pie = parts of a whole (%). Line = trend over time. Column/Bar = compare groups. XY Scatter = pairs of values."],
  "practice":[("Best chart to show each student's share of the total marks (%)?","Pie chart"),
              ("Best chart to show monthly rainfall over a year (a trend)?","Line chart"),
              ("Best chart to compare the marks of 5 students?","Column (or bar) chart"),
              ("Best chart to plot y = x^2 for several x values?","XY scatter chart"),
              ("Which menu is used to insert a chart?","Insert → Chart")]},
]

if __name__ == "__main__":
    build_practical(meta, intro, sections, sys.argv[1])
