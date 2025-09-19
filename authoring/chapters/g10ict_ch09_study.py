# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'images', 'ICT', 'G10', 'ch09') + '/'

meta = {"book": "Grade 10 ICT",
        "chapter": "Chapter 9: Database",
        "strands": "ICT"}

intro = ("A **database** is a collection of organized data. A **relational database** stores data in related "
         "**tables** and retrieves it efficiently using a **DBMS** (e.g. MS Access).")

sections = [
 {"heading":"1. Database Concept","points":[
   "A **[[database]]** = a collection of organized data (e.g. a phone book).",
   "**Manual** (on paper) vs **electronic** (on computer \u2014 more efficient, accurate, less space, easy to update).",
   "Advantages: fast **retrieval**, easy **copies**, **data sharing**, **data independence**.",
 ]},
 {"heading":"2. Features","points":[
   "**Data redundancy** = the same data stored in several tables \u2014 a relational database **reduces** it.",
   "Less redundancy \u2192 better **consistency, accuracy & efficiency**.",
   "**Validity** (field rules at entry) and **security** (password & **encryption**) protect the data.",
 ]},
 {"heading":"3. Relational Structure","points":[
   "**[[Field]]** = one column (attribute); **[[record]]** = one row (all fields of one item); **table** = many records.",
   "A **relational database** = a collection of related **tables**.",
 ],
 "images":[(FIG+"ic9_hierarchy.png","Field \u2192 record \u2192 table \u2192 database")]},
 {"heading":"4. Keys","points":[
   "**[[Primary key]]** = a field with **unique** values that identifies each record (shown **underlined**).",
   "**Composite primary key** = two or more columns together.",
   "**[[Foreign key]]** = a field that is the primary key of another table \u2014 used to **link** tables.",
 ],
 "images":[(FIG+"ic9_keys.png","Primary & foreign keys")]},
 {"heading":"5. Data Types","points":[
   "**Number** (integer/real) \u2014 for calculations; **Text** \u2014 names, NIC, phone (not calculated).",
   "**Currency** \u2014 money; **Date/Time** \u2014 dates; **Boolean** \u2014 True/False (yes/no).",
   "Choosing the right data type keeps data **correct and valid**.",
 ]},
 {"heading":"6. DBMS Objects & Relationships","points":[
   "A **DBMS** (MS Access, LibreOffice Base, Oracle) has four objects: **table** (store), **query** (retrieve), **form** (enter/view one record), **report** (print formatted output).",
   "Relationships: **one-to-one**, **one-to-many** (one student \u2192 many books), **many-to-many**.",
 ]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
