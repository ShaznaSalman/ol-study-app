# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'images', 'ICT', 'G10', 'ch01') + '/'

meta = {"book": "Grade 10 ICT",
        "chapter": "Chapter 1: Information and Communication Technology",
        "strands": "ICT"}

intro = ("**Data** are raw facts; **information** is processed, meaningful data used to make decisions. "
         "**ICT** uses technology to process and share information.")

sections = [
 {"heading":"1. Data & Information","points":[
   "**[[Data]]** = numbers, words, images or symbols with **no meaning alone** (e.g. marks 78, 90).",
   "**[[Information]]** = **processed** data that is meaningful (e.g. total, average, rank) \u2014 used for **decisions**.",
   "Example: a National Identity Card number gives a person's **age and gender**.",
 ]},
 {"heading":"2. Information Systems","points":[
   "A **[[system]]** is a set of components working together for a task.",
   "Flow: **Input (data) \u2192 Process \u2192 Output (information)**, with **storage** supporting it.",
   "The **computer** is an information system. Examples: ATM, fingerprint reader, QR code.",
 ],
 "images":[(FIG+"ic1_system.png","An information system")]},
 {"heading":"3. Quality of Information","points":[
   "Good information has five qualities: **[[Relevancy]]**, **Completeness**, **Accuracy**, **Timeliness** and **Cost effectiveness**.",
   "Codes to identify things: **QR code** (phone \u2192 website), **barcode** (shop cashier), **ISBN** (books).",
 ]},
 {"heading":"4. What is ICT?","points":[
   "**Communication** = exchanging information between people or systems.",
   "**[[ICT]]** = using technology to **convert data into information** and **exchange** it.",
 ]},
 {"heading":"5. Applications of ICT","points":[
   "**e-Government** (gov serves citizens), **Education** (LMS, WBT, distance learning).",
   "**Health** (CAT, MRI, ECG, EEG for diagnosis), **Agriculture** (greenhouse, farm robots, RFID).",
   "**Business** (robots, video conferencing, e-banking, online shopping), **Transport** (traffic lights, CCTV), **Entertainment** (music, movies, social media).",
 ]},
 {"heading":"6. Demerits of ICT","points":[
   "**Addiction** to games/internet \u2192 sore eyes, back pain, poor studies.",
   "**Computer viruses**, harmful websites, copyright violation, **obesity** and isolation.",
   "So ICT must be used **responsibly**.",
 ]},
 {"heading":"7. Evolution of the Computer","points":[
   "**Abacus** (\u22485000 yrs) \u2192 **Pascal's** adding machine (1642) \u2192 **Leibnitz** (\u00d7, \u00f7) \u2192 **Babbage's** Analytical Engine (**father of computing**) \u2192 **Ada Lovelace** (first programmer) \u2192 **MARK 1** (Aiken, 1944).",
   "Generations: **1st vacuum tubes \u2192 2nd transistors \u2192 3rd ICs (OS born) \u2192 4th microprocessor (PC, GUI) \u2192 5th internet & AI**.",
 ],
 "images":[(FIG+"ic1_generations.png","Computer generations")]},
]

if __name__ == "__main__":
    out = sys.argv[1]
    build_notes_twocol(meta, intro, sections, out)
