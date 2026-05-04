# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_paper import build
from mcqkit import Bank

b = Bank(2101)
b.group("Problem Analysis")
b.m("The raw materials used to solve a problem are the,", "input", "output", "process", "algorithm")
b.m("Converting input to output is the,", "process", "output", "flowchart", "identifier")
b.m("The result obtained after solving a problem is the,", "output", "input", "variable", "constant")
b.m("In finding the area of a rectangle, the input is,", "length and width", "area", "the formula only", "the perimeter")
b.m("In finding whether a number is odd or even, the process is,", "finding the remainder when divided by 2", "multiplying by 2", "adding 1", "displaying the number")
b.m("All possible solutions to a problem together are called the,", "solution space", "algorithm", "program", "flowchart")
b.m("Different ways of solving the same problem are,", "alternative solutions", "syntax errors", "reserved words", "identifiers")
b.m("A person who knows only addition would choose which perimeter formula?", "length + width + length + width", "(length + width) × 2", "length × 2 + width × 2", "length × width")
b.m("(length + width) × 2 is preferred because it uses,", "the fewest operations", "the most additions", "no multiplication", "division")
b.group("Algorithms and Control Structures")
b.m("A step-by-step procedure for solving a problem is an,", "algorithm", "identifier", "array", "operator")
b.m("The three control structures are,", "sequence, selection and repetition", "input, process and output", "BEGIN, END and IF", "compiler, interpreter and assembler")
b.m("Carrying out steps strictly from beginning to end in order is,", "sequence", "selection", "repetition", "nesting")
b.m("Choosing a step depending on whether a condition is true is,", "selection", "sequence", "repetition", "compilation")
b.m("Repeating steps until a condition is satisfied is,", "repetition", "selection", "sequence", "declaration")
b.m("Marking the attendance register for every student is an example of,", "repetition", "selection", "sequence only", "an array")
b.m("'If age is 18 or more, the vote can be cast' is an example of,", "selection", "repetition", "sequence", "a constant")
b.m("Climbing a staircase step by step is an example of,", "sequence", "selection", "repetition only", "a function")
b.m("Adding sugar and tasting until the tea is sweet enough shows,", "repetition", "sequence only", "an identifier", "a compiler")
b.group("Flowcharts")
b.m("The flowchart symbol for start or end is,", "an oval (terminal)", "a rectangle", "a diamond", "a parallelogram")
b.m("The flowchart symbol for input or output is,", "a parallelogram", "a rectangle", "a diamond", "an oval")
b.m("The flowchart symbol for a process is,", "a rectangle", "a parallelogram", "a diamond", "a circle")
b.m("The flowchart symbol for a decision is,", "a diamond", "a rectangle", "an oval", "a parallelogram")
b.m("A decision symbol in a flowchart has,", "one entry and two exits (Yes/No)", "two entries and no exit", "no exits", "only one exit")
b.m("Arrows in a flowchart show the,", "direction of flow", "data type", "output", "variable names")
b.m("A small circle used to join parts of a flowchart is a,", "connector", "terminal", "process", "decision")
b.m("A flowchart in which a decision leads back to an earlier step shows,", "repetition", "sequence only", "an array", "a constant")
b.group("Pseudocode")
b.m("An algorithm written in simple English terms is,", "pseudocode", "machine code", "a flowchart", "assembly language")
b.m("Pseudocode is,", "independent of any programming language", "only for Pascal", "machine code", "run directly by the CPU")
b.m("Which pseudocode word shows input?", "READ", "DISPLAY", "ENDIF", "END")
b.m("Which pseudocode word shows output?", "DISPLAY", "READ", "GET", "BEGIN")
b.m("Which pair shows a selection in pseudocode?", "IF … THEN … ELSE … ENDIF", "WHILE … ENDWHILE", "BEGIN … END", "READ … GET")
b.m("In WHILE n <= 10, the loop stops when n becomes,", "11", "10", "9", "0")
b.m("The statement Total = Total + Number means,", "add Number to the old Total and store the result in Total", "Total equals Number", "Number is zero", "an error")
b.m("When a new value is assigned to a variable, the previous value is,", "replaced", "kept as well", "added automatically", "printed")
b.m("To find the average after a loop where n ends at 11 for 10 numbers, we use,", "Total/(n - 1)", "Total/n", "Total × n", "Total - n")
b.group("Identifiers, Variables and Data Types")
b.m("A name used for a variable, constant or program is an,", "identifier", "operator", "expression", "array")
b.m("Which is a valid Pascal identifier?", "Last_Name", "Last-Name", "9A", "$75")
b.m("Which is NOT a valid identifier?", "Average Marks", "Sum", "Num1", "FirstName")
b.m("The only special character allowed in a Pascal identifier is,", "underscore (_)", "hyphen (-)", "dollar ($)", "full stop (.)")
b.m("An identifier must start with,", "an English letter", "a digit", "a space", "an underscore or digit")
b.m("Pascal identifiers Art, art and ART are,", "the same identifier", "three different identifiers", "invalid", "reserved words")
b.m("BEGIN cannot be used as an identifier because it is a,", "reserved word", "data type", "constant", "variable")
b.m("Whole numbers in Pascal use the data type,", "integer", "real", "char", "string")
b.m("Decimal numbers in Pascal use the data type,", "real", "integer", "char", "boolean")
b.m("'k', '#' and '7' are values of the data type,", "char", "string", "integer", "real")
b.m("'Sri Lanka' is a value of the data type,", "string", "char", "integer", "boolean")
b.m("Char and string values are written inside,", "single quotation marks", "curly brackets", "square brackets", "no marks")
b.m("The keyword used to declare variables in Pascal is,", "var", "const", "program", "type only")
b.m("The keyword used to declare constants in Pascal is,", "const", "var", "begin", "real")
b.m("An identifier whose value does not change during execution is a,", "constant", "variable", "loop", "procedure")
b.group("Operators")
b.m("The value of 20 DIV 6 is,", "3", "2", "3.33", "120")
b.m("The value of 20 MOD 6 is,", "2", "3", "0", "6")
b.m("MOD gives the,", "remainder after division", "whole-number quotient", "decimal quotient", "product")
b.m("The result of a comparison expression is always,", "True or False", "an integer", "a string", "a real number")
b.m("The 'not equal to' operator in Pascal is,", "<>", "!=", "=/", "><=")
b.m("(3 >= 2) AND (3 <> 3) evaluates to,", "False", "True", "3", "an error")
b.m("(3 >= 2) OR (3 <> 3) evaluates to,", "True", "False", "2", "an error")
b.m("NOT (5 = 5) evaluates to,", "False", "True", "5", "0")
b.m("An AND expression is True only when,", "both expressions are True", "one expression is True", "both are False", "the first is False")
b.m("An OR expression is False only when,", "both expressions are False", "both are True", "one is True", "the second is True")
b.m("The value of 2 + 3 * 4 in Pascal is,", "14", "20", "24", "9")
b.m("Which is evaluated first in Pascal?", "expressions in brackets", "addition", "comparisons", "OR")
b.m("The assignment operator in Pascal is,", ":=", "=", "==", "=>")
b.m("Each Pascal statement ends with a,", "semicolon (;)", "full stop (.)", "colon (:)", "comma (,)")
b.group("Pascal Program Structure, Input and Output")
b.m("In 'program addNum(input, output);', addNum is,", "the program name (an identifier)", "a reserved word", "a data type", "a constant")
b.m("Comments in Pascal are written inside,", "{ } or (* *)", "[ ]", "< >", "' '")
b.m("Functions used for input in Pascal are,", "read and readln", "write and writeln", "begin and end", "var and const")
b.m("Functions used for output in Pascal are,", "write and writeln", "read and readln", "if and then", "for and do")
b.m("The difference between write and writeln is that writeln,", "moves the cursor to a new line after output", "reads data", "only prints numbers", "clears the screen")
b.m("The main program in Pascal ends with,", "end.", "end;", "stop", "finish")
b.group("Selection in Pascal")
b.m("IF … THEN with no ELSE executes the statement,", "only if the condition is true", "always", "only if the condition is false", "twice")
b.m("When there are several conditions one after another we use a,", "nested IF", "FOR loop", "array", "procedure only")
b.m("When one variable has many ranges of values, the easier statement is,", "CASE", "WHILE", "REPEAT", "FOR")
b.m("In 'case Marks of 75..100 : Grade := 'A'; …', a mark of 80 gives grade,", "A", "B", "C", "W")
b.m("The condition that Marks lies from 0 to 100 inclusive is,", "(Marks >= 0) AND (Marks <= 100)", "(Marks > 0) OR (Marks < 100)", "(Marks >= 0) OR (Marks <= 100)", "NOT (Marks = 100)")
b.group("Repetition in Pascal")
b.m("A FOR … DO loop is used when,", "the number of repetitions is known in advance", "the number of repetitions is unknown", "no repetition is needed", "only strings are used")
b.m("for count := 1 to 10 do runs the loop,", "10 times", "9 times", "11 times", "once")
b.m("FOR … DOWNTO … DO counts,", "from a larger value down to a smaller value", "upwards only", "in steps of 2", "only to zero")
b.m("The loop variable in a Pascal FOR loop must be of type,", "integer (ordinal)", "real", "string", "boolean only")
b.m("In a WHILE … DO loop the condition is checked,", "at the beginning", "at the end", "never", "only once at the end")
b.m("A WHILE loop whose condition is false at the start runs,", "zero times", "once", "forever", "twice")
b.m("A REPEAT … UNTIL loop always runs at least,", "once", "zero times", "twice", "ten times")
b.m("A REPEAT … UNTIL loop stops when the condition becomes,", "true", "false", "zero", "a string")
b.m("A loop whose condition never changes to stop it is an,", "infinite loop", "array", "procedure", "nested IF")
b.m("count := 0; repeat writeln('Pascal'); count := count + 1 until count > 5; prints Pascal,", "6 times", "5 times", "4 times", "once")
b.m("sum := 0; repeat sum := sum + 5; writeln(sum) until sum >= 50; outputs,", "multiples of 5 from 5 to 50", "0 to 50", "only 50", "5 only")
b.m("A loop inside a selection is an example of a,", "nested control structure", "constant", "data type", "translator")
b.group("Arrays")
b.m("A data structure that stores many items of the same type under one name is an,", "array", "identifier", "procedure", "operator")
b.m("var marks : array[0..9] of integer; holds,", "10 integers", "9 integers", "11 integers", "1 integer")
b.m("The first element of array[0..4] is,", "M[0]", "M[1]", "M[4]", "M[5]")
b.m("The index of an array element is written in,", "square brackets [ ]", "round brackets ( )", "curly brackets { }", "quotation marks")
b.m("Elements of an array are stored,", "in adjacent memory locations", "randomly on disk", "in different data types", "only on paper")
b.m("An array can hold,", "only items of the same data type", "mixed data types", "only strings", "only one item")
b.m("Array elements are processed easily using a,", "loop", "comment", "constant", "reserved word")
b.group("Sub-programs")
b.m("A sub-program that returns a value to the main program is a,", "function", "procedure", "constant", "comment")
b.m("A sub-program that does not return a value is a,", "procedure", "function", "variable", "array")
b.m("An advantage of sub-programs is that,", "programs are easier to read and maintain", "programs become longer", "variables are not needed", "errors cannot happen")
b.m("Sub-programs must be declared,", "before the main program", "after end.", "inside comments", "only in pseudocode")
b.group("Programming Languages and Translators")
b.m("A language using only 0s and 1s is,", "machine language", "assembly language", "Pascal", "pseudocode")
b.m("Machine language programs,", "run directly without translation", "need a compiler", "need an interpreter", "are machine independent")
b.m("A disadvantage of machine language is that it is,", "hard for humans to understand and machine dependent", "slow", "machine independent", "English-like")
b.m("Assembly language uses,", "simple symbols (mnemonics)", "only 0 and 1", "full English sentences", "flowcharts")
b.m("Assembly language is translated to machine code by an,", "assembler", "interpreter", "compiler", "editor")
b.m("Machine and assembly languages are,", "low-level languages", "high-level languages", "scripting languages", "declarative languages")
b.m("Which is a high-level language?", "Pascal", "machine code", "assembly", "binary")
b.m("A high-level language program is,", "machine independent but needs translation", "run directly by the CPU", "written in 0s and 1s", "always an assembler")
b.m("A translator that translates and executes one statement at a time is an,", "interpreter", "compiler", "assembler", "editor")
b.m("A translator that translates the whole program into machine code before running is a,", "compiler", "interpreter", "assembler", "debugger only")
b.m("An interpreter translates the program,", "every time the program is run", "only once", "never", "only when there are no errors")
b.m("After compiling once, the program,", "can be run many times without translating again", "must be compiled every time it runs", "cannot run", "becomes assembly language")
b.m("Pascal is an example of a language with a,", "procedural paradigm", "declarative paradigm only", "machine paradigm", "scripting paradigm")
b.m("A paradigm that states what is wanted rather than how to do it is,", "declarative", "procedural", "machine", "assembly")
b.m("Object-oriented programming is based on,", "classes and objects", "only flowcharts", "binary only", "assembler")
b.m("In object-oriented programming, the data of an object are its,", "attributes", "methods", "classes", "loops")
b.m("In object-oriented programming, the code that handles an object's data is its,", "methods", "attributes", "fields", "constants")
b.m("JavaScript and PHP are examples of,", "scripting languages", "machine languages", "assembly languages", "flowcharts")

spec = {
 "book": "Grade 11 ICT",
 "chapter": "Lesson 1: Programming",
 "strands": "ICT",
 "subtitle": "Chapter Question Paper &nbsp;&bull;&nbsp; MCQ &bull; One-Word &bull; Structured Questions",
 "note": "Covers 1.1–1.5: problem analysis and alternative solutions; algorithms and control structures; flowcharts and pseudocode; Pascal identifiers, data types, operators, selection, repetition, arrays and sub-programs; evolution of programming languages, paradigms and translators.",
 "exp_title": "STRUCTURED & PROGRAM-TRACING QUESTIONS",
 "exp_title_short": "Structured Questions",
 "exp_instr": "Answer each question. Show trace tables where a program is given.",
 "mcqs": b.items,
 "oneword": [
  {"group":"Algorithms","q":"Step-by-step procedure to solve a problem.","a":"Algorithm"},
  {"q":"All possible solutions to a problem.","a":"Solution space"},
  {"q":"Control structure that repeats steps.","a":"Repetition"},
  {"q":"Flowchart symbol for a decision.","a":"Diamond"},
  {"q":"Flowchart symbol for input or output.","a":"Parallelogram"},
  {"q":"Algorithm written in simple English.","a":"Pseudocode"},
  {"group":"Pascal","q":"Name given to a variable, constant or program.","a":"Identifier"},
  {"q":"Keyword to declare a variable.","a":"var"},
  {"q":"Pascal assignment operator.","a":":="},
  {"q":"Value of 17 MOD 5.","a":"2"},
  {"q":"Value of 17 DIV 5.","a":"3"},
  {"q":"Statement for many ranges of one variable.","a":"CASE"},
  {"q":"Loop that always runs at least once.","a":"REPEAT … UNTIL"},
  {"q":"Number of elements in array[0..9].","a":"10"},
  {"q":"Sub-program that returns a value.","a":"Function"},
  {"group":"Languages","q":"Language of 0s and 1s.","a":"Machine language"},
  {"q":"Translator for assembly language.","a":"Assembler"},
  {"q":"Translator that works line by line each run.","a":"Interpreter"},
  {"q":"Translator that converts the whole program at once.","a":"Compiler"},
  {"q":"Paradigm based on classes and objects.","a":"Object oriented"},
 ],
 "experiments": [
  {"group":"Algorithms","q":"Identify the input, process and output for calculating the new salary when Rs. 5000 is added to the basic salary.","a":"Input: basic salary. Process: new salary = basic salary + 5000. Output: new salary."},
  {"q":"Write pseudocode to find the total and average of 10 numbers.","a":"BEGIN; Total = 0; n = 1; WHILE n <= 10: READ Number; Total = Total + Number; n = n + 1; ENDWHILE; Average = Total/(n - 1); DISPLAY Total, Average; END."},
  {"q":"Draw (describe) a flowchart to find whether a number is odd or even.","a":"Start → Read number → Remainder = number MOD 2 → decision 'Remainder = 0?' → Yes: display 'Even'; No: display 'Odd' → End."},
  {"group":"Pascal","q":"Give two rules for naming identifiers and classify Sum, 9A, Last-name and Num1 as valid or invalid.","a":"Must start with a letter; only letters, digits and underscore; no spaces; not a reserved word. Sum valid, 9A invalid, Last-name invalid, Num1 valid."},
  {"q":"Evaluate: (a) 23 MOD 4  (b) 23 DIV 4  (c) (7 > 2) AND (3 = 4)  (d) NOT (6 < 2).","a":"(a) 3  (b) 5  (c) False  (d) True."},
  {"q":"Trace: x := 2; while x < 40 do x := x * 3; writeln(x);","a":"x: 2 → 6 → 18 → 54; 54 < 40 is false, so 54 is printed."},
  {"q":"Compare WHILE … DO and REPEAT … UNTIL loops (two differences).","a":"WHILE checks the condition first and may run zero times; it runs while the condition is true. REPEAT checks at the end, runs at least once and stops when the condition becomes true."},
  {"q":"Write a Pascal program segment that reads 35 marks into an array and finds the highest mark.","a":"for i := 0 to 34 do read(marks[i]); max := marks[0]; for i := 1 to 34 do if marks[i] > max then max := marks[i]; writeln('Maximum = ', max);"},
  {"group":"Languages","q":"Distinguish between a procedure and a function.","a":"Both are sub-programs declared before the main program. A function returns a value to the main program; a procedure does not."},
  {"q":"Give two differences between a compiler and an interpreter.","a":"A compiler translates the whole program at once and the machine code can be run many times; an interpreter translates and executes line by line every time the program runs, stopping at the first error."},
 ],
 "diagrams": [],
}

if __name__ == "__main__":
    out = sys.argv[1]
    ans = sys.argv[2] if len(sys.argv) > 2 else out[:-4] + " - ANSWERS.pdf"
    build(spec, out, ans)
