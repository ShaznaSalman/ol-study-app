# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_practical import build_practical

meta = {"book": "Grade 11 ICT", "chapter": "Lesson 2: Information Systems"}

intro = ("These exercises apply the systems approach to real situations in your school and community. "
         "Write short, precise answers as you would in the O/L paper.")

sections = [
 {"heading": "1. Identifying Input, Process and Output",
  "method": ["Input = data entering the system; Process = what is done to it; Output = information produced."],
  "worked": [("A supermarket billing system.",
              ["Input: bar codes of items and quantities", "Process: look up prices, multiply and add, apply discounts",
               "Output: printed bill and updated stock"], "As shown")],
  "practice": [("Give the input, process and output of an examination results system.", "I: index numbers and marks; P: total, grade and rank; O: result sheets"),
               ("Give the input, process and output of a bank ATM withdrawal.", "I: card, PIN, amount; P: verify and update balance; O: cash, receipt"),
               ("Give the input, process and output of a hospital patient registration system.", "I: patient details; P: create record and assign number; O: patient card / clinic number")]},
 {"heading": "2. Manual or Computer Based?",
  "method": ["Compare speed, accuracy, storage space, security, searching and sharing."],
  "worked": [("Give two problems of a manual library system that a computer system solves.",
              ["Finding a book takes time → fast search with location", "Fines calculated by hand → calculated automatically"],
              "Slow search and manual fine calculation")],
  "practice": [("Give two security measures available in a computer based system.", "Passwords and backups"),
               ("Give one disadvantage of a computer based system.", "Needs electricity, equipment and trained staff; cost of setting up"),
               ("How can a library system help when a student asks for a leaving certificate?", "Networked with the office, it confirms all books have been returned")]},
 {"heading": "3. Choosing a Requirement-Gathering Method",
  "method": ["Observation: see the real work. Interview: a few key people. Questionnaire: many people. Document samples: existing forms. Prototype: get feedback on a model."],
  "worked": [("Collect the views of 500 parents about a school app.",
              ["Too many people to interview", "A questionnaire reaches all of them quickly"], "Questionnaire")],
  "practice": [("Find how books are issued at the library counter.", "Observation"),
               ("Find the personal requirements of the principal.", "Interview"),
               ("Study the existing admission forms and reports.", "Document sample collection"),
               ("Show screen designs to users and get comments.", "Prototyping")]},
 {"heading": "4. Testing Types",
  "method": ["Unit → Integration → System → Acceptance."],
  "worked": [("The accounts module and the salary module are tested together after each passed its own tests. Name the test.",
              ["Each was already unit tested", "Now they are combined"], "Integration testing")],
  "practice": [("The salary module is tested on its own.", "Unit testing"),
               ("Staff of the company try the finished system and approve it.", "Acceptance testing"),
               ("The full system is tested with sample inputs and expected outputs.", "System testing")]},
 {"heading": "5. Choosing a Deployment Method",
  "method": ["Direct: quick, risky. Parallel: safe, costly. Pilot: one area first. Phased: in stages."],
  "worked": [("A new national vehicle-revenue system is first used in one province.",
              ["Only one area uses it first", "If successful it spreads to others"], "Pilot deployment")],
  "practice": [("A bank runs the old and new systems together for three months.", "Parallel deployment"),
               ("A shop switches off its old system on Friday and starts the new one on Monday.", "Direct deployment"),
               ("A library computerises dictionaries first, then course books, then fiction.", "Phased deployment"),
               ("Which method is safest if the new system fails? Why?", "Parallel; the old system is still running")]},
 {"heading": "6. SDLC Models",
  "worked": [("Why might a waterfall project deliver a system the user does not want?",
              ["Stages are linear and finished one after another", "The user sees the system only at the end"],
              "Feedback comes too late to change the design")],
  "practice": [("List the six SDLC phases in order.", "Requirements, design, coding, testing and debugging, deployment, maintenance"),
               ("Give one advantage of the iterative incremental model.", "Users give feedback on each version, so changes are made early"),
               ("Give two reasons for system maintenance.", "New user requirements; fixing issues found in use; adding new technology")]},
]

if __name__ == "__main__":
    build_practical(meta, intro, sections, sys.argv[1])
