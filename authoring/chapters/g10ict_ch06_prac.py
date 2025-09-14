# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_practical import build_practical

meta = {"book": "Grade 10 ICT",
        "chapter": "Chapter 6: Word Processing"}

intro = ("Open a word-processing program (MS Word or LibreOffice Writer) and complete these hands-on tasks. "
         "The 'Answer' gives the menu/tool you should use.")

sections = [
 {"heading":"1. Create & Save a Document",
  "method":["Open the program and start a new blank document.",
            "Set the page: Page Layout → Page Setup (Word) / Format → Page (Writer)."],
  "worked":[("Set up an A4 page in landscape with 2 cm left/right margins, type a paragraph and save it.",
             ["1. Open a new document.",
              "2. Page Setup → choose A4, Landscape, set the margins.",
              "3. Type your paragraph.",
              "4. Save (Ctrl+S) in your folder with a suitable name."],
             "Use Page Setup for size/orientation/margins; save with Ctrl+S")],
  "practice":[("Create a new document, set it to A4 Portrait, and save it as 'Task1'.","Page Setup → A4 / Portrait; Ctrl+S"),
              ("Change the margins to 2.5 cm on all sides.","Page Setup → Margins"),
              ("Save the same document again as a PDF.","File → Save As / Print → PDF")]},

 {"heading":"2. Text & Paragraph Formatting",
  "method":["Select the text first, then apply the tool.",
            "Character tools: Font group (Word) / Formatting toolbar (Writer). Paragraph tools: Paragraph group/dialog."],
  "worked":[("Make a title bold, size 16, centred; justify the body paragraph.",
             ["1. Select the title → Bold (Ctrl+B), set size 16, click Center.",
              "2. Select the paragraph → click Justify."],
             "Font group for bold/size; Paragraph group for alignment")],
  "practice":[("Make a selected word italic and underlined.","Ctrl+I and Ctrl+U"),
              ("Change a paragraph's line spacing to 1.5.","Paragraph → Line spacing"),
              ("Give the first line of a paragraph a first-line indent.","Paragraph → Indentation"),
              ("Change a heading's font colour to blue.","Font group → Font colour")]},

 {"heading":"3. Lists, Tables & Objects",
  "method":["Lists: Paragraph group → Bullets / Numbering (press Tab for a sub-level).",
            "Tables & pictures: the Insert tab/menu."],
  "worked":[("Insert a 3-column, 4-row table and type headings in the first row.",
             ["1. Insert → Table → choose 3 columns, 4 rows.",
              "2. Type the column headings in row 1."],
             "Insert → Table")],
  "practice":[("Make a numbered list of 5 steps.","Paragraph → Numbering"),
              ("Make a bulleted list with one sub-level (use Tab).","Bullets + Tab"),
              ("Insert a picture/clip art into the document.","Insert → Picture / Clip Art"),
              ("Add a header with your name and a footer with the page number.","Insert → Header & Footer / Page Number")]},

 {"heading":"4. Proof-reading",
  "method":["Spelling & grammar: the Review/Tools menu. Find & Replace: Home → Editing (Word) / Edit menu."],
  "worked":[("Correct the mis-spelt word 'camputing' and replace every 'business' with 'trade'.",
             ["1. Right-click the red-underlined word → choose the correct spelling.",
              "2. Open Replace → Find 'business', Replace with 'trade' → Replace All."],
             "Spell check + Find & Replace")],
  "practice":[("Find the word 'storage' in your document.","Find (Ctrl+F)"),
              ("Replace all 'expensive' with 'luxurious'.","Replace (Ctrl+H) → Replace All"),
              ("Use the thesaurus to find a synonym for a word.","Review/Tools → Thesaurus")]},

 {"heading":"5. Mail Merge",
  "method":["Word: Mailings → Start Mail Merge → Letter; choose/type recipients; Insert Merge Field; Finish & Merge.",
            "Writer: Tools → Mail Merge Wizard and follow the steps."],
  "worked":[("Create a letter inviting 10 parents, each addressed by name using mail merge.",
             ["1. Type the letter, leaving spaces for ‹First Name›, ‹Address›, ‹Date›.",
              "2. Start Mail Merge → create the address list (Title, First Name, Last Name, Address, Date, Time).",
              "3. Insert the merge fields where needed.",
              "4. Finish & Merge to produce the individual letters, then print/save."],
             "Mailings → Start Mail Merge / Tools → Mail Merge Wizard")],
  "practice":[("Name the two main parts of a mail merge.","Master document + data source (address list)"),
              ("What is inserted where each person's name should appear?","A merge field (e.g. ‹First Name›)"),
              ("How do you produce the final set of personalised letters?","Finish & Merge (edit individual documents)")]},

 {"heading":"6. Shortcut Keys to Learn",
  "method":["Practise these common shortcuts while editing."],
  "practice":[("Shortcut to save.","Ctrl + S"),
              ("Shortcut to copy / paste.","Ctrl + C / Ctrl + V"),
              ("Shortcut to cut.","Ctrl + X"),
              ("Shortcut to undo / redo.","Ctrl + Z / Ctrl + Y"),
              ("Shortcut to make text bold / italic / underline.","Ctrl + B / Ctrl + I / Ctrl + U"),
              ("Shortcut to select all and to print.","Ctrl + A and Ctrl + P")]},
]

if __name__ == "__main__":
    build_practical(meta, intro, sections, sys.argv[1])
