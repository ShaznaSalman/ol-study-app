# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_paper import build
from mcqkit import Bank

b = Bank(2404)
b.group("Digital Graphics Basics")
b.m("Images created using computer graphic software are called,", "digital graphics", "analogue images", "paintings", "photocopies")
b.m("The basic elements of a digital graphic are,", "pixel, resolution, size and colour", "byte, bit, word and file", "CPU, RAM, ROM and disk", "text, audio, video and animation")
b.m("A tiny illuminated coloured dot on a screen is a,", "pixel", "bit", "byte", "vector")
b.m("A digital graphic made of a grid of pixels is called a,", "bitmap", "vector", "font", "timeline")
b.m("When a graphic with few pixels is enlarged, its quality,", "decreases", "increases", "stays the same", "doubles")
b.m("Enlarging a graphic changes the,", "size of each pixel", "number of colours", "colour model", "file format")
b.m("The basic element of a digital graphic is the,", "pixel", "layer", "frame", "brush")
b.group("Bits per Pixel and Colours")
b.m("bpp stands for,", "bits per pixel", "bytes per page", "bits per print", "binary picture point")
b.m("Graphics using more bits per pixel are,", "higher in quality", "lower in quality", "always black and white", "smaller in file size")
b.m("One bit per pixel can show,", "2 colours", "1 colour", "4 colours", "8 colours")
b.m("Two bits per pixel can show,", "4 colours", "2 colours", "8 colours", "16 colours")
b.m("Four bits per pixel can show,", "16 colours", "8 colours", "4 colours", "32 colours")
b.m("Eight bits per pixel can show,", "256 colours", "128 colours", "64 colours", "512 colours")
b.m("The number of colours from bits per pixel is given by,", "2^{bpp}", "bpp × 2", "bpp^{2}", "8 × bpp")
b.m("The bits per pixel needed for 16 colours is,", "4", "16", "8", "2")
b.m("The bits per pixel needed for 32 colours is,", "5", "6", "4", "32")
b.m("A full-colour pixel using 8 bits each for R, G and B uses,", "24 bits", "8 bits", "16 bits", "32 bits only")
b.m("The number of colours recognisable by the naked eye is about,", "16 million", "256", "1 million", "65 thousand")
b.m("Which statement about bits per pixel is correct?", "they cannot be found just by looking at the graphic", "they are always 1", "they are printed on the image", "they decide the screen size")
b.group("Resolution")
b.m("The physical dimension of a digital graphic measured in pixels is its,", "resolution", "colour depth", "file format", "opacity")
b.m("A graphic 250 pixels wide and 175 pixels high has,", "43 750 pixels", "425 pixels", "4375 pixels", "437 500 pixels")
b.m("A 640 × 480 image has,", "307 200 pixels", "1120 pixels", "30 720 pixels", "3 072 000 pixels")
b.m("A high resolution graphic is,", "higher in quality", "lower in quality", "always smaller", "always vector")
b.m("ppi stands for,", "pixels per inch", "points per image", "prints per inch", "pages per inch")
b.m("dpi stands for,", "dots per inch", "data per image", "digits per inch", "dots per image")
b.m("A graphic with many pixels, colours and high resolution has a,", "large file size", "small file size", "no file size", "lossless format only")
b.group("Colour Models")
b.m("The colour model used for screens and televisions is,", "RGB", "CMYK", "HTML", "JPEG")
b.m("The colour model used for printing with inks is,", "CMYK", "RGB", "PNG", "bpp")
b.m("The primary colours of the RGB model are,", "red, green and blue", "cyan, magenta and yellow", "red, yellow and blue", "black and white")
b.m("In CMYK, K stands for,", "black", "key blue", "kelvin", "khaki")
b.m("CMYK stands for,", "cyan, magenta, yellow, black", "colour, mix, yellow, key", "cyan, maroon, yellow, blue", "cyan, magenta, yellow, khaki")
b.m("The RGB model creates colours using,", "coloured light", "coloured ink", "coloured paper", "coloured pencils")
b.m("A colour made by mixing two primary colours is a,", "secondary colour", "primary colour", "tertiary colour", "neutral colour")
b.m("A colour made by mixing three colours is a,", "tertiary colour", "secondary colour", "primary colour", "base colour")
b.m("The number of levels of each primary colour in the RGB model is,", "256 (0–255)", "100 (0–99)", "16 (0–15)", "1000")
b.m("RGB(255, 255, 255) is,", "white", "black", "red", "grey")
b.m("RGB(0, 0, 0) is,", "black", "white", "blue", "green")
b.m("RGB(245, 102, 36) written in hexadecimal is,", "F5 66 24", "245 102 36", "FF 66 24", "F5 60 20")
b.m("The HTML notation for white is,", "ffffff", "000000", "ff0000", "00ff00")
b.m("The model to choose depends on the,", "output device or media", "file name", "user's age", "keyboard")
b.group("Compression and Graphic Types")
b.m("Reducing the file size of a graphic is,", "compression", "resolution", "rendering", "layering")
b.m("Compression that reduces quality is,", "lossy compression", "lossless compression", "vector compression", "RGB compression")
b.m("Compression that keeps the original quality is,", "lossless compression", "lossy compression", "raster compression", "CMYK compression")
b.m("A common lossy format for photos is,", "JPEG", "PNG", "RAW", "XCF")
b.m("A lossless format is,", "PNG", "JPEG", "MP3", "swf")
b.m("Lossy compression is useful because files,", "save and download faster", "become higher quality", "become larger", "cannot be opened")
b.m("A graphic made up of pixels is a,", "raster graphic", "vector graphic", "font", "timeline")
b.m("A graphic made of straight and curved lines stored as data is a,", "vector graphic", "raster graphic", "bitmap", "pixel graphic")
b.m("A graphic that does not lose quality when resized is a,", "vector graphic", "raster graphic", "JPEG photo", "bitmap")
b.m("Which is a raster graphics program?", "Adobe Photoshop", "Adobe Illustrator", "CorelDRAW", "DrawPlus")
b.m("Which is a vector graphics program?", "Adobe Illustrator", "GIMP", "Microsoft Photo Editor", "Artweaver")
b.m("The best type of graphic for a logo that will be resized often is,", "vector", "raster", "JPEG", "bitmap")
b.group("GIMP")
b.m("GIMP is,", "a free, open source image editing program", "a paid vector program", "an animation program", "an audio editor")
b.m("GIMP produces,", "raster graphics", "vector graphics only", "audio files", "video clips")
b.m("GIMP was originally developed for the,", "GNU/UNIX environment", "Mac only", "mobile phones only", "DOS")
b.m("The native file format of GIMP is,", ".xcf", ".vgd", ".aup", ".wlmp")
b.m("To save a GIMP image as a PNG or JPEG you use,", "Export", "Save only", "Merge", "Crop")
b.m("The GIMP tool that fills an area with colour is the,", "bucket fill tool", "clone tool", "zoom tool", "move tool")
b.m("The GIMP tool that selects areas of similar colour is the,", "fuzzy select tool", "rectangle select tool", "crop tool", "text tool")
b.m("The GIMP tool that copies pixels from one part of an image to another is the,", "clone tool", "bucket fill", "blend tool", "zoom tool")
b.m("The GIMP tool that removes unwanted outer parts of an image is the,", "crop tool", "scale tool", "rotate tool", "pencil tool")
b.m("The tool that paints hard-edged lines is the,", "pencil", "paintbrush", "airbrush", "smudge")
b.m("The tool that changes the size of a layer or selection is the,", "scale tool", "move tool", "colour picker", "zoom tool")
b.m("The tool that picks the colour of any part of an image is the,", "colour picker", "bucket fill", "clone", "crop")
b.m("Layers in GIMP are like,", "transparent sheets of paper", "folders on disk", "printed pages", "timeline frames")
b.m("Using separate layers for each picture means,", "changes to one layer do not affect another", "the image cannot be edited", "the file is always smaller", "colours are lost")
b.m("The eye icon in the Layers window is used to,", "show or hide a layer", "delete a layer", "rename a layer", "zoom in")
b.m("Opacity controls,", "how transparent a layer is", "the image size", "the file format", "the colour model")
b.m("Adding an alpha channel to a layer allows,", "transparency", "more colours", "sound", "animation")
b.m("Combining all visible layers into one is done with,", "Merge Visible Layers", "Crop", "Export", "Alpha to Selection")
b.m("Single-Window Mode in GIMP is selected from the,", "Windows menu", "File menu", "Layer menu", "Filters menu")
b.group("2D Animation")
b.m("Animation is,", "an optical illusion of movement from a sequence of frames", "a single still picture", "an audio recording", "a type of compression")
b.m("The main frames set by the user at the start and end of a motion are,", "key frames", "tween frames", "blank frames", "layers")
b.m("Frames created by the software between key frames are,", "tween frames", "key frames", "blank key frames", "layers")
b.m("The frame rate for smooth motion mentioned in the lesson is,", "24 frames per second", "2 frames per second", "100 frames per second", "1 frame per second")
b.m("In a 24-frame motion with two key frames, the number of tween frames is,", "22", "24", "2", "12")
b.m("A frame that provides an empty space for new content is a,", "blank key frame", "tween frame", "layer", "work stage")
b.m("The speed of an animation can be changed by changing the,", "frame rate", "colour model", "file name", "resolution only")
b.m("Vectorian Giotto is,", "free animation software that needs no coding", "an audio editor", "a web browser", "a paid photo editor")
b.m("The part of Giotto where animations are created is the,", "work stage", "timeline", "properties window", "player")
b.m("The part of Giotto that sets the time of each frame is the,", "timeline", "work stage", "colour window", "toolbar")
b.m("The Giotto feature used to play, stop and rewind an animation is the,", "built-in player", "timeline", "pen tool", "layer window")
b.m("Smooth movement between two key frames in Giotto is created with,", "Create Motion Tween", "Insert Blank Frame", "Merge Layers", "Export Audio")
b.m("Giotto project files are saved as,", ".vgd", ".xcf", ".aup", ".wlmp")
b.m("A Giotto animation exported as a Flash movie has the extension,", ".swf", ".mp3", ".png", ".vgd")
b.m("In Giotto the border colour is chosen from the,", "Pen", "Brush", "Bucket", "Eraser")
b.m("In Giotto the fill colour is chosen from the,", "Brush", "Pen", "Lasso", "Player")
b.m("Animations are used in,", "advertising, games and cartoon films", "only printing", "only spreadsheets", "only e-mail")
b.group("Audio")
b.m("Files created from recorded sounds or voices are,", "audio content", "vector graphics", "animations", "databases")
b.m("Audacity is,", "free software to record and edit audio", "a video editor", "an image editor", "an animation tool")
b.m("Audacity runs on,", "Windows, Mac and Linux", "Windows only", "Mac only", "mobile phones only")
b.m("An Audacity project is saved as,", ".aup", ".mp3", ".xcf", ".wlmp")
b.m("Saving an Audacity project in MP3 or WAV format is called,", "exporting audio", "importing audio", "trimming", "merging")
b.m("Which is NOT an audio format that Audacity can export?", "PNG", "WAV", "MP3", "FLAC")
b.m("Removing unwanted parts of a recording in Audacity is done with,", "Trim Audio", "Record", "Merge", "Pan and Zoom")
b.m("Audacity can change a recording's,", "speed and pitch", "resolution", "colour model", "frame rate")
b.m("Details such as title and year are added in Audacity's,", "Edit Metadata dialogue", "Trim tool", "Record button", "Timeline")
b.group("Video")
b.m("A video made from a series of visuals is a,", "video clip", "still graphic", "audio file", "layer")
b.m("Windows Movie Maker is produced by,", "Microsoft", "Adobe", "Google", "Apple")
b.m("In Movie Maker, the area used to view the video before saving is the,", "preview/player pane", "timeline", "editing panel", "credits")
b.m("The effect showing how one image frame changes to the next is a,", "transition", "caption", "title", "credit")
b.m("Introducing the director, artists and music at the end of a video is done with,", "credits", "captions", "transitions", "pan and zoom")
b.m("Text added to each image frame in Movie Maker is a,", "caption", "transition", "credit", "duration")
b.m("Background music is added in Movie Maker using,", "Add music", "Add title", "Credits", "Pan and Zoom")
b.m("A Windows Movie Maker project is saved as,", ".wlmp", ".aup", ".vgd", ".xcf")
b.m("To produce a video that can be watched on a phone or uploaded to YouTube, use,", "Save Movie", "Save Project only", "Trim", "Export Audio")
b.m("The display time of each image in Movie Maker is set with,", "Duration", "Credits", "Caption", "Pan")

spec = {
 "book": "Grade 11 ICT",
 "chapter": "Lesson 4: Multimedia",
 "strands": "ICT",
 "subtitle": "Chapter Question Paper &nbsp;&bull;&nbsp; MCQ &bull; One-Word &bull; Structured Questions",
 "note": "Covers 4.1–4.4: digital graphics (pixel, bits per pixel, resolution, colour models, compression, raster and vector); GIMP; 2D animation with key and tween frames in Vectorian Giotto; audio with Audacity; video with Windows Movie Maker.",
 "exp_title": "STRUCTURED QUESTIONS & CALCULATIONS",
 "exp_title_short": "Structured Questions",
 "exp_instr": "Answer each question; show working for calculations.",
 "mcqs": b.items,
 "oneword": [
  {"group":"Graphics","q":"Smallest coloured dot in a digital graphic.","a":"Pixel"},
  {"q":"Colours with 3 bits per pixel.","a":"8"},
  {"q":"Bits per pixel for 256 colours.","a":"8"},
  {"q":"Colour model for printing.","a":"CMYK"},
  {"q":"Colour model for screens.","a":"RGB"},
  {"q":"HTML notation for black.","a":"000000"},
  {"q":"Compression that loses some quality.","a":"Lossy"},
  {"q":"Graphic type that keeps quality when resized.","a":"Vector"},
  {"group":"Software","q":"Free open source raster image editor.","a":"GIMP"},
  {"q":"GIMP's own file format.","a":".xcf"},
  {"q":"Setting that controls layer transparency.","a":"Opacity"},
  {"group":"Animation","q":"Frames created by the software between key frames.","a":"Tween frames"},
  {"q":"Frames per second for smooth motion.","a":"24"},
  {"q":"Free animation tool used in the lesson.","a":"Vectorian Giotto"},
  {"q":"Flash movie file extension.","a":".swf"},
  {"group":"Audio and video","q":"Free audio recording and editing software.","a":"Audacity"},
  {"q":"Audacity project file extension.","a":".aup"},
  {"q":"Effect between two frames in a video.","a":"Transition"},
  {"q":"Names of artists shown at the end of a video.","a":"Credits"},
  {"q":"Movie Maker project file extension.","a":".wlmp"},
 ],
 "experiments": [
  {"group":"Calculations","q":"How many colours can be shown with (a) 5 bits per pixel (b) 24 bits per pixel?","a":"(a) 2^{5} = 32 colours. (b) 2^{24} = 16 777 216 colours (about 16 million)."},
  {"q":"How many bits per pixel are needed for 128 colours? Show working.","a":"2^{7} = 128, so 7 bits per pixel."},
  {"q":"An image is 800 × 600 pixels with 24 bits per pixel. Find (a) the number of pixels (b) the uncompressed size in bytes.","a":"(a) 800 × 600 = 480 000 pixels. (b) 480 000 × 24 = 11 520 000 bits ÷ 8 = 1 440 000 bytes (about 1.37 MB)."},
  {"q":"Convert RGB(255, 165, 0) to hexadecimal notation.","a":"255 = FF, 165 = A5, 0 = 00, so FFA500 (orange)."},
  {"group":"Concepts","q":"Compare raster and vector graphics under how they are made, quality when resized and one software each.","a":"Raster: made of pixels, loses quality when enlarged, e.g. GIMP/Photoshop. Vector: made of lines and curves stored as data, no quality loss, e.g. Adobe Illustrator/CorelDRAW."},
  {"q":"Compare lossy and lossless compression with an example format each.","a":"Lossy: smaller file but some quality lost, e.g. JPEG. Lossless: original quality kept, e.g. PNG or GIF."},
  {"q":"State when RGB and when CMYK should be used.","a":"RGB for screens and TV that use coloured light; CMYK for printing on paper with coloured inks."},
  {"group":"Software","q":"Explain why layers are used in GIMP and name two layer features.","a":"Layers keep each picture or text separate so changes do not affect others. Features: eye icon (show/hide), opacity, alpha channel, Merge Visible Layers."},
  {"q":"Explain key frames and tween frames with the 24 fps example.","a":"Key frames are set by the user at important points (start and end). The software creates the tween frames in between; with 2 key frames in 24 frames, 22 are tween frames."},
  {"q":"List the steps to make a video clip in Windows Movie Maker.","a":"Add videos and photos; apply transitions; set duration and pan and zoom; add a title, captions and credits; add music; preview; save the project (.wlmp) and Save Movie."},
 ],
 "diagrams": [],
}

if __name__ == "__main__":
    out = sys.argv[1]
    ans = sys.argv[2] if len(sys.argv) > 2 else out[:-4] + " - ANSWERS.pdf"
    build(spec, out, ans)
