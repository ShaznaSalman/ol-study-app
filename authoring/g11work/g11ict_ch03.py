# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_paper import build
from mcqkit import Bank

b = Bank(2303)
b.group("The Internet")
b.m("The Internet is,", "a worldwide collection of computer networks", "a single large computer", "a web browser", "a search engine")
b.m("The Internet is often called the,", "information super highway", "local area network", "operating system", "data bus")
b.m("Because of the Internet the world is said to have become a,", "global village", "single country", "small LAN", "closed system")
b.m("The Internet is owned by,", "no single owner", "Google", "the United Nations", "the Sri Lankan government")
b.m("The non-profit organisation in charge of Internet principles and protocols is the,", "Internet Society", "World Health Organization", "ICTA", "IEEE")
b.m("When your computer connects to the Internet, it,", "becomes part of the Internet", "becomes a server only", "stops working offline", "becomes a DNS server")
b.m("The Internet is an example of a,", "WAN", "LAN", "PAN", "single PC")
b.group("URL and Domain Names")
b.m("URL stands for,", "Uniform Resource Locator", "Universal Read Link", "Uniform Remote Link", "Unique Resource Language")
b.m("A URL is used to,", "uniquely identify a resource on a website", "identify a computer's hardware", "send e-mail", "translate programs")
b.m("In http://www.edupub.gov.lk/e-books/english/ict.pdf, 'http' is the,", "protocol", "domain name", "file name", "folder")
b.m("In http://www.edupub.gov.lk/e-books/english/ict.pdf, 'ict.pdf' is the,", "file name", "protocol", "domain", "server")
b.m("In http://www.edupub.gov.lk/e-books/english/ict.pdf, 'edupub.gov.lk' is the,", "domain name", "protocol", "file name", "IP address")
b.m("In a domain name, 'gov' indicates,", "a government organisation", "a commercial company", "a university", "a network provider")
b.m("In a domain name, 'lk' indicates,", "Sri Lanka", "London", "Lanka Kingdom company", "a local network")
b.m("The right-most part of a domain name is the,", "top level domain", "user name", "protocol", "file name")
b.m("The domain 'com' is mainly used by,", "commercial organisations", "governments", "schools only", "countries")
b.m("The domain 'org' is mainly used by,", "organisations (often non-profit)", "governments", "commercial banks only", "countries")
b.m("A country top level domain for India is,", "in", "id", "ind", "ia")
b.m("Which is a country domain?", "au", "com", "edu", "net")
b.m("A domain name is used to,", "identify a website in a way people can remember", "identify a computer's MAC", "store e-mail", "encrypt data")
b.m("People prefer domain names to IP addresses because names are,", "easier to remember", "faster to type in binary", "more secure", "shorter in bits")
b.group("IP Addresses and DNS")
b.m("An IP address is used to,", "uniquely identify a computer on the Internet", "identify a website's owner", "write a URL", "name a file")
b.m("An IP address has how many numbers separated by dots?", "4", "3", "6", "8")
b.m("Each number of an IP address can be from,", "0 to 255", "0 to 100", "1 to 999", "0 to 9")
b.m("Writing an IP address as four numbers separated by dots is,", "dotted decimal notation", "binary notation", "hexadecimal code", "URL notation")
b.m("Which is a valid IP address?", "172.92.83.106", "256.10.4.1", "172.92.83", "10.300.2.1")
b.m("IP addresses for users are assigned by the,", "Internet Service Provider (ISP)", "web browser", "search engine", "printer")
b.m("A company that provides Internet access for a fee is an,", "ISP", "DNS", "FTP", "URL")
b.m("The system that converts a domain name into an IP address is the,", "DNS", "FTP", "HTTP", "SMTP")
b.m("DNS stands for,", "Domain Name System", "Data Network Server", "Digital Name Service", "Direct Network System")
b.m("When you type a URL, the request first goes to the,", "DNS server", "mail server", "printer", "FTP server")
b.group("Protocols")
b.m("A set of rules that controls communication on a network is a,", "protocol", "browser", "URL", "domain")
b.m("The protocol used to exchange HTML documents (web pages) is,", "HTTP", "FTP", "SMTP", "ICMP")
b.m("HTTP stands for,", "Hypertext Transfer Protocol", "High Text Transmission Program", "Hyperlink Transfer Process", "Home Text Transfer Protocol")
b.m("The protocol used to transfer large files is,", "FTP", "HTTP", "SMTP", "ICMP")
b.m("The protocol used for e-mail exchange is,", "SMTP", "FTP", "HTTP", "ICMP")
b.m("SMTP stands for,", "Simple Mail Transfer Protocol", "Secure Message Text Protocol", "Simple Media Transfer Program", "Standard Mail Text Protocol")
b.m("The protocol that informs and controls messages when errors occur is,", "ICMP", "FTP", "SMTP", "HTTP")
b.m("The protocol that controls the exchange of IP addresses is,", "TCP/IP", "SMTP", "ICMP", "FTP")
b.m("FTP operates on,", "TCP/IP", "SMTP", "ICMP only", "DNS only")
b.group("Client–Server Model")
b.m("The Internet is based on the,", "client–server model", "peer only model", "mainframe model", "ring model")
b.m("A computer that provides resources to other computers is a,", "server", "client", "router only", "modem")
b.m("A computer that requests resources from a server is a,", "client", "server", "DNS", "ISP")
b.m("Retrieving information from a server to a client is,", "downloading", "uploading", "streaming only", "browsing")
b.m("Sending information from a client to a server is,", "uploading", "downloading", "searching", "chatting")
b.m("A server that stores web pages and sends them to clients is a,", "web server", "mail server", "DNS server", "file client")
b.m("A server that stores e-mail is a,", "mail server", "web server", "DNS server", "print server")
b.m("A server that translates URLs into IP addresses is a,", "DNS server", "web server", "mail server", "FTP client")
b.group("Internet Services")
b.m("WWW stands for,", "World Wide Web", "World Web Window", "Wide World Web", "Web Wide World")
b.m("The father of the World Wide Web is,", "Tim Berners-Lee", "Bill Gates", "Charles Babbage", "Steve Jobs")
b.m("Software used to view web pages is a,", "web browser", "search engine", "web server", "compiler")
b.m("Which is a web browser?", "Mozilla Firefox", "Google search", "Microsoft Excel", "Windows Explorer only")
b.m("A website is a collection of,", "web pages", "IP addresses", "servers", "e-mails")
b.m("The main page of a website with basic information is the,", "home page", "end page", "error page", "draft")
b.m("Links that take you from one page to another are,", "hyperlinks", "protocols", "domains", "attachments")
b.m("To open a website you type its URL in the browser's,", "address bar", "status bar", "search engine only", "task bar")
b.m("Controlling a computer on the Internet from another location is,", "remote access", "streaming", "file sharing", "searching")
b.m("A danger of remote access is that,", "hackers may steal data without the owner's knowledge", "files become larger", "the Internet stops", "e-mail is deleted")
b.m("Watching a video as it is received, without waiting for the whole file, is,", "streaming", "uploading", "FTP", "remote access")
b.m("Thousands of users checking exam results on one website at the same time is an example of,", "file sharing", "remote access", "e-mail", "video conferencing")
b.m("A tool used to find information on the web using keywords is a,", "search engine", "web browser", "web server", "domain name")
b.m("Which is a search engine?", "Google", "Firefox", "Excel", "Facebook")
b.m("Search results are shown as,", "a list of hyperlinks", "IP addresses only", "e-mails", "attachments")
b.group("E-mail")
b.m("The cheapest and fastest communication method in the world according to the lesson is,", "e-mail", "post", "fax", "telephone")
b.m("In exams@doenets.lk, 'exams' is the,", "user name", "domain name", "protocol", "server")
b.m("In exams@doenets.lk, 'doenets.lk' is the,", "domain name", "user name", "password", "folder")
b.m("The symbol that separates the user name and domain in an e-mail address is,", "@", "#", "/", ".")
b.m("To send an e-mail,", "both sender and receiver must have e-mail accounts", "only the sender needs an account", "only the receiver needs an account", "no account is needed")
b.m("To open an e-mail account you must enter,", "the user name and password", "the IP address", "the URL only", "the DNS")
b.m("The field for the main receiver of an e-mail is,", "To", "Cc", "Bcc", "Subject")
b.m("Cc stands for,", "carbon copy", "computer copy", "closed copy", "central copy")
b.m("Bcc stands for,", "blind carbon copy", "basic carbon copy", "back copy control", "bold carbon copy")
b.m("Receivers in To and Cc,", "cannot see the Bcc receivers", "can see the Bcc receivers", "cannot see each other", "do not receive the mail")
b.m("A Bcc receiver,", "can see the To and Cc addresses", "cannot see any address", "cannot read the mail", "must reply")
b.m("The title of an e-mail is typed in the,", "Subject", "To", "Bcc", "Attachment")
b.m("Files sent with an e-mail are,", "attachments", "subjects", "drafts", "spam")
b.m("The icon used to attach files is usually a,", "paper clip", "pencil", "trash can", "star")
b.m("The folder that stores received e-mails is the,", "Inbox", "Drafts", "Trash", "Sent")
b.m("The folder that stores e-mails composed but not yet sent is,", "Drafts", "Inbox", "Spam", "Trash")
b.m("The folder that stores deleted e-mails for a time is,", "Trash", "Drafts", "Inbox", "Sent")
b.m("Unwanted e-mails are stored in the,", "Spam/Junk folder", "Inbox", "Drafts", "Sent")
b.m("Very large files are better sent using,", "FTP or a file-sharing service", "e-mail attachments", "SMS", "Bcc")
b.group("Instant Messaging, Video Conferencing and Social Networks")
b.m("Exchanging short messages very fast over the Internet is,", "instant messaging (chat)", "FTP", "e-mail only", "remote access")
b.m("A conversation between people in different places using audio and video over a network is,", "video conferencing", "instant messaging", "file sharing", "searching")
b.m("Which is NOT needed for a video conference?", "a printer", "a web cam", "an Internet connection", "communication software")
b.m("Websites used to maintain social relationships over the Internet are,", "social networks", "search engines", "web servers", "protocols")
b.m("Which is a social network?", "Facebook", "Google search", "FTP", "DNS")
b.m("A possible problem of social networks is,", "social issues such as misuse of personal information", "faster Internet", "lower costs", "easier e-mail")
b.m("Sharing photos and daily activities with friends is done on,", "social networks", "DNS servers", "compilers", "FTP only")
b.group("Cloud Computing")
b.m("Using remote servers on the Internet to store, manage and process data is,", "cloud computing", "remote access", "streaming", "file transfer")
b.m("IaaS stands for,", "Infrastructure as a Service", "Internet as a Service", "Information as a System", "Interface as a Service")
b.m("PaaS stands for,", "Platform as a Service", "Program as a Software", "Protocol as a Service", "Process as a System")
b.m("SaaS stands for,", "Software as a Service", "Server as a System", "Storage as a Service", "Security as a Service")
b.m("Renting virtual servers, storage and a firewall from the cloud is,", "IaaS", "PaaS", "SaaS", "FTP")
b.m("Developing software online using the provider's operating system and compilers is,", "PaaS", "IaaS", "SaaS", "DNS")
b.m("Using a word processor in a web browser without installing it is,", "SaaS", "IaaS", "PaaS", "FTP")
b.m("An advantage of cloud computing is,", "lower software cost and instant updates", "needing no Internet", "working best on slow connections", "no need for servers anywhere")
b.m("A disadvantage of cloud computing is that it,", "needs a constant Internet connection", "is always free", "has no updates", "uses no servers")
b.m("Cloud computing does not work well with,", "low-speed Internet connections", "fast connections", "web browsers", "passwords")

b.m("To check exam results online you must know the website's,", "URL (web address)", "IP of your own PC", "e-mail password", "printer name")
b.m("An e-mail address must contain,", "a user name, @ and a domain name", "an IP address only", "http://", "a file name")
b.m("Which service lets two people chat by typing in real time?", "instant messaging", "FTP", "DNS", "SMTP")

spec = {
 "book": "Grade 11 ICT",
 "chapter": "Lesson 3: The Internet and E-mail",
 "strands": "ICT",
 "subtitle": "Chapter Question Paper &nbsp;&bull;&nbsp; MCQ &bull; One-Word &bull; Structured Questions",
 "note": "Covers 3.1–3.3: the Internet, URL, domain names, IP addresses and DNS; protocols; the client–server model; WWW, FTP, remote access, file sharing, streaming and search engines; e-mail, instant messaging, video conferencing and social networks; cloud computing (IaaS, PaaS, SaaS).",
 "exp_title": "STRUCTURED QUESTIONS",
 "exp_title_short": "Structured Questions",
 "exp_instr": "Answer each question briefly.",
 "mcqs": b.items,
 "oneword": [
  {"group":"Addresses","q":"Address that identifies a web resource.","a":"URL"},
  {"q":"Address that identifies a computer on the Internet.","a":"IP address"},
  {"q":"System that converts a domain name into an IP address.","a":"DNS"},
  {"q":"Company that provides Internet access.","a":"ISP"},
  {"q":"Top level domain for Sri Lanka.","a":"lk"},
  {"group":"Protocols and services","q":"Protocol for web pages.","a":"HTTP"},
  {"q":"Protocol for large file transfer.","a":"FTP"},
  {"q":"Protocol for e-mail exchange.","a":"SMTP"},
  {"q":"Copying files from a server to a client.","a":"Downloading"},
  {"q":"Father of the World Wide Web.","a":"Tim Berners-Lee"},
  {"q":"Software used to view web pages.","a":"Web browser"},
  {"q":"Playing media while it is being received.","a":"Streaming"},
  {"group":"E-mail","q":"Symbol between user name and domain.","a":"@"},
  {"q":"Field for hidden copies.","a":"Bcc"},
  {"q":"Folder for unsent e-mails.","a":"Drafts"},
  {"q":"Folder for unwanted e-mails.","a":"Spam / Junk"},
  {"group":"Communication and cloud","q":"Real-time conversation with audio and video over a network.","a":"Video conferencing"},
  {"q":"Cloud service giving ready-to-use software in a browser.","a":"SaaS"},
  {"q":"Cloud service giving a platform for developers.","a":"PaaS"},
  {"q":"Cloud service giving virtual servers and storage.","a":"IaaS"},
 ],
 "experiments": [
  {"group":"Addresses","q":"Name the parts of http://www.nie.lk/pages/syllabus.asp.","a":"http = protocol; www = web service; nie.lk = domain name (lk is the top level domain); pages = folder; syllabus.asp = file name."},
  {"q":"Explain the difference between a domain name and an IP address, and the role of DNS.","a":"A domain name identifies a website in words; an IP address identifies a computer with four numbers 0–255. DNS translates the domain name into the IP address so the connection can be made."},
  {"q":"State whether each is a valid IP address: (a) 192.168.1.20 (b) 300.4.5.6 (c) 10.0.0.","a":"(a) valid (b) invalid, 300 > 255 (c) invalid, only three numbers."},
  {"group":"Protocols","q":"Match: HTTP, FTP, SMTP, ICMP with their uses.","a":"HTTP – web page (HTML) exchange; FTP – file exchange; SMTP – e-mail exchange; ICMP – error and control messages."},
  {"q":"Explain the client–server model with the terms upload and download.","a":"Servers provide resources and clients request them. Copying from server to client is downloading; sending from client to server is uploading."},
  {"group":"E-mail","q":"Ravi sends an e-mail To Amal, Cc Sunil and Bcc Kumari. Who can see whose addresses?","a":"Amal and Sunil see each other's addresses but not Kumari's. Kumari sees Amal's and Sunil's addresses."},
  {"q":"Name four e-mail folders and their use.","a":"Inbox – received; Drafts – composed but not sent; Trash – deleted mail; Spam/Junk – unwanted mail. (Sent – sent mail.)"},
  {"group":"Services","q":"List the requirements for a video conference.","a":"Computers, a web cam (with microphone and speakers), an Internet connection and communication software with audiovisual facilities."},
  {"q":"Explain IaaS, PaaS and SaaS with an example each.","a":"IaaS: renting server space and a firewall. PaaS: developing software online using the provider's OS and compilers. SaaS: using a word processor in a browser without installing it."},
  {"q":"Give two advantages and two disadvantages of cloud computing.","a":"Advantages: lower software cost, instant updates, better performance, fewer maintenance issues. Disadvantages: needs a constant Internet connection; works poorly on slow connections."},
 ],
 "diagrams": [],
}

if __name__ == "__main__":
    out = sys.argv[1]
    ans = sys.argv[2] if len(sys.argv) > 2 else out[:-4] + " - ANSWERS.pdf"
    build(spec, out, ans)
