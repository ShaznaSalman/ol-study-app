# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 11 Science — Part I", "chapter": "Chapter 4: Mechanical Waves", "strands": "Physics"}

activities = [
 {"title": "Activities 4.1 and 4.2 — Transverse Waves on a Slinky",
  "aim": "To produce a wave on a slinky and find how the particles move compared with the wave.",
  "materials": ["a slinky", "a few pieces of ribbon", "a smooth table"],
  "steps": ["Tie pieces of ribbon at several places on the slinky and lay it on the table, fixing the far end.",
            "Hold the free end and shake it quickly left and right in the plane of the table.",
            "Watch the wave travel and observe how each ribbon moves."],
  "observation": "A wave travels along the slinky to the fixed end; each ribbon moves only sideways, at right angles to the wave, and returns.",
  "conclusion": "The particles move perpendicular to the direction of the wave: a transverse wave. A medium is needed, so it is a mechanical wave.",
  "setup": "slinky"},
 {"title": "Activity 4.3 — Longitudinal Waves on a Slinky",
  "aim": "To produce compressions and rarefactions and identify a longitudinal wave.",
  "materials": ["a slinky", "a piece of ribbon"],
  "steps": ["Fix one end of the slinky and tie a ribbon on one coil.",
            "Push the free end forward and pull it back repeatedly along the length of the slinky.",
            "Observe the coils and the ribbon."],
  "observation": "Bunched-up coils (compressions) and spread-out coils (rarefactions) travel along the slinky; the ribbon moves back and forth along the slinky.",
  "conclusion": "The particles vibrate parallel to the direction of the wave: a longitudinal wave. Sound in air travels in the same way.",
  "setup": "slinky"},
 {"title": "Sound Needs a Medium — the Bell-Jar Experiment",
  "aim": "To show that sound cannot travel through a vacuum.",
  "materials": ["an electric bell", "a bell jar on a plate", "a vacuum pump", "a power supply and switch"],
  "steps": ["Place the bell in the bell jar and connect it to the supply outside.",
            "Switch on the bell and listen.",
            "Start the vacuum pump to remove the air from the jar, watching the bell's hammer."],
  "observation": "The hammer keeps striking but the sound becomes fainter and finally cannot be heard.",
  "conclusion": "Sound waves need a material medium; they cannot travel through a vacuum (the bell can still be seen, because light needs no medium).",
  "setup": "bell_jar"},
 {"title": "Activity 4.4 — Pitch and Frequency with a Hacksaw Blade",
  "aim": "To find how the length of a vibrating blade affects pitch.",
  "materials": ["a hacksaw blade", "two blocks of wood", "a clamp", "a ruler"],
  "steps": ["Clamp the blade between the blocks so that 10 cm sticks out.",
            "Pluck the free end and listen.",
            "Increase the free length in steps of 5 cm, plucking and listening each time."],
  "observation": "The sound becomes lower as the free length increases; the blade vibrates more slowly.",
  "conclusion": "A longer blade vibrates with a lower frequency, giving a lower pitch. Pitch depends on frequency.",
  "setup": "blade"},
 {"title": "Loudness, Pitch and Quality on an Oscilloscope",
  "aim": "To compare the wave forms of different sounds.",
  "materials": ["tuning forks of different frequencies", "rubber stopper", "microphone", "cathode ray oscilloscope", "a musical instrument"],
  "steps": ["Connect the microphone to the oscilloscope.",
            "Strike a tuning fork gently and then hard, and compare the traces.",
            "Use a higher-frequency fork and compare.",
            "Play the same note on an instrument and compare it with the tuning fork."],
  "observation": "Striking harder gives taller waves; a higher fork gives more waves on the screen; an instrument gives a different shape for the same note.",
  "conclusion": "Loudness depends on amplitude, pitch on frequency, and quality on the wave form.",
  "setup": "oscilloscope"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
