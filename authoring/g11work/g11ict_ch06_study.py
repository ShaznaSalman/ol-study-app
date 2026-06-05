# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11ict6') + '/'
meta = {"book": "Grade 11 ICT", "chapter": "Lesson 6: Information and Communication Technology and Society", "strands": "ICT"}
intro = ("ICT makes life comfortable and entertaining, but it also brings **legal**, **ethical**, **physical and logical**, **health**, **environmental** and **social** issues that we must manage responsibly.")
sections = [
 {"heading": "1. ICT in Entertainment", "points": [
   "**3D films** (viewed with 3D glasses), **holographic image processing** (scene shown elsewhere), **cartoon films**, **digital audio** (recording, mixing), **home theatre**, **digital games** (2D/3D) and **simulation games** (training, e.g. driving, flying).",
 ]},
 {"heading": "2. Legal Issues", "points": [
   "**Data theft**: stealing personally identifiable information (PII), e.g. taking a flash drive with names and photos.",
   "**Unauthorised access**: entering a system with stolen user names and passwords.",
   "**[[Intellectual property]]**: creations of the mind belong to the first creator; protected by a **patent** issued by the State.",
   "**Computer fraud**: dishonest acts causing loss, e.g. entering false data. **Identity theft**: using another's NIC or card number for gain.",
 ]},
 {"heading": "3. Ethical Issues", "points": [
   "**[[Plagiarism]]**: presenting another's work as your own.",
   "Use information correctly by **citing** (name the owner), **quoting** (\"…\") and **referencing** (list of sources at the end).",
 ]},
 {"heading": "4. Physical and Logical Security", "points": [
   "**UPS** (battery power during power cuts), **surge protector** (controls voltage above 230 V), **locked doors**, **CCTV**, clean dust-free environment.",
   "**Hardware firewall** (in routers) and **software firewall** filter network traffic; strong **passwords** (letters, numbers, symbols); **backups** kept in another place.",
 ]},
 {"heading": "5. Malware", "points": [
   "**Virus**: attaches to programs; spreads via USB, networks, e-mail. **Worm**: spreads by itself. **Trojan horse**: looks harmless, lets in other malware, does not spread.",
   "**Adware**: unwanted adverts. **Bots**: work on their own, collect data. **Hijacker**: redirects the browser. **[[Phishing]]**: fake e-mail links to steal bank details. **Spam**: unwanted e-mail.",
   "Protect: install and **update antivirus**, scan USBs, authorised software, user (not admin) account, secure websites, don't click suspicious links. **Prevention is better than cure.**",
   "**Cyber security** agencies: ICTA, **Sri Lanka CERT** (cert.gov.lk), TechCERT; ISMS certification.",
 ],
  "images": [(FIG + "ict6_malware.png", "Common malware")]},
 {"heading": "6. Health and Ergonomics", "points": [
   "**[[Ergonomics]]** (ergon = work, nomos = law): fit the job to the worker.",
   "Problems: **musculoskeletal** pain, **RSI** (shoulder to fingers), **CTS** carpal tunnel (wrist pressure, finger numbness), **CVS** computer vision syndrome (dry, red eyes, blur), headache, stress.",
   "Prevent: correct **posture**, screen at eye level 18–28 inches away, back straight, feet flat, mouse near, regular **breaks**, blink often.",
 ],
  "images": [(FIG + "ict6_posture.png", "Correct posture at a computer")]},
 {"heading": "7. E-waste", "points": [
   "Discarded electronic goods. Contain **lead, mercury** (CFL bulbs), cadmium, arsenic, beryllium, chromium, dioxins; harm nerves, kidneys, DNA.",
   "Dispose properly: **reduce**, **reuse** (sell or donate), **recycle** (e.g. through ewaste.lk, CEA).",
 ]},
 {"heading": "8. Social Issues", "points": [
   "**[[Digital divide]]**: inequality in access to and use of ICT due to education, skills, income, industrial development, urban vs rural.",
   "**Digital bridge**: digital literacy, **Nenasala** and Vidatha centres, cheap computers, low-cost Internet, support from intermediaries.",
   "**De-skilling**: machines replace skilled workers. New jobs: software engineer, systems analyst, network administrator, web developer, security specialist.",
   "Social media: blogs, forums. **Cyber crime**: posting others' photos without permission, harassment, false information, hacking accounts. Be careful with friends, links and personal data.",
 ]},
]
if __name__ == "__main__":
    build_notes_twocol(meta, intro, sections, sys.argv[1])
