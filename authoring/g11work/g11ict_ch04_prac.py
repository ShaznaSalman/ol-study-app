# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_practical import build_practical

meta = {"book": "Grade 11 ICT", "chapter": "Lesson 4: Multimedia"}

intro = ("Part A has calculations that often appear in O/L papers. Part B gives step-by-step projects to "
         "do in GIMP, Vectorian Giotto, Audacity and Windows Movie Maker (or similar free software).")

sections = [
 {"heading": "A1. Colours and Bits per Pixel",
  "method": ["Colours = 2 to the power of bits per pixel. To find bits, ask: 2 to what power gives the colours?"],
  "worked": [("How many colours can be shown with 4 bits per pixel?",
              ["Colours = 2 to the power 4", "= 16"], "16 colours"),
             ("How many bits per pixel are needed for 256 colours?",
              ["2 to the power 8 = 256"], "8 bits")],
  "practice": [("Colours with 1 bit per pixel?", "2"), ("Colours with 3 bits per pixel?", "8"),
               ("Bits needed for 64 colours?", "6"), ("Bits needed for 1024 colours?", "10"),
               ("A colour pixel uses 8 bits for each of R, G and B. How many bits per pixel?", "24 bits")]},
 {"heading": "A2. Resolution and File Size",
  "method": ["Pixels = width × height. Size in bits = pixels × bits per pixel; divide by 8 for bytes."],
  "worked": [("An image is 250 × 175 pixels. How many pixels?",
              ["250 × 175 = 43 750"], "43 750 pixels"),
             ("A 100 × 80 image uses 24 bits per pixel. Find its uncompressed size in bytes.",
              ["Pixels = 8000", "Bits = 8000 × 24 = 192 000", "Bytes = 192 000 / 8 = 24 000"], "24 000 bytes (about 23.4 KB)")],
  "practice": [("Pixels in a 640 × 480 image?", "307 200"),
               ("Pixels in a 1200 × 800 image?", "960 000"),
               ("Size in bytes of a 200 × 100 image at 8 bits per pixel?", "20 000 bytes"),
               ("Why is a high resolution image larger in file size?", "It has more pixels, each storing colour bits")]},
 {"heading": "A3. RGB Triplets",
  "method": ["Each value 0–255; in hexadecimal 00–FF. (0,0,0) black, (255,255,255) white."],
  "worked": [("Write RGB(245, 102, 36) in hexadecimal.",
              ["245 = 15 × 16 + 5 → F5", "102 = 6 × 16 + 6 → 66", "36 = 2 × 16 + 4 → 24"], "F56624")],
  "practice": [("What colour is RGB(255, 0, 0)?", "Red"), ("What colour is RGB(0, 0, 0)?", "Black"),
               ("What is ffffff in HTML notation?", "White"), ("Write RGB(0, 128, 255) in hexadecimal.", "0080FF"),
               ("Which colour model should be used for a printed poster?", "CMYK")]},
 {"heading": "A4. Choosing Formats and Types",
  "worked": [("Choose raster or vector for a school logo that will be printed on a pen and a banner.",
              ["The logo must be resized a lot", "Vector graphics keep quality when resized"], "Vector")],
  "practice": [("Photograph for a website that must load fast?", "JPEG (lossy)"),
               ("Image that must keep its exact original quality?", "PNG (lossless)"),
               ("Native project file of GIMP?", ".xcf"), ("Native file of Audacity?", ".aup"),
               ("Native file of Windows Movie Maker?", ".wlmp"), ("Giotto animation exported for the web?", ".swf")]},
 {"heading": "B1. GIMP Project: Photo Collage",
  "method": ["File → New (1200 × 800 px). Open each photo; add an alpha channel; select with Ellipse Select; Copy.",
             "In the new image: Edit → Paste as → New Layer; use Move and Scale tools.",
             "Use the eye icon and opacity; then Merge Visible Layers; Crop; add a border; Save (.xcf) and Export (.png)."],
  "practice": [("Make a collage of three photos of a school event with a title 'Sports Meet'.", "Teacher checks layers, scaling, text and export"),
               ("Create a 'NATURE' text graphic with a white text border on a coloured background.", "Teacher checks text layer and border layer")]},
 {"heading": "B2. Giotto Project: Moving Ball",
  "method": ["Draw a ball in frame 1 (key frame). Insert a key frame at frame 24 and move the ball.",
             "Select frames 1–24 → Create Motion Tween. Play with the built-in player. Export as .swf."],
  "practice": [("Animate a ball moving from the top to the bottom of the stage.", "Teacher checks key frames and motion tween"),
               ("Add a text layer with the 'Falling Leaf' effect and extend the background to the same frame.", "Teacher checks layers and timeline")]},
 {"heading": "B3. Audacity and Movie Maker",
  "practice": [("Record a 30-second introduction about your school, trim silence and export as MP3.", "Teacher checks the exported MP3"),
               ("Make a video clip of five photos with transitions, a title, captions, credits and background music; save as a movie.", "Teacher checks transitions, title, credits and music")]},
]

if __name__ == "__main__":
    build_practical(meta, intro, sections, sys.argv[1])
