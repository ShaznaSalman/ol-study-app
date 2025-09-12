# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'images', 'ICT', 'G10', 'ch05') + '/'

meta = {"book": "Grade 10 ICT",
        "chapter": "Chapter 5: Operating Systems",
        "strands": "ICT"}

intro = ("The **operating system (OS)** is the system software that manages the whole computer and gives the user "
         "an interface. This chapter covers software types, the OS, its services, interfaces and files.")

sections = [
 {"heading":"1. Hardware, Firmware & Software","points":[
   "**Hardware** = physical parts; **firmware** = boot instructions in **ROM**; **software** = instructions.",
   "**Booting** loads the OS into **RAM**: CPU \u2192 **BIOS** \u2192 **POST** (tests hardware) \u2192 **MBR** \u2192 OS \u2192 interface.",
 ]},
 {"heading":"2. Types of Software","points":[
   "**System software:** **operating system**, **utility software** (anti-virus, formatting), **language translators** (assembler, compiler, interpreter).",
   "**Application software:** word processing, spreadsheets, database, browsers, games.",
 ],
 "images":[(FIG+"ic5_software.png","Classification of software")]},
 {"heading":"3. The Operating System","points":[
   "The **[[operating system]]** lets the user work with the hardware and manages the whole system.",
   "Examples: **Windows, Mac OS** (proprietary); **Ubuntu, Android, Hanthana** (free & open-source).",
   "Types: **single-user** (MS-DOS), **multi-user** (server), **multi-tasking** (Windows 7, Ubuntu), **real-time** (ATM).",
 ]},
 {"heading":"4. Services of the OS","points":[
   "**Manage hardware:** **process, memory, device, file, security, network** management.",
   "A **[[process]]** is a running program. **Device drivers** let devices work; **plug-and-play** installs them automatically.",
   "**Provide a user interface:** a **CLI** (type commands) or a **GUI** (**WIMP** = Windows, Icons, Menus, Pointer).",
 ],
 "images":[(FIG+"ic5_services.png","Services of an OS")]},
 {"heading":"5. Utility Programs","points":[
   "Backup, disk scanner, **defragmentation**, file compression, **task manager**, anti-virus, clipboard, screensaver.",
   "**Partitioning** = split one drive into logical drives (C:, D:). **Formatting** = prepare a drive to store data.",
   "**Defragmentation** reorders scattered file pieces for speed (Linux rarely needs it). Both partitioning & formatting **delete data**.",
 ]},
 {"heading":"6. Files & Drives","points":[
   "A file name = **name + extension** (separated by a **full stop**): e.g. **.docx** (Word), **.xlsx** (Excel), **.pptx** (PowerPoint), **.exe** (program).",
   "The OS uses the **extension** to know the file type; file **properties** include type, size, date and location.",
   "**Drives** are named C:, D:, E: in Windows; Linux uses **directories** (no C:/D:).",
 ]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
