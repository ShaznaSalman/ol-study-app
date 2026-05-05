# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11ict1') + '/'
meta = {"book": "Grade 11 ICT", "chapter": "Lesson 1: Programming", "strands": "ICT"}
intro = ("A **program** is a set of instructions telling the computer how to solve a problem. We first analyse the problem into **[[input, process and output]]**, then design an **algorithm**, then code it.")
sections = [
 {"heading": "1. Problem Analysis", "points": [
   "**Input**: raw data given. **Process**: steps that change input to output. **Output**: the result.",
   "**Alternative solutions**: more than one way to solve a problem; all of them form the **solution space**. Choose the simplest, e.g. perimeter = (length + width) × 2.",
 ]},
 {"heading": "2. Algorithms and Control Structures", "points": [
   "**[[Algorithm]]**: a step-by-step procedure to solve a problem.",
   "**Sequence**: steps in strict order. **Selection**: a step chosen by a condition (IF). **Repetition**: steps repeated until a condition is met (loop).",
 ]},
 {"heading": "3. Flowcharts", "points": [
   "Oval = start/end; parallelogram = input/output; rectangle = process; diamond = decision; arrows = flow lines; small circle = connector.",
 ],
  "images": [(FIG + "ict1_symbols.png", "Flowchart symbols"), (FIG + "ict1_loop.png", "Flowchart: total of 10 numbers")]},
 {"heading": "4. Pseudocode", "points": [
   "Algorithm in simple English; language independent.",
   "BEGIN/END, INPUT/READ/GET, OUTPUT/DISPLAY/SHOW, PROCESS/CALCULATE, IF…THEN…ELSE…ENDIF, WHILE…ENDWHILE, REPEAT…UNTIL, FOR…DO.",
   "**Total = Total + Number** is an assignment, not an equation: the old value is replaced.",
 ]},
 {"heading": "5. Pascal Basics", "points": [
   "**Identifier**: name of a variable, constant or program. Starts with a letter; letters, digits and **underscore** only; no spaces; not a **reserved word**; **not case sensitive**.",
   "Valid: Sum, Num1, Last_Name. Invalid: $75, 9A, Average Marks, Last-name, BEGIN.",
   "Data types: **integer**, **real**, **char** ('k'), **string** ('ICT'), **boolean**.",
   "**var** declares variables; **const** declares constants. **:=** assigns; **;** ends a statement; comments in { } or (* *).",
   "Input: read, readln. Output: write, writeln (moves to a new line).",
 ]},
 {"heading": "6. Operators", "points": [
   "Arithmetic: + − * / **DIV** (whole-number quotient, 20 DIV 6 = 3) **MOD** (remainder, 20 MOD 6 = 2).",
   "Comparison: = <> < > <= >= give **True/False**.",
   "Logical: **AND** true only if both true; **OR** false only if both false; **NOT** reverses.",
   "Precedence: brackets, NOT, then * / DIV MOD AND, then + − OR, then comparisons.",
 ]},
 {"heading": "7. Selection and Repetition in Pascal", "points": [
   "IF…THEN; IF…THEN…ELSE; **nested IF**; **CASE** for many values of one variable (e.g. 75..100 : Grade := 'A').",
   "**FOR…TO…DO** / **FOR…DOWNTO…DO**: number of repetitions known.",
   "**WHILE…DO**: condition checked **first**; runs while true; may run zero times.",
   "**REPEAT…UNTIL**: condition checked **after**; runs at least **once**; stops when true.",
 ]},
 {"heading": "8. Arrays and Sub-programs", "points": [
   "**[[Array]]**: many values of the same type under one name, in adjacent memory. var marks : array[0..9] of integer; holds **10** elements, marks[0] to marks[9].",
   "**Procedure**: sub-program that does not return a value. **Function**: returns a value to the main program.",
 ]},
 {"heading": "9. Languages and Translators", "points": [
   "**Low level**: **machine language** (0s and 1s, runs directly, machine dependent) and **assembly language** (symbols, needs an **assembler**).",
   "**High level**: English-like, machine independent (FORTRAN, BASIC, COBOL, Pascal, C, Java).",
   "**Interpreter**: translates and runs line by line each time. **Compiler**: translates the whole program once into machine code.",
   "Paradigms: **procedural** (Pascal), **declarative** (what, not how; AI), **object oriented** (classes, objects, attributes, methods). JavaScript and PHP are **scripting** languages.",
 ]},
]
if __name__ == "__main__":
    build_notes_twocol(meta, intro, sections, sys.argv[1])
