# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_paper import build
from mcqkit import Bank

b = Bank(2505)
b.group("Planning a Website")
b.m("Websites that sell goods and services over the Internet are,", "e-commerce websites", "search engines", "news websites", "blogs")
b.m("www.amazon.com is an example of a,", "e-commerce website", "search engine", "news website", "social network")
b.m("www.bbc.co.uk and www.itnnews.lk are examples of,", "news websites", "e-commerce websites", "search engines", "personal websites")
b.m("www.linkedin.com is an example of a,", "social networking website", "news website", "search engine", "web host")
b.m("www.bing.com is an example of a,", "search engine", "social network", "web host", "blog")
b.m("Websites used by writers and politicians to share their own views are,", "personal websites (blogs)", "search engines", "e-commerce sites", "web hosts")
b.m("The people who access and use a website are its,", "users", "hosts", "servers", "editors only")
b.m("A good way to understand the needs of a new website's users is to,", "conduct a study on target users", "copy another website", "ignore them", "use only images")
b.m("Allowing users to change the font size on a website helps,", "users with different needs", "the web host", "the domain registrar", "the FTP software")
b.m("All the audio-visual information and services a user finds on a website is its,", "web content", "domain name", "web host", "protocol")
b.m("Systematic organisation of the selected content of a website is,", "content management", "web hosting", "domain registration", "file transfer")
b.m("A diagram showing the pages of a website and the links between them is a,", "site map", "flowchart", "table", "domain")
b.m("Using a main menu and sub menus on the home page helps to,", "manage space and summarise the content", "make pages load slowly", "hide information", "register the domain")
b.m("Long text on web pages should be broken up using,", "numbered lists, bullets and indentation", "larger images only", "more colours only", "no headings")
b.m("Keeping the same background and fonts on every page maintains the website's,", "identity", "domain", "host", "protocol")
b.m("A website should adjust automatically to different screen sizes because,", "users browse from phones, tablets and computers", "all screens are the same", "it reduces copyright issues", "it removes the need for a host")
b.m("Large media files on a web page make it,", "slow to download", "faster to load", "more secure", "easier to find")
b.m("Using someone else's photo on your website without permission is,", "unethical and may be illegal", "always allowed", "required", "fair use for advertising")
b.m("Fair use allows using media without permission for,", "news reporting and academic purposes", "selling products", "any commercial purpose", "advertising")
b.group("HTML Basics")
b.m("HTML stands for,", "Hyper Text Markup Language", "High Text Making Language", "Hyper Transfer Markup Language", "Home Tool Markup Language")
b.m("HTML is described as,", "a markup language, not a programming language", "a programming language like Pascal", "a machine language", "an operating system")
b.m("An HTML document displayed by a web browser is a,", "web page", "web host", "domain", "database")
b.m("When saving an HTML file in Notepad, the 'Save as type' should be,", "All Files", "Text Documents", "Rich Text", "Word Document")
b.m("A suitable file name for a web page is,", "myfirst.html", "myfirst.txt", "myfirst.doc", "myfirst.exe")
b.m("Which is an HTML editor?", "CoffeeCup", "Audacity", "GIMP", "FileZilla")
b.m("HTML tags are written inside,", "angle brackets < >", "curly brackets { }", "square brackets [ ]", "round brackets ( )")
b.m("A closing tag contains a,", "slash (/) before the tag name", "hash (#)", "dollar sign", "colon")
b.m("HTML tags are,", "not case sensitive", "case sensitive", "only in capitals", "only in simple letters")
b.m("If an HTML tag is written incorrectly, the browser,", "ignores it without an error message", "shows an error and stops", "deletes the page", "crashes")
b.m("The three parts of an HTML tag are,", "element, attribute and value", "head, body and title", "opening, middle and closing", "font, size and colour")
b.m("Attribute values are written,", "inside quotation marks in the opening tag", "in the closing tag", "outside the tag", "in square brackets")
b.m("The two main parts of an HTML document are,", "head and body", "title and paragraph", "table and list", "top and bottom")
b.m("The whole HTML document begins with,", "<html>", "<head>", "<body>", "<title>")
b.m("The content shown in the browser window is placed in the,", "body", "head", "title", "meta tag")
b.m("The text inside the <title> tag appears on the,", "title bar of the browser", "body of the page", "status bar", "address bar")
b.m("The <title> tag is placed inside the,", "head", "body", "table", "paragraph")
b.group("Text Formatting Tags")
b.m("The heading tag that gives the largest text is,", "<h1>", "<h6>", "<h3>", "<p>")
b.m("The heading tag that gives the smallest text is,", "<h6>", "<h1>", "<h2>", "<h4>")
b.m("The number of heading levels in HTML is,", "6", "3", "7", "10")
b.m("The three main attributes of the font tag are,", "size, face and color", "src, alt and width", "href, name and target", "border, align and bgcolor")
b.m("Font size values range from,", "1 to 7", "1 to 6", "0 to 255", "10 to 72")
b.m("The default font size in HTML is,", "3", "1", "5", "7")
b.m("The font attribute that sets the type of letters is,", "face", "size", "color", "type")
b.m("A colour code such as #0000FF represents,", "blue", "red", "green", "white")
b.m("In #RRGGBB, the first two characters represent,", "red", "green", "blue", "brightness")
b.m("#FFFFFF represents,", "white", "black", "red", "yellow")
b.m("The number of standard colour names usable in HTML (in the lesson) is,", "16", "8", "256", "7")
b.m("The tag used to centre text or images horizontally is,", "<center>", "<middle>", "<align>", "<p>")
b.m("The tag that makes text bold is,", "<b>", "<i>", "<u>", "<bold-text>")
b.m("The tag that makes text italic is,", "<i>", "<b>", "<u>", "<it>")
b.m("The tag that underlines text is,", "<u>", "<b>", "<i>", "<ul>")
b.m("The tag used to write the 2 in H2O lower than the line is,", "<sub>", "<sup>", "<small>", "<low>")
b.m("The tag used to write the 2 in x squared above the line is,", "<sup>", "<sub>", "<big>", "<up>")
b.m("The tag that shows moving (scrolling) text is,", "<marquee>", "<move>", "<scroll>", "<run>")
b.m("The tag used for a paragraph is,", "<p>", "<para>", "<br/>", "<pg>")
b.m("The default alignment of a paragraph is,", "left", "right", "center", "justify")
b.m("Which is NOT a valid value for the align attribute of <p>?", "top", "left", "center", "justify")
b.m("A line break is inserted with,", "<br/>", "<p>", "<lb>", "<hr/>")
b.m("Tags such as <br/> and <img> with no closing tag are called,", "empty (blank) tags", "paired tags", "head tags", "attributes")
b.m("The character entity used to add an extra space is,", "&nbsp;", "&space;", "<sp>", "&gap;")
b.group("Images")
b.m("The tag used to insert an image is,", "<img>", "<image>", "<pic>", "<src>")
b.m("The img attribute that gives the image file name is,", "src", "alt", "href", "name")
b.m("The img attribute that gives text shown if the image is not available is,", "alt", "src", "title only", "border")
b.m("The width of an image can be given as,", "pixels or a percentage", "centimetres only", "inches only", "font size")
b.m("To have no border around an image, set border to,", "0", "1", "none-border", "-1")
b.m("Image formats suitable for web pages are,", ".png, .gif and .jpg", ".aup and .wlmp", ".xcf and .vgd", ".exe and .bat")
b.m("If the image is in another folder, the src must give,", "the correct path", "only the size", "the alt text", "the domain name")
b.group("Lists")
b.m("A list where items are shown with bullets is,", "an unordered list", "an ordered list", "a description list", "a table")
b.m("The tag that begins an unordered list is,", "<ul>", "<ol>", "<li>", "<dl>")
b.m("The tag that begins an ordered list is,", "<ol>", "<ul>", "<li>", "<dt>")
b.m("Each item in an ordered or unordered list is written in,", "<li>", "<td>", "<dd>", "<p>")
b.m("Which is a valid type value for an unordered list?", "square", "I", "A", "1")
b.m("<ol type=\"I\"> numbers the items as,", "I, II, III", "1, 2, 3", "a, b, c", "square bullets")
b.m("<ol type=\"a\"> numbers the items as,", "a, b, c", "I, II, III", "1, 2, 3", "disc bullets")
b.m("The tags used for a description list are,", "<dl>, <dt> and <dd>", "<ul> and <li>", "<ol> and <li>", "<tr> and <td>")
b.m("In a description list, the description of a term is written in,", "<dd>", "<dt>", "<dl>", "<li>")
b.group("Hyperlinks and Tables")
b.m("The tag used to create a hyperlink is,", "<a>", "<link>", "<href>", "<url>")
b.m("The attribute of <a> that gives the destination is,", "href", "src", "alt", "dest")
b.m("To link to a page in the same folder, href needs only,", "the file name with extension", "the IP address", "the full domain", "the image size")
b.m("The tag that starts a table is,", "<table>", "<tr>", "<td>", "<th>")
b.m("The tag that adds a new row to a table is,", "<tr>", "<td>", "<th>", "<row>")
b.m("The tag that creates a data cell is,", "<td>", "<tr>", "<table>", "<caption>")
b.m("The tag for a header cell whose text is bold is,", "<th>", "<td>", "<tr>", "<b-cell>")
b.m("The tag that gives a title above a table is,", "<caption>", "<title>", "<th>", "<head>")
b.m("The attribute that merges several columns into one cell is,", "colspan", "rowspan", "cellpadding", "cellspacing")
b.m("The attribute that merges several rows into one cell is,", "rowspan", "colspan", "border", "width")
b.m("The gap between a cell's border and its content is set by,", "cellpadding", "cellspacing", "border", "bgcolor")
b.m("The gap between cells is set by,", "cellspacing", "cellpadding", "colspan", "align")
b.m("The table attribute that sets the background colour is,", "bgcolor", "color", "background-text", "face")
b.m("border=\"0\" in a table means,", "no border is shown", "a thick border", "a red border", "no table")
b.group("Web Design Software, Static and Dynamic Sites")
b.m("WYSIWYG stands for,", "What You See Is What You Get", "What You Save Is What You Give", "Web Your Site Is Web You Get", "Write Your Site In Web Your Group")
b.m("A free, open source web editor is,", "KompoZer", "Adobe Dreamweaver", "Microsoft FrontPage", "Visual Studio")
b.m("A web editor that must be bought is,", "Adobe Dreamweaver", "KompoZer", "BlueGriffon", "CKEditor")
b.m("A website whose content stays the same over time is a,", "static website", "dynamic website", "CMS", "web host")
b.m("Static websites are usually built with,", "HTML", "PHP and a database", "ASP.net only", "JSP only")
b.m("A website whose content changes often and is produced by the server from a database is,", "dynamic", "static", "offline", "empty")
b.m("Which is used to build dynamic websites?", "PHP", "Notepad only", "GIMP", "Audacity")
b.m("Showing exam results for an entered index number needs a,", "dynamic website", "static website", "blank tag", "site map only")
b.m("Compared with static websites, dynamic websites are,", "less secure because users connect directly to the server", "more secure", "never updated", "written only in HTML")
b.m("Software for designing, managing and publishing dynamic websites without coding is a,", "Content Management System (CMS)", "compiler", "web browser", "FTP client")
b.m("Which is a CMS?", "WordPress", "FileZilla", "CoffeeCup", "Firefox")
b.m("A weakness of designing only with CMS templates is that,", "websites may look monotonous", "it needs deep coding knowledge", "it is very slow", "it cannot publish")
b.m("WAMP and XAMPP packages include,", "Apache, MySQL and PHP", "GIMP and Audacity", "Word and Excel", "FTP and SMTP")
b.group("Roles, Publishing and Maintenance")
b.m("The person who designs the interfaces of a website is the,", "author", "editor", "publisher", "administrator")
b.m("The person who writes code and corrects errors is the,", "editor", "author", "user", "publisher")
b.m("The person who maintains the web server and website is the,", "administrator", "author", "user", "editor")
b.m("A computer that stores a website so anyone can access it at any time is a,", "web host", "client", "router", "browser")
b.m("Small organisations usually host their websites on,", "shared hosts", "dedicated hosts only", "their phones", "printers")
b.m("Free web hosting services usually,", "show their advertisements on your website", "never show adverts", "cost a lot", "do not need the Internet")
b.m("The organisation responsible for assigning domain names worldwide is,", "ICANN", "ISP", "W3C", "WAMP")
b.m(".lk domain names can be obtained from,", "nic.lk", "google.com", "joomla.org", "filezilla-project.org")
b.m("A good domain name should be,", "short and meaningful", "very long", "full of numbers", "full of hyphens")
b.m("Software used to transfer a website to the web host is,", "FTP software such as FileZilla", "GIMP", "Audacity", "a web browser only")
b.m("Which is needed to publish a website?", "a web host, domain name and Internet connection", "a printer", "a scanner", "a CD writer only")
b.m("Regular website maintenance includes,", "updating content and keeping backups", "deleting the home page", "removing all links", "changing the domain daily")

spec = {
 "book": "Grade 11 ICT",
 "chapter": "Lesson 5: Web Designing Using HTML",
 "strands": "ICT",
 "subtitle": "Chapter Question Paper &nbsp;&bull;&nbsp; MCQ &bull; One-Word &bull; Structured Questions",
 "note": "Covers 5.1–5.3: planning a website (purpose, users, content, site map, layout, media, copyright); HTML structure and tags for text, images, lists, hyperlinks and tables; web design software, static and dynamic websites, CMS; roles; publishing (web host, domain name, FTP) and maintenance.",
 "exp_title": "STRUCTURED & HTML CODING QUESTIONS",
 "exp_title_short": "Structured Questions",
 "exp_instr": "Answer each question. Write HTML code exactly where asked.",
 "mcqs": b.items,
 "oneword": [
  {"group":"Planning","q":"Diagram of pages and links in a website.","a":"Site map"},
  {"q":"All information and services on a website.","a":"Web content"},
  {"group":"HTML","q":"Language used to create web pages.","a":"HTML"},
  {"q":"Part of an HTML document that holds the title.","a":"Head"},
  {"q":"Largest heading tag.","a":"<h1>"},
  {"q":"Tag for a line break.","a":"<br/>"},
  {"q":"Default font size.","a":"3"},
  {"q":"Attribute of <img> naming the file.","a":"src"},
  {"q":"Attribute of <a> giving the link destination.","a":"href"},
  {"q":"Tag for an item in a list.","a":"<li>"},
  {"q":"Tag that starts a table row.","a":"<tr>"},
  {"q":"Attribute that merges columns.","a":"colspan"},
  {"q":"Tag for bold header cells.","a":"<th>"},
  {"group":"Software and publishing","q":"Editor type that shows the page as it will look.","a":"WYSIWYG"},
  {"q":"Website whose content is generated from a database.","a":"Dynamic website"},
  {"q":"Example of a CMS.","a":"Joomla / WordPress / Drupal"},
  {"q":"Computer that stores a website for public access.","a":"Web host"},
  {"q":"Organisation that manages domain names worldwide.","a":"ICANN"},
  {"q":"Free software to upload a website to a host.","a":"FileZilla"},
  {"q":"Person who maintains the web server and site.","a":"Administrator"},
 ],
 "experiments": [
  {"group":"Planning","q":"List four things to consider when planning the web content of a school website.","a":"Purpose of the site; needs of the users; text, images, video and links to include; contact details; copyright and update dates; easy navigation with a site map and menus."},
  {"q":"Give three ways to make a web page load faster.","a":"Crop or reduce image pixels; use compressed formats such as .jpg or .png; remove unnecessary animation frames and sound; keep video short."},
  {"group":"HTML","q":"Write the basic structure of an HTML document whose title is 'My Village' and whose body shows 'Welcome' as a level 2 heading.","a":"<html><head><title>My Village</title></head><body><h2>Welcome</h2></body></html>"},
  {"q":"Write HTML to display 'Sri Lanka' in Arial, size 6, in red, centred.","a":"<center><font face=\"Arial\" size=\"6\" color=\"red\">Sri Lanka</font></center> (or color=\"#FF0000\")"},
  {"q":"Write HTML for an ordered list numbered A, B, C of three subjects.","a":"<ol type=\"A\"><li>Science</li><li>Maths</li><li>ICT</li></ol>"},
  {"q":"Write HTML to insert flag.png (150 pixels wide, alt 'Flag') as a hyperlink to flag.html.","a":"<a href=\"flag.html\"><img src=\"flag.png\" width=\"150\" alt=\"Flag\"></a>"},
  {"q":"Write HTML for a 2-row table with border 1: a header cell 'Results' spanning 2 columns, then cells 'Amal' and '80'.","a":"<table border=\"1\"><tr><th colspan=\"2\">Results</th></tr><tr><td>Amal</td><td>80</td></tr></table>"},
  {"group":"Websites","q":"Compare static and dynamic websites with one example of each.","a":"Static: fixed content in HTML, changed only by the designer, safer; e.g. a school information page. Dynamic: content generated from a database by PHP/ASP.net/JSP, users connect to the server, less secure; e.g. exam results site."},
  {"q":"Name the roles in a web design team and their tasks.","a":"Author – designs interfaces; Editor – writes code and fixes errors; Publisher – publishes the site; Administrator – maintains the server and site; Users – use the site."},
  {"q":"List the requirements for publishing a website and give two things to consider when choosing a domain name.","a":"Web design software, web host, registered domain name, FTP software and an Internet connection. Domain name: short, meaningful (identifies the institute), suitable top level domain, no numbers or hyphens."},
 ],
 "diagrams": [],
}

if __name__ == "__main__":
    out = sys.argv[1]
    ans = sys.argv[2] if len(sys.argv) > 2 else out[:-4] + " - ANSWERS.pdf"
    build(spec, out, ans)
