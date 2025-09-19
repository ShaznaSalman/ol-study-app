# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_practical import build_practical

meta = {"book": "Grade 10 ICT",
        "chapter": "Chapter 9: Database"}

intro = ("Practise choosing data types, identifying keys, telling relationships apart and picking the right "
         "database object. Build these in a DBMS such as MS Access or LibreOffice Base.")

sections = [
 {"heading":"1. Choosing Data Types",
  "method":["Number/Integer & Real = for calculations; Text = letters/codes not calculated (NIC, phone);",
            "Currency = money; Date/Time = dates; Boolean = yes/no (True/False)."],
  "worked":[("Choose the data type for each library field: Accession No, Title, Price, Is Available?",
             ["Accession No – number (or text code)",
              "Title – text",
              "Price – currency",
              "Is Available? – boolean"],
             "number, text, currency, boolean")],
  "practice":[("Data type for a Date of Admission?","Date/Time"),
              ("Data type for a Telephone Number?","Text"),
              ("Data type for a Doctor's Fee?","Currency"),
              ("Data type for 'Number of Passengers'?","Number"),
              ("Data type for 'Is Registered?' (yes/no)?","Boolean"),
              ("Data type for a student's Name?","Text")]},

 {"heading":"2. Fields, Records & Tables",
  "method":["Field = one column. Record = one row (all fields of one item). Table = many records."],
  "worked":[("A table has columns: AdmNo, Name, DOB, Gender and 3 rows of students. How many fields and records?",
             ["Columns = fields → 4 fields.",
              "Rows of data = records → 3 records."],
             "4 fields, 3 records")],
  "practice":[("A table with 5 columns and 10 rows of data has how many fields and records?","5 fields, 10 records"),
              ("What is a single column of a table called?","A field"),
              ("What is a single row of data called?","A record"),
              ("What is a collection of related tables called?","A relational database")]},

 {"heading":"3. Primary & Foreign Keys",
  "method":["Primary key = a field with UNIQUE values that identifies each record (underlined).",
            "Foreign key = a field that is the primary key of another table, used to link tables."],
  "worked":[("From a Student table (AdmNo, Name, Gender), choose the primary key.",
             ["Name and Gender can repeat → not unique.",
              "AdmNo is unique for each student."],
             "Admission Number (AdmNo)")],
  "practice":[("Is 'Gender' a good primary key? Why/why not?","No — its values repeat (not unique)"),
              ("Give an example of a real-life primary key.","NIC number / Admission number / Accession number"),
              ("What links a Borrow table to a Student table?","A foreign key (AdmNo)"),
              ("A key made of two columns together is called a ___.","Composite primary key")]},

 {"heading":"4. Relationships & Objects",
  "method":["One-to-one, one-to-many, many-to-many. DBMS objects: table (store), query (retrieve), form (enter/view), report (print)."],
  "practice":[("Type of relationship: one student borrows many books.","One-to-many"),
              ("Type of relationship: one person has one NIC in two tables.","One-to-one"),
              ("Type of relationship: many students take many sports.","Many-to-many"),
              ("Object used to STORE the data.","Table"),
              ("Object used to find records that meet a condition.","Query"),
              ("Object used to enter/view one record at a time.","Form"),
              ("Object used to print tidy, formatted information.","Report")]},
]

if __name__ == "__main__":
    build_practical(meta, intro, sections, sys.argv[1])
