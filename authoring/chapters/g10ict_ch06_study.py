# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol

meta = {"book": "Grade 10 ICT",
        "chapter": "Chapter 6: Word Processing",
        "strands": "ICT"}

intro = ("**Word processing** software (MS Word, LibreOffice Writer) prepares documents that can be formatted, "
         "saved, edited and printed — far beyond a typewriter.")

sections = [
 {"heading":"1. Word Processing","points":[
   "**[[Word processing]]** = preparing documents in different styles.",
   "Benefits over a typewriter: **formatting, saving/retrieving, reprinting, images, spell-check, find & replace, mail merge**.",
   "Software: **MS Word, WordPerfect** (proprietary); **LibreOffice/OpenOffice Writer** (**FOSS**). Online: **Google Docs** (cloud — no install, access anywhere).",
 ]},
 {"heading":"2. The Interface","points":[
   "**Title bar** (document name), **ribbon**/**menu bar** (tabs & groups), **Quick Access Toolbar** (save, undo).",
   "**Status bar** (page/word count), **scroll bar**, **zoom** (on-screen size only).",
   "In MS Word, tools are grouped: **Clipboard, Font, Paragraph, Styles, Editing**.",
 ]},
 {"heading":"3. Page Setup & Selection","points":[
   "**Page setup:** paper **size** (A4, A5, Letter), **orientation** (portrait/landscape), **margins**.",
   "Select before formatting: **double-click** a word, **triple-click** a paragraph, **Ctrl+A** the whole document.",
 ]},
 {"heading":"4. Formatting","points":[
   "**Character:** bold, italic, underline, font, size, colour, sub/superscript.",
   "**Paragraph:** alignment (**left, centre, right, justify**), **indentation** (first-line, hanging), line & paragraph spacing.",
   "**Lists:** bullets, numbering, multilevel (**Tab** for a sub-level); plus shading & borders.",
 ]},
 {"heading":"5. Objects & Proof-reading","points":[
   "**Insert** tab: pictures/clip art, **symbols**, **header/footer**, **page numbers**, **columns**, **tables** (merge/split cells).",
   "**Spell & grammar check**, **thesaurus** (synonyms), **Find & Replace** (change every occurrence).",
 ]},
 {"heading":"6. Printing & Mail Merge","points":[
   "**Print preview** checks the look; **File → Print** sets printer, pages and copies; save as **PDF** to keep the layout.",
   "**[[Mail merge]]** sends one letter to many people: a **master document** + a **data source** (address list) joined by **merge fields**.",
   "Shortcuts: **Ctrl+C/V/X** copy/paste/cut, **Ctrl+S** save, **Ctrl+B/I/U** bold/italic/underline, **Ctrl+Z** undo, **Ctrl+P** print.",
 ]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
