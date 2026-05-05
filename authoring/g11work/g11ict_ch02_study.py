# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11ict2') + '/'
meta = {"book": "Grade 11 ICT", "chapter": "Lesson 2: Information Systems", "strands": "ICT"}
intro = ("A **[[system]]** is a collection of interconnected components working together to achieve a goal. Every system has **input**, **process** and **output**.")
sections = [
 {"heading": "1. Systems", "points": [
   "Parts that are not interconnected do not work as a system (the road-construction machine example).",
   "School system: input = children; process = teaching and learning; output = good citizens.",
   "Weather forecasting: input = pressure, temperature, wind, humidity; output = tomorrow's weather.",
 ]},
 {"heading": "2. Information Systems", "points": [
   "An **[[information system]]** converts **data** into **information**.",
   "**Manual**: all processes by hand (paper files, registers).",
   "**Computer based**: a computer converts data into information.",
   "Library system benefits: find book and its location, **bar codes** for issue/return, automatic **fines**, fast search, list of defaulters, online reservation, e-books.",
 ]},
 {"heading": "3. Manual vs Computer Based", "points": [
   "Computer based: fast processing, accurate, less storage space, easy search and sorting, **backups** and **passwords** for security, easy sharing over a network.",
   "Manual: slow, more errors, needs a lot of space, hard to copy, open to damage (fire, water) and loss.",
 ]},
 {"heading": "4. System Development Life Cycle", "points": [
   "**[[SDLC]]** phases: 1 identification of requirements, 2 design, 3 coding, 4 testing and debugging, 5 deployment, 6 maintenance. It repeats when new needs arise.",
 ],
  "images": [(FIG + "ict2_sdlc.png", "Phases of the SDLC")]},
 {"heading": "5. Requirement Gathering", "points": [
   "The **system analyst** studies the existing system.",
   "Methods: **observation** (watch the work), **interviews** (personal views), **questionnaires** (many users), **document sample collection** (reports, cards), **prototyping** (a model shown for feedback).",
 ]},
 {"heading": "6. Design, Coding and Testing", "points": [
   "**Design**: software architecture, **user interface**, hardware, databases.",
   "**Coding**: write simple, efficient, readable code (lower maintenance cost).",
   "**Testing**: **unit** (each part alone) → **integration** (parts combined) → **system** (whole system) → **acceptance** (by users, who approve or ask for changes).",
 ]},
 {"heading": "7. Deployment Methods", "points": [
   "**Direct**: old system stopped, new one started at once (cheap, risky).",
   "**Parallel**: old and new run together for a time (safe, costly).",
   "**Pilot**: new system tried in one area first (e.g. one district).",
   "**Phased**: introduced in stages (e.g. dictionaries, then course books, then fiction).",
 ]},
 {"heading": "8. Maintenance and Models", "points": [
   "**Maintenance**: fix issues found in use, meet new requirements, add new technology.",
   "**[[Waterfall model]]**: linear; finish one stage before the next; user sees the system only at the end.",
   "**Iterative incremental model**: repeated cycles, small portions added each time; feedback improves each version.",
 ],
  "images": [(FIG + "ict2_waterfall.png", "Waterfall model")]},
]
if __name__ == "__main__":
    build_notes_twocol(meta, intro, sections, sys.argv[1])
