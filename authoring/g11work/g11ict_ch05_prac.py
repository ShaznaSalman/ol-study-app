# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_practical import build_practical

meta = {"book": "Grade 11 ICT", "chapter": "Lesson 5: Web Designing Using HTML"}

intro = ("Type each code in Notepad, save it as a .html file (Save as type: All Files) and open it in a browser. "
         "Check that the output matches what you expected before moving to the next task.")

sections = [
 {"heading": "1. Your First Page",
  "method": ["<html> <head> <title> … </title> </head> <body> … </body> </html>"],
  "worked": [("Write a page whose title bar shows 'My School' and whose body shows the heading 'Welcome'.",
              ["<html>", "<head><title>My School</title></head>", "<body><h1>Welcome</h1></body>", "</html>"],
              "Title bar: My School; page: Welcome as a large bold heading")],
  "practice": [("Which part of the document holds the title?", "The head"),
               ("Where is the text of <title> displayed?", "On the browser's title bar (tab)"),
               ("What file extension must an HTML file have?", ".html (or .htm)"),
               ("Change <h1> to <h4>. What happens to the heading?", "It becomes smaller")]},
 {"heading": "2. Formatting Text",
  "worked": [("Display SRI LANKA in Verdana, size 5, in blue, centred.",
              ["<center>", "<font size=\"5\" face=\"Verdana\" color=\"#0000FF\">SRI LANKA</font>", "</center>"], "As shown")],
  "practice": [("Write the code to show 'H2O' with 2 as a subscript.", "H<sub>2</sub>O"),
               ("Write the code to show x squared.", "x<sup>2</sup>"),
               ("Write the code for a right-aligned paragraph.", "<p align=\"right\"> … </p>"),
               ("What is the default font size in HTML?", "3"),
               ("What hexadecimal code gives pure red?", "#FF0000"),
               ("Which tag breaks a line without starting a new paragraph?", "<br/>")]},
 {"heading": "3. Lists",
  "worked": [("Write an ordered list of three provinces numbered with capital Roman numerals.",
              ["<ol type=\"I\">", "<li>Western</li>", "<li>Central</li>", "<li>Southern</li>", "</ol>"], "I. Western  II. Central  III. Southern")],
  "practice": [("Write an unordered list with square bullets of three fruits.", "<ul type=\"square\"><li>Mango</li><li>Banana</li><li>Papaya</li></ul>"),
               ("Which type value gives a, b, c in an ordered list?", "type=\"a\""),
               ("Which tags make a description list?", "<dl>, <dt> and <dd>")]},
 {"heading": "4. Images and Hyperlinks",
  "worked": [("Insert map.jpg, 200 pixels wide, with the alternative text 'Map of Sri Lanka', and make it a link to map.html.",
              ["<a href=\"map.html\">", "<img src=\"map.jpg\" width=\"200\" alt=\"Map of Sri Lanka\">", "</a>"], "As shown")],
  "practice": [("Which attribute gives the image file name?", "src"),
               ("When is the alt text displayed?", "When the image cannot be found or displayed"),
               ("Write a link to www.nie.lk with the text 'NIE'.", "<a href=\"http://www.nie.lk\">NIE</a>"),
               ("Why should .png or .jpg images be small in size?", "So the web page loads quickly")]},
 {"heading": "5. Tables",
  "method": ["<table> → <tr> rows → <td> cells. <th> for bold header cells. colspan merges columns; rowspan merges rows."],
  "worked": [("Write a table with a header row 'Name | Marks' and one row 'Amal | 75', border 1.",
              ["<table border=\"1\">", "<tr><th>Name</th><th>Marks</th></tr>", "<tr><td>Amal</td><td>75</td></tr>", "</table>"], "As shown")],
  "practice": [("How many <tr> tags are needed for a table with 4 rows?", "4"),
               ("Write a cell that spans 3 columns.", "<td colspan=\"3\"> … </td>"),
               ("Which attribute sets the gap between cell border and content?", "cellpadding"),
               ("Which attribute sets the gap between cells?", "cellspacing"),
               ("Which tag adds a title above the table?", "<caption>")]},
 {"heading": "6. Planning and Publishing",
  "practice": [("Draw a site map for a five-page website of your village.", "Home page linked to four pages, e.g. History, Temples, Farming, Contact"),
               ("Is an online exam-results site static or dynamic? Why?", "Dynamic; results are produced from a database for each index number"),
               ("List four things needed to publish a website.", "Web host, domain name, FTP software, Internet connection"),
               ("Suggest a good domain name for a school called Sunrise College and explain your choice.", "e.g. sunrisecollege.lk – short, meaningful, no numbers or hyphens, .lk for Sri Lanka")]},
]

if __name__ == "__main__":
    build_practical(meta, intro, sections, sys.argv[1])
