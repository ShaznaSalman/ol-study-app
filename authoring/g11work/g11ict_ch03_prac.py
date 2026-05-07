# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_practical import build_practical

meta = {"book": "Grade 11 ICT", "chapter": "Lesson 3: The Internet and E-mail"}

intro = ("Practise reading URLs, IP addresses and e-mail headers, then try the hands-on tasks with a browser "
         "and a free e-mail account under your teacher's guidance.")

sections = [
 {"heading": "1. Breaking Down a URL",
  "method": ["protocol :// web service . domain name / folders / file name. The last part of the domain is the top level domain."],
  "worked": [("Break down http://www.nie.lk/pages/syllabus.asp",
              ["Protocol: http", "Web service: www", "Domain name: nie.lk (top level domain: lk)",
               "Folder: pages", "File: syllabus.asp"], "As shown")],
  "practice": [("Name the protocol and top level domain in https://www.moe.gov.lk/index.html.", "https; lk"),
               ("What does 'gov' show in a domain name?", "A government organisation"),
               ("What does 'edu' or 'ac' show in a domain name?", "An educational institution"),
               ("In http://www.unicode.org/consortium/, what is the domain name?", "unicode.org"),
               ("Which country does the domain 'in' represent?", "India")]},
 {"heading": "2. IP Addresses",
  "method": ["Four numbers, each 0–255, separated by dots."],
  "worked": [("Is 192.168.300.4 a valid IP address?",
              ["Each part must be from 0 to 255", "300 is greater than 255"], "Not valid")],
  "practice": [("Is 10.0.0.255 valid?", "Yes"), ("Is 172.16.5 valid?", "No; it has only three numbers"),
               ("What is the largest value in one part of an IP address?", "255"),
               ("Who assigns IP addresses to home users?", "The Internet Service Provider (ISP)"),
               ("What converts www.example.lk into an IP address?", "The DNS server")]},
 {"heading": "3. Choosing the Protocol or Service",
  "worked": [("Upload a 2 GB video to a server.",
              ["E-mail attachments are too small", "FTP is designed for large file transfer"], "FTP")],
  "practice": [("Open a web page.", "HTTP"), ("Send an e-mail.", "SMTP"),
               ("Watch a live cricket match online.", "Streaming"), ("Fix a friend's computer from your home.", "Remote access"),
               ("Find websites about solar energy.", "A search engine")]},
 {"heading": "4. E-mail Fields",
  "method": ["To = main reader; Cc = copy, everyone sees it; Bcc = hidden copy."],
  "worked": [("Nimal sends results to his teacher (To), his father (Cc) and his sister (Bcc). Who can see the sister's address?",
              ["To and Cc receivers cannot see Bcc", "Only Nimal and the sister see it"], "Only the sender and the sister")],
  "practice": [("Which field gives the title of the e-mail?", "Subject"),
               ("Which icon is used to add a file?", "The paper clip (attachment)"),
               ("Where are e-mails that were written but not sent?", "Drafts"),
               ("Where do unwanted advertising e-mails go?", "Spam / Junk"),
               ("In kamal@gmail.com, what is the user name and domain?", "kamal; gmail.com")]},
 {"heading": "5. Cloud Services",
  "method": ["IaaS = infrastructure (servers, storage); PaaS = platform for developers; SaaS = ready software in a browser."],
  "worked": [("A student types an essay in an online word processor without installing it.",
              ["The software runs in the cloud", "Used through a browser"], "SaaS")],
  "practice": [("A company rents server space and a firewall from a cloud provider.", "IaaS"),
               ("A programmer writes and tests code online using the provider's OS and compiler.", "PaaS"),
               ("Give one disadvantage of cloud computing.", "Needs a constant, fast Internet connection")]},
 {"heading": "6. Hands-on Tasks",
  "practice": [("Search for 'Sri Lanka O/L ICT syllabus' and write the URL of the first official result.", "e.g. a page on nie.lk"),
               ("Send an e-mail with a picture attached to a friend, with your teacher in Cc.", "Teacher checks the received mail"),
               ("Create a folder in your e-mail account called 'School' and move two e-mails into it.", "Teacher checks the folder")]},
]

if __name__ == "__main__":
    build_practical(meta, intro, sections, sys.argv[1])
