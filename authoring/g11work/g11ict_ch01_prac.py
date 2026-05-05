# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_practical import build_practical

meta = {"book": "Grade 11 ICT", "chapter": "Lesson 1: Programming"}

intro = ("Work these on paper first, then type the programs into a Pascal compiler (for example Free Pascal) "
         "and check that your trace tables match the real output.")

sections = [
 {"heading": "1. Input, Process and Output",
  "method": ["Input = what you are given; Process = what you do; Output = what you show."],
  "worked": [("Find the average of three marks.",
              ["Input: mark1, mark2, mark3", "Process: Average = (mark1 + mark2 + mark3) / 3", "Output: Average"],
              "I: three marks; P: add and divide by 3; O: average")],
  "practice": [("Identify the input, process and output for converting a temperature in Celsius to Fahrenheit.", "I: Celsius; P: F = C × 9/5 + 32; O: Fahrenheit"),
               ("Identify the input, process and output for finding whether a number is odd or even.", "I: number; P: find number MOD 2 and compare with 0; O: 'Odd' or 'Even'"),
               ("Give two alternative solutions for finding the perimeter of a square of side a.", "a + a + a + a, or 4 × a")]},
 {"heading": "2. Operators and Expressions",
  "method": ["DIV gives the whole-number quotient; MOD gives the remainder.",
             "Work out brackets first, then NOT, then * / DIV MOD AND, then + − OR, then comparisons."],
  "worked": [("Evaluate 17 DIV 5 + 17 MOD 5.",
              ["17 DIV 5 = 3", "17 MOD 5 = 2", "3 + 2 = 5"], "5"),
             ("Evaluate (8 > 3) AND NOT (4 = 4).",
              ["8 > 3 is True", "4 = 4 is True, so NOT gives False", "True AND False = False"], "False")],
  "practice": [("Evaluate 25 MOD 7.", "4"), ("Evaluate 25 DIV 7.", "3"),
               ("Evaluate 2 + 3 * 4.", "14"), ("Evaluate (2 + 3) * 4.", "20"),
               ("Evaluate (5 <> 5) OR (6 >= 6).", "True"),
               ("Evaluate NOT ((3 < 2) OR (1 = 1)).", "False"),
               ("Evaluate (10 MOD 2 = 0) AND (10 > 20).", "False")]},
 {"heading": "3. Valid Identifiers",
  "method": ["Start with a letter; then letters, digits or underscore; no spaces or symbols; not a reserved word."],
  "worked": [("Which are valid: Total_1, 2ndMark, Avg Mark, begin, StudentName?",
              ["Total_1 valid", "2ndMark starts with a digit – invalid", "Avg Mark has a space – invalid",
               "begin is a reserved word – invalid", "StudentName valid"], "Total_1 and StudentName")],
  "practice": [("Is Net-Salary a valid identifier? Why?", "No; it contains a hyphen"),
               ("Is _count valid in the rules of the textbook? ", "No; it must start with a letter"),
               ("Are Mark, MARK and mark different identifiers in Pascal?", "No; Pascal is not case sensitive"),
               ("Write a valid identifier for 'number of students'.", "e.g. No_of_Students")]},
 {"heading": "4. Tracing Loops",
  "method": ["Make a trace table with one column per variable and one row per pass of the loop."],
  "worked": [("What is printed?  sum := 0; for i := 1 to 4 do sum := sum + i; writeln(sum);",
              ["i=1 sum=1", "i=2 sum=3", "i=3 sum=6", "i=4 sum=10"], "10"),
             ("How many times is 'Hi' printed?  n := 1; while n < 5 do begin writeln('Hi'); n := n + 2; end;",
              ["n=1 print, n=3", "n=3 print, n=5", "n=5: 5 < 5 is False, stop"], "2 times")],
  "practice": [("What is printed?  for k := 3 downto 1 do write(k);", "321"),
               ("What is printed?  x := 1; repeat x := x * 2 until x > 20; writeln(x);", "32"),
               ("How many times does a REPEAT…UNTIL loop run at least?", "Once"),
               ("What is printed?  c := 0; for i := 1 to 10 do if i MOD 3 = 0 then c := c + 1; writeln(c);", "3"),
               ("What is printed?  t := 0; i := 2; while i <= 10 do begin t := t + i; i := i + 2 end; writeln(t);", "30 (2+4+6+8+10)")]},
 {"heading": "5. Selection and CASE",
  "method": ["Use IF…THEN…ELSE for two choices; nested IF or CASE for many ranges of one variable."],
  "worked": [("Write a CASE statement giving 'Pass' for 35..100 and 'Fail' for 0..34.",
              ["case mark of", "  0..34 : writeln('Fail');", "  35..100 : writeln('Pass');", "end;"], "As shown")],
  "practice": [("Write an IF statement that prints 'Adult' if age >= 18, else 'Minor'.", "if age >= 18 then writeln('Adult') else writeln('Minor');"),
               ("A number is input. Write the condition that it lies between 1 and 100 inclusive.", "(n >= 1) AND (n <= 100)"),
               ("What is printed when mark = 70?  if mark >= 75 then g := 'A' else if mark >= 65 then g := 'B' else g := 'C'; writeln(g);", "B")]},
 {"heading": "6. Arrays",
  "method": ["array[first..last]: number of elements = last − first + 1."],
  "worked": [("var M : array[1..8] of integer; How many elements and what is the index of the last one?",
              ["8 − 1 + 1 = 8 elements", "last index = 8"], "8 elements, M[8]")],
  "practice": [("How many elements are in array[0..34] of integer?", "35"),
               ("A := (4, 9, 2, 7) stored in A[1..4]. What is A[2] + A[4]?", "16"),
               ("Write a FOR loop that adds all elements of marks[0..9] into tot.", "tot := 0; for i := 0 to 9 do tot := tot + marks[i];"),
               ("Why is an array better than ten separate variables for ten marks?", "One name, adjacent storage and easy processing with a loop")]},
 {"heading": "7. Flowchart and Pseudocode",
  "method": ["Turn each flowchart shape into one pseudocode line; a decision with a loop back becomes WHILE."],
  "worked": [("Write pseudocode to print the larger of two different numbers.",
              ["BEGIN", "READ a, b", "IF a > b THEN DISPLAY a ELSE DISPLAY b ENDIF", "END"], "As shown")],
  "practice": [("Write pseudocode to display the first 12 multiples of 7.", "BEGIN; n = 1; WHILE n <= 12: DISPLAY 7 × n; n = n + 1; ENDWHILE; END"),
               ("Draw a flowchart to find whether a number is positive, negative or zero.", "Start → Read n → n > 0? yes: 'Positive'; no → n < 0? yes: 'Negative'; no: 'Zero' → End"),
               ("Write pseudocode for the postal-fare problem: standard fare if weight <= standard weight, else standard + extra.", "READ w; IF w <= std THEN fare = basic ELSE fare = basic + extra ENDIF; DISPLAY fare")]},
]

if __name__ == "__main__":
    build_practical(meta, intro, sections, sys.argv[1])
