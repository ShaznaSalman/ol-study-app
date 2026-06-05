# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_practical import build_practical

meta = {"book": "Grade 11 ICT", "chapter": "Lesson 6: ICT and Society"}

intro = ("These are scenario exercises. For each case, name the issue and give the correct action. "
         "This is how Lesson 6 is usually tested in the O/L paper.")

sections = [
 {"heading": "1. Name the Issue",
  "method": ["Legal: data theft, unauthorised access, IP violation, fraud, identity theft. Ethical: plagiarism."],
  "worked": [("Kasun copies a whole essay from a website and submits it as his own.",
              ["He presents another person's work as his", "This is unethical"], "Plagiarism (ethical issue)")],
  "practice": [("Someone uses a stolen NIC number to open a bank account.", "Identity theft (legal issue)"),
               ("A worker logs in with a colleague's password to read salary files.", "Unauthorised access"),
               ("A company sells copies of another company's software as its own.", "Intellectual property violation (piracy)"),
               ("An employee enters false data to receive extra pay.", "Computer fraud"),
               ("A pen drive with students' names and photos is taken without permission.", "Data theft")]},
 {"heading": "2. Choose the Protection",
  "worked": [("The school lab loses work whenever the power fails.",
              ["Power must continue long enough to save work", "A battery backup is needed"], "UPS (uninterruptible power supply)")],
  "practice": [("Lightning causes voltage spikes that damage computers.", "Surge protector"),
               ("Outsiders try to access the office network from the Internet.", "Firewall (hardware or software)"),
               ("A hard disk crash could destroy all the school's records.", "Regular backups kept in another place"),
               ("Equipment is stolen from the lab at night.", "Locked doors and CCTV"),
               ("Make 'kamal' a stronger password.", "e.g. K@ma1#2025 – mix of capitals, numbers and symbols")]},
 {"heading": "3. Identify the Malware",
  "worked": [("A free game is downloaded. It seems to work, but files start disappearing and other malware appears.",
              ["It looked harmless", "It let other malware in"], "Trojan horse")],
  "practice": [("A program copies itself across a network without any user action.", "Worm"),
               ("An e-mail 'from your bank' asks you to click a link and enter your PIN.", "Phishing"),
               ("Your browser keeps opening a shopping site you did not choose.", "Browser hijacker"),
               ("Advertisements keep popping up on the screen.", "Adware"),
               ("Your inbox fills with unknown advertising mail.", "Spam"),
               ("Give four ways to protect a computer from malware.", "Updated antivirus; scan USBs; install authorised software; avoid suspicious links and e-mails; use a firewall")]},
 {"heading": "4. Health and Ergonomics",
  "worked": [("Nimali feels numbness and pain in her fingers after typing for long hours.",
              ["Pressure on the wrist from poor keyboard position", "Affects nerves in the wrist"], "Carpal tunnel syndrome; keep wrists straight and take breaks")],
  "practice": [("Dry, red eyes and blurred vision after 7 hours at a screen.", "Computer vision syndrome; breaks, blinking, correct lighting"),
               ("Pain from the shoulder to the fingers that makes mouse use hard.", "Repetitive stress injury (RSI)"),
               ("List four features of correct posture.", "Screen at eye level, 18–28 inches away, back straight, feet flat, keyboard at elbow level"),
               ("What does ergonomics mean?", "Designing the job to fit the worker's comfort")]},
 {"heading": "5. E-waste and Society",
  "practice": [("A family has an old but working laptop. What should they do?", "Reuse: sell or donate it"),
               ("Why must CFL bulbs not be thrown into the garbage?", "They contain mercury, which is toxic"),
               ("Give three causes of the digital divide.", "Lack of education, poverty, rural areas, lack of skills, under-development"),
               ("Give two ways Sri Lanka builds a digital bridge.", "Nenasala centres; low-cost computers and Internet; digital literacy programmes"),
               ("Give two rules for safe use of social media.", "Don't share personal details; don't accept unknown friends; don't click suspicious links")]},
]

if __name__ == "__main__":
    build_practical(meta, intro, sections, sys.argv[1])
