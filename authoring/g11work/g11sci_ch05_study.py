# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/Shazna Salman/OneDrive/Desktop/OL classes/ol-app/authoring/g11work/figs/figs_g11c5/"
meta = {"book": "Grade 11 Science \u2014 Part I", "chapter": "Chapter 5: Geometrical Optics", "strands": "Physics"}
intro = ("We see **luminous** objects by their own light and **non-luminous** objects by reflected light. "
         "Light travels in straight lines and changes direction by **[[reflection]]** at mirrors and **[[refraction]]** at boundaries and lenses.")
sections = [
 {"heading": "1. Light and Plane Mirrors", "points": [
   "**Transparent** (glass), **translucent** (tissue paper), **opaque** (brick). Beams: parallel, convergent, divergent.",
   "Laws of reflection: incident ray, reflected ray and **normal** lie in one plane; **angle i = angle r**.",
   "Plane mirror image: **virtual**, upright, same size, as far behind as the object is in front, **laterally inverted** (AMBULANCE).",
 ]},
 {"heading": "2. Spherical Mirrors", "points": [
   "**Concave** (curves inward, converging) and **convex** (curves outward, diverging).",
   "**Pole (P)**, **centre of curvature (C)**, **principal axis**, **focus (F)** midway between P and C.",
   "Rays parallel to the axis \u2192 through F (concave) or appear to come from F (convex). Through F \u2192 parallel. Through C \u2192 back along the same path.",
   "Uses: concave \u2014 dentist's and shaving mirrors; convex \u2014 vehicle rear-view and shop security mirrors.",
 ],
  "equations": [{"lhs": "radius of curvature r", "rhs": "2f"}]},
 {"heading": "3. Images by a Concave Mirror", "points": [
   "Inside F: **virtual, upright, enlarged** (shaving mirror).",
   "At F: image at **infinity**.",
   "Between F and C: **real, inverted, enlarged**, beyond C.",
   "At C: **real, inverted, same size**, at C.",
   "Beyond C: **real, inverted, smaller**, between F and C. Very far: tiny, at F.",
   "A **convex mirror** always gives a **virtual, upright, diminished** image.",
 ],
  "images": [(FIG + "g11c5_mirror.png", "Ray diagram: object between F and C")]},
 {"heading": "4. Refraction", "points": [
   "**[[Refraction]]** is bending of light between media because its **speed changes** (air 300 000, water 225 000, glass 197 000, diamond 124 000 km/s).",
   "Rarer \u2192 denser: bends **towards** the normal; denser \u2192 rarer: bends **away**. Along the normal: no bending.",
   "Glass block: emergent ray is **parallel** to the incident ray. Objects in water appear **raised** (apparent depth < real depth).",
   "Laws: rays and normal in one plane; **Snell's law** sin i / sin r = constant = **refractive index** (glass 1.5, water 1.33; no unit).",
 ],
  "equations": [{"lhs": "n", "num": "sin i", "den": "sin r"}],
  "images": [(FIG + "g11c5_block.png", "Refraction through a glass block")]},
 {"heading": "5. Total Internal Reflection", "points": [
   "Only from **denser to rarer**. At the **[[critical angle]]** the refracted ray grazes the surface (r = 90\u00b0).",
   "Angle of incidence > critical angle \u2192 all light reflects back into the denser medium.",
   "Critical angles: water 49\u00b0, glass about 42\u00b0, diamond 24\u00b0.",
   "Uses: **optical fibres** (telephone, Internet, **endoscope**, decorations) and **45\u00b0-90\u00b0-45\u00b0 prisms** in binoculars, cameras, telescopes.",
 ]},
 {"heading": "6. Lenses", "points": [
   "**Convex** (bi-convex, plano-convex) converge light; **concave** (bi-concave, plano-concave) diverge light.",
   "Ray through the **optical centre** goes straight; parallel ray \u2192 through F (convex) or as if from F (concave); ray through F \u2192 parallel.",
   "Focal length found by focusing a distant scene (or the sun) on a screen.",
 ]},
 {"heading": "7. Images by a Convex Lens", "points": [
   "Inside F: **virtual, upright, magnified** \u2014 hand lens / simple microscope.",
   "At F: image at infinity. Between F and 2F: **real, inverted, magnified**, beyond 2F (projector).",
   "At 2F: real, inverted, **same size** at 2F. Beyond 2F: **real, inverted, smaller** between F and 2F (camera, eye).",
   "A **concave lens** always gives a **virtual, upright, diminished** image.",
   "**Reversibility of light**: a reversed ray retraces its path. Compound microscope: **objective + eyepiece**.",
 ],
  "images": [(FIG + "g11c5_lens.png", "Ray diagram: object beyond 2F of a convex lens")]},
]
if __name__ == "__main__":
    build_notes_twocol(meta, intro, sections, sys.argv[1])
