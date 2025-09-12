# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_practical import build_practical

meta = {"book": "Grade 10 ICT",
        "chapter": "Chapter 4: Logic Gates with Boolean Functions"}

intro = ("Practise completing truth tables, writing Boolean expressions and working out circuit outputs. "
         "Remember: A' means NOT A (complement).")

sections = [
 {"heading":"1. Truth Tables of the Basic Gates",
  "method":["AND (Q=A.B): output 1 only when BOTH inputs are 1.",
            "OR (Q=A+B): output 1 when AT LEAST ONE input is 1.",
            "NOT (Q=A'): output is the opposite of the input."],
  "worked":[("Complete the AND truth table.",
             ["A B | Q", "0 0 | ?   → 0", "0 1 | ?   → 0", "1 0 | ?   → 0", "1 1 | ?   → 1"],
             "Q = 0, 0, 0, 1")],
  "practice":[("Complete the OR truth table for AB = 00, 01, 10, 11.","0, 1, 1, 1"),
              ("Complete the NOT truth table for A = 0, 1.","1, 0"),
              ("For an AND gate, what is Q when A=1, B=0?","0"),
              ("For an OR gate, what is Q when A=0, B=0?","0")]},

 {"heading":"2. Truth Tables of NAND and NOR",
  "method":["NAND = NOT(AND): invert the AND output → output 0 only when all inputs are 1.",
            "NOR = NOT(OR): invert the OR output → output 1 only when all inputs are 0."],
  "worked":[("Complete the NAND truth table.",
             ["A B | A.B | Q=(A.B)'", "0 0 |  0  |  1", "0 1 |  0  |  1", "1 0 |  0  |  1", "1 1 |  1  |  0"],
             "Q = 1, 1, 1, 0")],
  "practice":[("Complete the NOR truth table for AB = 00, 01, 10, 11.","1, 0, 0, 0"),
              ("For a NAND gate, what is Q when A=1, B=1?","0"),
              ("For a NOR gate, what is Q when A=0, B=0?","1"),
              ("Which gate gives 1 only for input 00?","NOR")]},

 {"heading":"3. Three-Input Gates",
  "method":["A gate with 3 inputs (A, B, C) has 2^3 = 8 rows in its truth table.",
            "For a 3-input AND: Q=A.B.C (1 only when all are 1). For a 3-input OR: Q=A+B+C (1 if any is 1)."],
  "worked":[("3-input AND: find Q for A=1, B=1, C=0.",
             ["Q = A.B.C = 1.1.0", "any 0 makes the AND output 0"],
             "0")],
  "practice":[("3-input AND: Q for A=1, B=1, C=1?","1"),
              ("3-input OR: Q for A=0, B=0, C=0?","0"),
              ("3-input OR: Q for A=0, B=1, C=0?","1"),
              ("How many rows are in a 3-input truth table?","8 (2^3)")]},

 {"heading":"4. Writing Boolean Expressions",
  "method":["AND → dot (.)   OR → plus (+)   NOT → prime (') or overbar.",
            "Build up the expression following the circuit from inputs to output."],
  "worked":[("Write the expression for: A and B go to an OR gate, then that result and A go to an AND gate.",
             ["OR gives (A+B)", "AND of A and (A+B) gives A.(A+B)"],
             "Q = A.(A+B)")],
  "practice":[("Write the expression for a 3-input AND gate.","Q = A.B.C"),
              ("Write the expression for a NAND gate.","Q = (A.B)'"),
              ("Write the expression for a NOR gate.","Q = (A+B)'"),
              ("Write the expression for a NOT gate with input A.","Q = A'")]},

 {"heading":"5. Working Out Circuit Outputs",
  "method":["Substitute the input values and evaluate each gate in order."],
  "worked":[("Find Q = A.(A+B) when A=1, B=0.",
             ["A+B = 1+0 = 1", "Q = A.(A+B) = 1.1"],
             "1")],
  "practice":[("Find Q = A.(A+B) when A=0, B=1.","0"),
              ("Find Q = A+(A.B) when A=1, B=0.","1"),
              ("Find Q = (A+B)' when A=0, B=0.","1"),
              ("Find Q = (A.B)' when A=1, B=1.","0")]},
]

if __name__ == "__main__":
    build_practical(meta, intro, sections, sys.argv[1])
