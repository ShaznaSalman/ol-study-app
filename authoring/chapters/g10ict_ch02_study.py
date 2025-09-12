# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'images', 'ICT', 'G10', 'ch02') + '/'

meta = {"book": "Grade 10 ICT",
        "chapter": "Chapter 2: Fundamentals of a Computer System",
        "strands": "ICT"}

intro = ("A **computer** accepts data, processes it by instructions and gives output. This chapter covers its "
         "**types**, **hardware** (input, CPU, memory, output, ports) and **data communication & networks**.")

sections = [
 {"heading":"1. Computer & its Features","points":[
   "A **computer** accepts data, **processes** it by instructions and gives the desired **output**.",
   "Features: **[[Speed]]**, **Accuracy**, **Efficiency**, **Versatility**, **Storing & retrieving**.",
 ]},
 {"heading":"2. Classification of Computers","points":[
   "By **size**: **Super** (most powerful) \u2192 **Mainframe** \u2192 **Mini** \u2192 **Micro** (personal: laptop, phone).",
   "By **technology**: **Analog** (varying signals), **Digital** (everyday), **Hybrid** (both \u2014 e.g. ECG).",
 ]},
 {"heading":"3. The Computer System","points":[
   "Flow: **Input \u2192 Primary memory \u2192 CPU \u2192 Output**; permanent data \u2192 **secondary storage**.",
   "**CPU** = the 'brain': **ALU** (maths/logic), **Control Unit** (controls devices), **Registers** (temp store).",
   "Speed is measured in **hertz** (MHz, GHz).",
 ],
 "images":[(FIG+"ic2_system.png","Computer system block diagram")]},
 {"heading":"4. Input & Output Devices","points":[
   "**Input:** keyboard, mouse/touchpad, joystick, **light pen** (CAD), camera/webcam, **scanner, MICR** (cheques), **OMR** (marks), **OCR** (text), microphone.",
   "**Output \u2013 soft copy** (screen): **CRT, LCD, LED** monitors, projector.",
   "**Output \u2013 hard copy** (paper): **impact** (dot-matrix, line) and **non-impact** (**laser**, inkjet, thermal) printers, plotter; **speaker** = sound.",
 ]},
 {"heading":"5. Memory & Storage","points":[
   "**Primary:** **[[RAM]]** (volatile, read-write), **ROM** (non-volatile, holds **BIOS**), **cache** (fast, between CPU & RAM).",
   "**Secondary** (permanent): **magnetic** (hard disk, tape), **optical** (CD/DVD/Blu-ray), **solid-state** (USB, SD card).",
   "CD-ROM = read only; CD-R = write once; CD-RW = rewritable. Blu-ray holds the most (25\u2013128 GB).",
 ]},
 {"heading":"6. Ports","points":[
   "**Ports** connect devices to the computer: **USB** (versatile), **RJ-45** (network), **HDMI** (monitor/TV), **VGA** (monitor), PS/2, parallel (printer), audio, serial.",
 ]},
 {"heading":"7. Data Communication","points":[
   "Needs a **sender, medium, receiver**. Modes: **simplex** (one way), **half-duplex** (one way at a time), **full-duplex** (both at once).",
   "Media: **guided** (twisted pair, coaxial, **fibre optics \u2013 fastest**) and **unguided** (radio/Wi-Fi, microwave/satellite, infrared).",
 ]},
 {"heading":"8. Networks & Topologies","points":[
   "Devices: **NIC, switch/hub, router (gateway), modem (MOdulate\u2013DEModulate), firewall**.",
   "Types by area: **LAN** (building), **MAN** (city), **WAN** (the internet).",
   "**Topologies:** star (hub), bus (backbone), ring (circle), tree (star+bus), mesh (all linked).",
   "Benefits: share data/resources; Drawbacks: security/hackers, virus spread.",
 ],
 "images":[(FIG+"ic2_topologies.png","Network topologies")]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
