# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11ict4') + '/'
meta = {"book": "Grade 11 ICT", "chapter": "Lesson 4: Multimedia", "strands": "ICT"}
intro = ("**Multimedia** combines text, still graphics, animation, audio and video. **Digital graphics** are images created with graphic software; their basic elements are **pixel**, **resolution**, **size** and **colour**.")
sections = [
 {"heading": "1. Pixels and Colour Depth", "points": [
   "A **[[pixel]]** is a tiny coloured dot; a graphic is a grid (**bitmap**) of pixels. Enlarging a low-pixel image lowers its quality.",
   "**Bits per pixel (bpp)** sets the number of colours: 1 bit = 2 colours, 2 bits = 4, 8 bits = 256, 24 bits = about 16 million.",
 ],
  "equations": [{"lhs": "Colours", "rhs": "2^{bpp}"}]},
 {"heading": "2. Resolution", "points": [
   "**[[Resolution]]**: width × height in pixels, e.g. 250 × 175 = 43 750 pixels. Higher resolution = better quality, bigger file.",
   "Quality also measured in **ppi** (pixels per inch) or **dpi** (dots per inch).",
 ]},
 {"heading": "3. Colour Models", "points": [
   "**RGB** (Red, Green, Blue): coloured **light** for screens and TV.",
   "**CMYK** (Cyan, Magenta, Yellow, Black): coloured **ink** for printing.",
   "Each primary has **256** levels (0–255). **RGB triplet** from (0, 0, 0) black to (255, 255, 255) white; e.g. RGB(245, 102, 36) = F5 66 24 in hexadecimal.",
   "Primary = single colour; secondary = mix of two; tertiary = mix of three.",
 ],
  "images": [(FIG + "ict4_models.png", "RGB and CMYK colour models")]},
 {"heading": "4. Compression and Graphic Types", "points": [
   "**Lossy**: smaller file, some quality lost (e.g. **JPEG**); fast to download. **Lossless**: original quality kept (e.g. **PNG**, **GIF**, RAW).",
   "**[[Raster]]** (bitmap): made of pixels; loses quality when enlarged; photos (GIMP, Photoshop).",
   "**[[Vector]]**: made of lines and curves stored as data; no quality loss when resized; logos (Adobe Illustrator, CorelDRAW, DrawPlus).",
 ]},
 {"heading": "5. GIMP", "points": [
   "**GIMP**: free, open source **raster** editor (UNIX based; runs on Windows and Mac).",
   "Parts: **toolbox**, **tool options**, **image window**, **layers/channels/paths**, brushes/patterns/gradients. Single-Window Mode under Windows menu.",
   "Tools: rectangle/ellipse select, fuzzy select, bucket fill, blend, pencil, paintbrush, clone, move, scale, rotate, crop, text, zoom, colour picker.",
   "**Layers** are like transparent sheets; the **eye** icon shows/hides a layer; **opacity** changes transparency; **alpha channel** gives transparency; finally **Merge Visible Layers**.",
   "Native format **.xcf**; **Export** to JPEG or PNG. Colours as HTML notation: 000000 black, ffffff white.",
 ]},
 {"heading": "6. 2D Animation", "points": [
   "**Animation**: an optical illusion of movement from frames shown in sequence.",
   "**Key frame**: main frame set by the user (start and end). **Tween frames**: made by the software for smooth motion. **Blank key frame**: empty frame for new content.",
   "Smooth motion: **24 fps**; with two key frames the software makes **22** tween frames.",
   "**Vectorian Giotto**: free, no coding. Parts: drawing toolbar, built-in player, layers, **timeline**, work stage, properties. Saves **.vgd**; exports Flash **.swf**.",
 ],
  "images": [(FIG + "ict4_frames.png", "Key frames and tween frames")]},
 {"heading": "7. Audio", "points": [
   "**Audacity**: free audio recorder and editor (Windows, Mac, Linux): record, trim, mix, join, change speed and pitch.",
   "Project saved as **.aup**; **Export Audio** to WAV, AIFF, FLAC, MP2, MP3, Ogg Vorbis (with metadata).",
 ]},
 {"heading": "8. Video", "points": [
   "**Windows Movie Maker**: free video editor. Parts: **preview/player pane**, **timeline (storyboard)**, editing panel.",
   "Add videos and photos, **transitions** (how frames change), **pan and zoom**, **title**, **caption**, **credits**, **add music**.",
   "Project saved as **.wlmp**; **Save Movie** for computer, phone or social media (YouTube, Facebook).",
 ]},
]
if __name__ == "__main__":
    build_notes_twocol(meta, intro, sections, sys.argv[1])
