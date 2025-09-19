# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'images', 'ICT', 'G10', 'ch08') + '/'

meta = {"book": "Grade 10 ICT",
        "chapter": "Chapter 8: Electronic Presentations",
        "strands": "ICT"}

intro = ("**Presentation software** (PowerPoint, LibreOffice Impress) builds **slides** with text, images, audio and "
         "video to share ideas clearly with an audience.")

sections = [
 {"heading":"1. Presentations & Tools","points":[
   "A **presentation** shares ideas with a group using **slides**.",
   "Old tools: **OHP** (transparent sheets \u2014 no audio/video, can't erase) and **slide projector**.",
   "Modern: the **multimedia projector** \u2014 fast, and can include **audio & video** (a **multimedia e-presentation**).",
 ]},
 {"heading":"2. A Good Presentation","points":[
   "About **6\u20139 lines** per slide; font **\u2265 32 pt**; at most **2 images**; **one animation** per slide.",
   "Check **spelling & grammar**; use good **colour contrast** (avoid dark red everywhere); keep the **audience** focused.",
 ]},
 {"heading":"3. Software","points":[
   "**MS PowerPoint, Keynote** (proprietary); **LibreOffice/OpenOffice Impress** (**open-source**).",
   "Online (cloud): **Office 365, Google Slides** \u2014 no install, save on the internet.",
 ]},
 {"heading":"4. The Interface","points":[
   "**Slide pane** (mini slides), **workspace** (build the slide), **task pane** (animations/transitions).",
   "**Notes pane** = speaker notes, **not** shown to the audience. **Status bar** shows the slide number.",
 ],
 "images":[(FIG+"ic8_interface.png","The presentation workspace")]},
 {"heading":"5. Views","points":[
   "**Normal** = create/edit; **Slide Sorter** = reorder mini slides; **Reading** = read text clearly.",
   "**Slide Show** = full screen for the audience (**F5** to start, **Esc** to exit).",
 ],
 "images":[(FIG+"ic8_views.png","The four views")]},
 {"heading":"6. Building & Showing","points":[
   "Use **layouts** (placeholder arrangement) and **themes/templates** (colours & fonts); set the **background**.",
   "**Insert** tab: text boxes, pictures, shapes, clip art, **audio/video** (Insert \u2192 Media).",
   "**[[Slide transition]]** = how one slide changes to the next; **[[animation]]** = effect on an object (Entrance, Emphasis, Exit).",
   "**File \u2192 Print** to print slides or **handouts** (with space for the audience to take notes).",
 ]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
