# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = "C:/Users/Shazna Salman/OneDrive/Desktop/OL classes/ol-app/authoring/g11work/figs/figs_g11c4/"
meta = {"book": "Grade 11 Science \u2014 Part I", "chapter": "Chapter 4: Mechanical Waves", "strands": "Physics"}
intro = ("A **wave** is a disturbance that carries **energy** from place to place without carrying the medium with it. "
         "**[[Mechanical waves]]** need a material medium; **electromagnetic waves** do not.")
sections = [
 {"heading": "1. Transverse and Longitudinal Waves", "points": [
   "**[[Transverse]]** \u2014 particles move **perpendicular** to the wave (water waves, waves on a string). Highest points = **crests**, lowest = **troughs**.",
   "**[[Longitudinal]]** \u2014 particles move **parallel** to the wave, forming **compressions** and **rarefactions** (sound in air, a slinky pushed and pulled).",
   "Transverse mechanical waves travel along surfaces and strings; longitudinal waves travel through solids, liquids and gases.",
 ]},
 {"heading": "2. Quantities of a Wave", "points": [
   "**Amplitude** \u2014 maximum displacement from the central position.",
   "**[[Wavelength]] (\u03bb)** \u2014 distance between two consecutive crests (or compressions).",
   "**Period (T)** \u2014 time for one oscillation; **frequency (f)** \u2014 oscillations per second, unit **hertz (Hz)**.",
   "Example: f = 50 Hz, \u03bb = 2 m gives v = 100 m s^{-1}.",
 ],
  "equations": [{"lhs": "f", "num": "1", "den": "T"}, {"lhs": "v", "rhs": "f \u00d7 \u03bb", "trail": "(m s^{-1} = Hz \u00d7 m)"}],
  "images": [(FIG + "g11c4_wave.png", "Amplitude, wavelength, crest and trough")]},
 {"heading": "3. Electromagnetic Waves", "points": [
   "Electric and magnetic fields oscillate **perpendicular** to each other and to the direction of travel, so they are **transverse**.",
   "Need **no medium**; speed in a vacuum **c = 3 \u00d7 10^{8} m s^{-1}** (slower in materials); not affected by electric or magnetic fields.",
   "c = f\u03bb; e.g. f = 3 \u00d7 10^{6} Hz gives \u03bb = 100 m.",
 ],
  "images": [(FIG + "g11c4_spectrum.png", "The electromagnetic spectrum")]},
 {"heading": "4. Uses of the Spectrum", "points": [
   "**Gamma** \u2014 from radioactive elements; kill cancer cells, sterilise instruments.",
   "**X-rays** \u2014 electrons hit a metal target; bone images, baggage checks; overexposure causes cancer.",
   "**Ultraviolet** \u2014 vitamin D, kills germs, checks currency notes; causes skin cancer and cataract.",
   "**Visible** \u2014 400 to 690 nm; violet (highest f) to red (lowest f).",
   "**Infrared** \u2014 heat rays; remote controls, heat photographs, physiotherapy.",
   "**Microwaves** \u2014 RADAR, mobile phones, ovens (absorbed by water and fat; made by a **magnetron**).",
   "**Radio** \u2014 longest \u03bb; long-distance communication through antennas.",
 ]},
 {"heading": "5. Sound", "points": [
   "Produced by **vibrations**; travels as **longitudinal** waves; air molecules only vibrate about a mean position.",
   "Needs a medium \u2014 a ringing bell in an evacuated **bell jar** becomes silent.",
   "Speed: air **330 m s^{-1}** at 0 \u00b0C (350 at 30 \u00b0C), water **1400 m s^{-1}**, steel **5000 m s^{-1}**.",
   "Lightning is seen before thunder is heard because light is much faster.",
 ]},
 {"heading": "6. Characteristics of Sound", "points": [
   "**[[Pitch]]** depends on **frequency** (middle C 256 Hz, higher C 512 Hz).",
   "**[[Loudness]]** depends on **amplitude** (energy carried).",
   "**[[Quality]]** depends on the **wave form**; it lets us tell a piano from a violin playing the same note.",
   "Wave forms are seen on a **cathode ray oscilloscope**.",
 ]},
 {"heading": "7. Hearing Range and Ultrasound", "points": [
   "Human hearing **20 Hz to 20 000 Hz**; below = **infrasound** (elephants), above = **ultrasound** (bats, dolphins; dogs up to 40 000 Hz).",
   "**SONAR** finds the depth of the sea from the echo time.",
   "Ultrasound scanning (fetus, heart), **lithotripsy** (bladder stones), crack detection in aircraft parts, welding metals, aids for the blind.",
 ],
  "equations": [{"lhs": "depth", "num": "speed \u00d7 echo time", "den": "2"}]},
 {"heading": "8. Musical Instruments", "points": [
   "Musical sounds have **regular, repeating** wave forms; noise is irregular.",
   "**String** (violin, sitar, guitar): pitch depends on **length, tension and mass per unit length**.",
   "**Percussion** (thabla, rabana, xylophone): pitch depends on **area and tension** of the membrane or plate.",
   "**Wind** (flute, trumpet): pitch depends on the **length of the air column**.",
 ]},
]
if __name__ == "__main__":
    build_notes_twocol(meta, intro, sections, sys.argv[1])
