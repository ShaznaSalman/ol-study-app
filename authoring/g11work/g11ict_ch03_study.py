# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11ict3') + '/'
meta = {"book": "Grade 11 ICT", "chapter": "Lesson 3: The Internet and E-mail", "strands": "ICT"}
intro = ("The **[[Internet]]** is a worldwide collection of computer networks (the **information super highway**) that makes the world a **global village**. It has no single owner; the **Internet Society** looks after its principles and protocols.")
sections = [
 {"heading": "1. URL and Domain Names", "points": [
   "**[[URL]]** (Uniform Resource Locator) uniquely identifies a resource on the web.",
   "The **domain name** identifies a website. The right-most part is the **top level domain** (lk, com, org).",
   "Field domains: **gov** government, **edu/ac** education, **com** commercial, **org** organisation, **net** network. Country: **lk** Sri Lanka, **in** India, **uk**, **au**.",
 ],
  "images": [(FIG + "ict3_url.png", "Parts of a URL")]},
 {"heading": "2. IP Addresses and DNS", "points": [
   "An **[[IP address]]** uniquely identifies a computer: four numbers 0–255 separated by dots (**dotted decimal notation**), e.g. 209.191.122.70.",
   "IP addresses are given by the **ISP** (Internet Service Provider), a company that provides Internet access for a fee.",
   "The **DNS** (Domain Name System) server converts a domain name into an IP address.",
 ],
  "images": [(FIG + "ict3_dns.png", "How DNS finds a website")]},
 {"heading": "3. Protocols", "points": [
   "A **protocol** is a set of rules for communication on a network; the Internet is controlled by protocols.",
   "**HTTP**: HTML (web page) exchange. **FTP**: file exchange. **TCP/IP**: controls the exchange of IP addresses. **SMTP**: e-mail exchange. **ICMP**: error and control messages.",
 ]},
 {"heading": "4. Client–Server Model", "points": [
   "The Internet is a **WAN** using the **client–server** model. A **server** provides resources; a **client** requests them.",
   "**Downloading**: server → client. **Uploading**: client → server.",
   "Servers: **web server** (web pages), **mail server** (e-mail), **DNS server** (names to IPs).",
 ]},
 {"heading": "5. Internet Services", "points": [
   "**WWW**: collection of linked web pages; **Tim Berners-Lee** is its father. Viewed with a **web browser** (Chrome, Firefox, Edge).",
   "A **website** is a set of web pages; the first page is the **home page**; **hyperlinks** move between pages.",
   "**FTP** for large files; **remote access** to control a computer from afar (can be misused by hackers); **file sharing**; **streaming** media.",
   "**Search engines** (Google, Bing, Yahoo) find pages using **keywords**.",
 ]},
 {"heading": "6. E-mail", "points": [
   "Cheapest and fastest communication. Address = **user name @ domain name** (exams@doenets.lk).",
   "**To**: main receiver. **Cc**: copies, visible to all. **Bcc**: hidden copies; To and Cc cannot see Bcc receivers.",
   "**Subject**: title. **Attachment**: paper-clip icon for files.",
   "Folders: **Inbox** (received), **Sent**, **Drafts** (unsent), **Trash** (deleted), **Spam/Junk** (unwanted).",
 ]},
 {"heading": "7. Other Communication", "points": [
   "**Instant messaging** (chat), **video conferencing** (camera, microphone, speakers, software, Internet), **social networks** (share photos and news; can cause social issues).",
 ]},
 {"heading": "8. Cloud Computing", "points": [
   "Using **remote servers** on the Internet to store, manage and process data.",
   "**IaaS**: virtual servers, storage, firewalls. **PaaS**: platform to develop software (OS, language, database). **SaaS**: software used through a browser without installing.",
   "Advantages: lower cost, access anywhere. Disadvantages: needs a constant, fast Internet connection; data security concerns.",
 ]},
]
if __name__ == "__main__":
    build_notes_twocol(meta, intro, sections, sys.argv[1])
