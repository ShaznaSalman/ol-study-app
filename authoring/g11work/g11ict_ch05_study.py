# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11ict5') + '/'
meta = {"book": "Grade 11 ICT", "chapter": "Lesson 5: Web Designing Using HTML", "strands": "ICT"}
intro = ("Designing a website starts with its **purpose**, its **users** and its **content**, then builds pages with **[[HTML]]** or web design software, and ends with **publishing** and **maintenance**.")
sections = [
 {"heading": "1. Planning a Website", "points": [
   "Types: information, e-commerce, entertainment, advertising, news, social networking, search engines, personal (blogs).",
   "Understand the **users** (study target users; e.g. font-size options and multiple languages).",
   "**Web content**: all text, images, audio, video, animation, hyperlinks, contact details, copyright and update information.",
   "**Content management**: organise content so users find it fast. Use a **[[site map]]**, main and sub menus, brief text, lists and easy navigation.",
 ],
  "images": [(FIG + "ict5_sitemap.png", "Site map of a school website")]},
 {"heading": "2. Layout and Media", "points": [
   "Keep the **identity** (same background, fonts) on every page; highlight important information; pages should adjust to any screen size.",
   "Keep media files **small** so pages load fast (crop images, remove unwanted frames and sound).",
   "Respect **copyright**; get permission. **Fair use** allows news, academic and research use.",
 ]},
 {"heading": "3. HTML Basics", "points": [
   "**HTML** (Hyper Text Markup Language) is a **markup language**, not a programming language; it tells the browser how to display content.",
   "Write in **Notepad** and save as **.html** (All Files), or use an **HTML editor** (CoffeeCup, SeaMonkey Composer).",
   "Tags in **< >**; most have an opening and a **closing tag with /**. Tags are **not case sensitive**; wrong tags are ignored (no error).",
   "A tag has **element**, **attribute** and **value** (value in quotes), e.g. <font color=\"blue\">.",
 ],
  "images": [(FIG + "ict5_structure.png", "Basic structure of an HTML document")]},
 {"heading": "4. Text Tags", "points": [
   "**<h1>** (largest) to **<h6>** (smallest) headings. <p> paragraph with align = left, right, center, justify.",
   "<font size=\"1–7\" face=\"Arial\" color=\"red\"> (default size **3**). Colours by name (16 standard) or **#RRGGBB**, e.g. #0000FF blue.",
   "<b> bold, <i> italic, <u> underline, <sup> superscript, <sub> subscript, <center>, <marquee> moving text.",
   "**<br/>** line break and **<img>** are **empty tags** (no closing tag). **&nbsp;** adds a space.",
 ]},
 {"heading": "5. Images, Lists, Links, Tables", "points": [
   "<img src=\"map.jpg\" alt=\"Map\" width height border align>. Use small .png, .gif or .jpg files.",
   "**<ul>** unordered (type = disc, circle, square); **<ol>** ordered (type = 1, A, a, I, i); **<li>** list item; **<dl> <dt> <dd>** description list.",
   "**<a href=\"page.html\">** text </a> creates a **hyperlink**.",
   "**<table>** (border, width, bgcolor, cellpadding, cellspacing), <caption>, **<tr>** row, **<td>** cell, **<th>** header cell (bold). **colspan** merges columns; **rowspan** merges rows.",
 ]},
 {"heading": "6. Web Design Software", "points": [
   "**WYSIWYG** (What You See Is What You Get) editors create HTML automatically: KompoZer, BlueGriffon (free); Dreamweaver, FrontPage (paid).",
   "**Static** website: content fixed, written in HTML, changed only by the designer; safer.",
   "**Dynamic** website: content changes, made by the server from a database (PHP, ASP.net, JSP); e.g. exam results, current time; less secure.",
   "**[[CMS]]** (Content Management System): Joomla, WordPress, Drupal; no coding needed; needs Apache, MySQL, PHP (WAMP or XAMPP packages).",
 ]},
 {"heading": "7. Roles", "points": [
   "**Author**: designs interfaces. **Editor**: writes code and corrects errors. **Publisher**: publishes the site. **Administrator**: maintains server and site. **Users**: use the site.",
 ]},
 {"heading": "8. Publishing and Maintenance", "points": [
   "Needs: web design software, a **web host** (dedicated or shared; free hosts show adverts), a registered **domain name**, **FTP** software (FileZilla, SmartFTP) and an Internet connection from an **ISP**.",
   "**ICANN** manages domain names; .lk names from **nic.lk**. Good names are short, meaningful and without numbers or hyphens.",
   "**Maintenance**: update content regularly, protect from viruses and unauthorised access, keep **backups**, update software.",
 ]},
]
if __name__ == "__main__":
    build_notes_twocol(meta, intro, sections, sys.argv[1])
