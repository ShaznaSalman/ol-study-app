# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol

FIG = "C:/Users/SHAZNA~1/AppData/Local/Temp/claude/f224e0d10885f10a/761221c2-a5cf-4409-a976-2fa326c38f3c/figs2/"

meta = {"book": "Grade 10 Science \u2014 Part I",
        "chapter": "Chapter 2: Motion in a Straight Line",
        "strands": "Physics"}

intro = ("Motion is described using **distance, displacement, speed, velocity** and "
         "**acceleration**. Scalars have magnitude only; vectors have magnitude **and** direction. "
         "Graphs let us read velocity, acceleration and displacement directly.")

sections = [
 {"heading":"1. Distance & Displacement","points":[
   "**Distance** = length of the actual path; depends on the path taken; a **scalar**.",
   "**Displacement** = change of position in a particular direction; a **vector**.",
   "Magnitude of displacement = [[shortest straight-line distance]] between start and end.",
   "Same-direction displacements **add**; opposite-direction ones **subtract**.",
 ]},
 {"heading":"Pictures to Remember","points":[
   "**Distance = the journey** (the whole wavy road you walk). **Displacement = the shortcut** (straight arrow, start → finish, with a direction).",
   "**40 m East + 30 m North → 50 m** straight-line displacement — the famous **3-4-5 triangle** (√(40²+30²) = 50).",
   "Go **60 m forward then 40 m back**: you walked 100 m (distance) but end **20 m** from the start (displacement).",
 ],
 "images":[
   (FIG+"d_dist_disp.png","Distance (red path) vs displacement (blue arrow)"),
   (FIG+"d_triangle.png","40 m E + 30 m N = 50 m displacement"),
   (FIG+"d_fwdback.png","60 m forward, 40 m back → 20 m net"),
 ]},
 {"heading":"2. Scalars & Vectors","points":[
   "**Scalar** = magnitude only. e.g. [[speed, mass, time, distance]].",
   "**Vector** = magnitude + direction. e.g. [[displacement, velocity, acceleration, weight]].",
 ]},
 {"heading":"3. Speed & Velocity","points":[
   "**Speed** = distance / time (scalar); unit **m s^{-1}**.",
   "**Velocity** = displacement / time (vector).",
   "**Average speed** = total distance / total time.",
   "At constant velocity: [[displacement = velocity × time]].",
   "A speedometer shows the **instantaneous** speed.",
 ]},
 {"heading":"4. Acceleration","points":[
   "**Acceleration** = change of velocity / time; unit **m s^{-2}**; a vector.",
   "**Positive** acceleration → velocity increasing; **negative** → decreasing.",
   "A negative acceleration is a [[deceleration (retardation)]].",
   "Uniform acceleration: [[displacement = mean velocity × time]], mean velocity = (u + v)/2.",
 ]},
 {"heading":"5. Displacement–Time Graphs","points":[
   "Gradient (slope) = [[velocity]].",
   "Straight line → **uniform velocity**; curve → non-uniform velocity.",
   "Horizontal line (zero gradient) → body is **at rest**.",
 ]},
 {"heading":"6. Velocity–Time Graphs","points":[
   "Gradient (slope) = [[acceleration]].",
   "Area under the line = [[displacement]].",
   "Sloping straight line → **uniform acceleration**; line parallel to time axis → **constant velocity**.",
   "Triangle area = ½ × base × height; rectangle area = length × breadth.",
 ]},
 {"heading":"7. Gravitational Acceleration","points":[
   "Caused by the earth's gravity; symbol **g** ≈ [[9.8 m s^{-2}]] at sea level.",
   "A free-falling body gains **9.8 m s^{-1}** of velocity every second.",
   "For a body moving **upwards**, g is taken as **−9.8 m s^{-2}**.",
   "At maximum height of an upward throw, the velocity is [[zero]].",
 ]},
 {"heading":"Motion Graphs at a Glance","points":[
   "**d–t** straight line → uniform velocity (slope = velocity).",
   "**v–t** sloping line → uniform acceleration (slope = acceleration; area = displacement).",
 ],
 "images":[
   (FIG+"g_dt_uniform.png","d–t: slope = velocity (3 m/s)"),
   (FIG+"g_vt_accel.png","v–t: slope = acceleration"),
   (FIG+"g_vt_const.png","v–t: area = displacement"),
   (FIG+"g_vt_triangle.png","v–t: area of triangle = s"),
 ]},
 {"heading":"All Equations","equations":[
   {"lhs":"speed","num":"distance","den":"time"},
   {"lhs":"average speed","num":"total distance","den":"total time"},
   {"lhs":"velocity","num":"displacement","den":"time"},
   {"lhs":"acceleration","num":"v − u","den":"time","trail":"(u = initial, v = final)"},
   {"lhs":"mean velocity","num":"u + v","den":"2"},
   {"lhs":"displacement","rhs":"velocity × time","trail":"(constant velocity)"},
   {"lhs":"displacement","rhs":"mean velocity × time","trail":"(uniform acceleration)"},
   {"lhs":"velocity","rhs":"gradient of the s–t graph"},
   {"lhs":"acceleration","rhs":"gradient of the v–t graph"},
   {"lhs":"displacement","rhs":"area under the v–t graph"},
   {"lhs":"area of triangle","num":"1","den":"2","trail":"× base × height"},
   {"lhs":"g","rhs":"9.8 m s^{-2} down,  −9.8 m s^{-2} up"},
 ]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
