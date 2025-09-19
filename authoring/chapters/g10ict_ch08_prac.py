# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_practical import build_practical

meta = {"book": "Grade 10 ICT",
        "chapter": "Chapter 8: Electronic Presentations"}

intro = ("Open a presentation program (PowerPoint or LibreOffice Impress) and build a short presentation by "
         "completing these tasks. The 'Answer' gives the menu/tool you should use.")

sections = [
 {"heading":"1. Create & Save a Presentation",
  "method":["Start the program; a title slide opens. Add slides with Home → New Slide.",
            "Save with File → Save As."],
  "worked":[("Make a 4-slide presentation (title, two content slides, conclusion) and save it.",
             ["1. Type a title and subtitle on slide 1.",
              "2. Home → New Slide, choose a layout, add content; repeat.",
              "3. Add a conclusion slide.",
              "4. File → Save As → name it 'MyFirstPresentation'."],
             "Home → New Slide; File → Save As")],
  "practice":[("Create a new presentation and add a title slide with your topic.","Title slide layout"),
              ("Add three more slides, each with a heading and a few points.","Home → New Slide"),
              ("Save the presentation in your folder.","File → Save As"),
              ("Apply a theme/template to change the colours & fonts.","Design → Theme")]},

 {"heading":"2. Format a Slide",
  "method":["Keep it readable: 6–9 lines, font 32 pt or more, at most 2 images, good colour contrast."],
  "worked":[("Make a slide readable from the back of the room.",
             ["1. Keep to about 6–9 short lines.",
              "2. Set the font size to 32 pt or more.",
              "3. Use a dark text on a light background (good contrast)."],
             "Large font, few lines, good contrast")],
  "practice":[("Change a heading's colour to make it stand out.","Font colour"),
              ("Change the slide background colour.","Design → Background Styles"),
              ("Insert a text box and type a caption.","Insert → Text Box"),
              ("Check the spelling and grammar of your slides.","Review / Tools → Spelling")]},

 {"heading":"3. Insert Objects",
  "method":["Use the Insert tab/menu for pictures, shapes, clip art, audio and video."],
  "worked":[("Add a picture and a shape to a slide.",
             ["1. Insert → Picture → choose the image file.",
              "2. Insert → Shape → draw the shape on the slide."],
             "Insert → Picture / Shape")],
  "practice":[("Insert a picture from a file.","Insert → Picture"),
              ("Insert a sound clip.","Insert → Media → Audio"),
              ("Insert a short video.","Insert → Media → Video"),
              ("Insert a shape (e.g. an arrow).","Insert → Shape")]},

 {"heading":"4. Animation & Transitions",
  "method":["Transition = how a whole slide changes to the next. Animation = effect on an object (Entrance, Emphasis, Exit).",
            "Use them sparingly so they don't distract."],
  "worked":[("Add a transition between slides and an entrance animation to a title.",
             ["1. Transitions tab → choose a transition (set speed/sound).",
              "2. Select the title → Animations → add an Entrance effect.",
              "3. Set it to start on a mouse click or automatically."],
             "Transitions tab + Animations tab")],
  "practice":[("Apply a transition to one slide.","Transitions → choose effect"),
              ("Add an 'Entrance' animation to a picture.","Animations → Entrance"),
              ("Set an animation to start automatically.","Animation → Timing → Start"),
              ("What is the difference between a transition and an animation?","Transition = whole slide; animation = object on a slide")]},

 {"heading":"5. Run & Print",
  "method":["Run with Slide Show (F5). Print with File → Print; choose handouts for the audience."],
  "practice":[("Start the slide show from the first slide.","Slide Show / press F5"),
              ("Exit the slide show.","Press Esc"),
              ("Reorder your slides.","Slide Sorter view"),
              ("Print the slides as handouts for the audience.","File → Print → Handouts"),
              ("Print only slides 2 to 4.","File → Print → Slides 2-4")]},
]

if __name__ == "__main__":
    build_practical(meta, intro, sections, sys.argv[1])
