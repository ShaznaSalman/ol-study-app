# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_paper import build
from mcqkit import Bank

b = Bank(2202)
b.group("Systems")
b.m("A collection of components that interact to achieve a specific goal is a,", "system", "program", "database", "network only")
b.m("The three basic components of a system are,", "input, process and output", "hardware, software and people", "data, information and knowledge", "design, coding and testing")
b.m("A road-construction machine whose parts are not connected,", "does not work as a system", "works better", "is an information system", "is a computer system")
b.m("In a school as a system, the children admitted are the,", "input", "output", "process", "goal")
b.m("In a school as a system, teaching and learning is the,", "process", "input", "output", "feedback only")
b.m("In a school as a system, responsible citizens produced are the,", "output", "input", "process", "storage")
b.m("In a weather-forecasting system, atmospheric pressure and humidity are,", "inputs", "outputs", "processes", "goals")
b.m("In a weather-forecasting system, tomorrow's weather is the,", "output", "input", "process", "hardware")
b.m("In a blood bank system, the blood donated is the,", "input", "output", "goal", "user")
b.m("For a system to work, its components must be,", "interconnected", "separate", "identical", "manual")
b.group("Information Systems")
b.m("A system that converts data into information is an,", "information system", "operating system", "assembler", "input device")
b.m("The two main types of information systems in the lesson are,", "manual and computer based", "online and offline", "small and large", "public and private")
b.m("In a manual information system,", "all processes are done by hand", "a computer does all the work", "no data is used", "only the internet is used")
b.m("Keeping student details in paper files is an example of a,", "manual information system", "computer based information system", "network system", "control system")
b.m("A system that converts data into information using a computer is a,", "computer based information system", "manual system", "biological system", "mechanical system")
b.m("In the manual student system, the first step to produce a progress report is to,", "find the student's index number", "print the report", "type the data", "back up the file")
b.m("The input for a student progress report in the lesson is,", "the student's name and the relevant year", "the printed report", "the principal's signature", "the school logo")
b.m("Which is a benefit of a computer based library system?", "automatic calculation of fines", "more paper registers", "slower searching", "no need for books")
b.m("A library system uses bar codes mainly to,", "issue and receive books quickly", "colour the books", "print e-books", "repair books")
b.m("Online reservation of books in a library system is possible because it is,", "computer based and networked", "manual", "paper based", "offline only")
b.m("A library system linked to the school office helps when issuing,", "leaving certificates", "exam papers", "bus passes", "salaries")
b.m("Listing members who failed to return books on time is easy in a,", "computer based library system", "manual card system", "notice board", "telephone directory")
b.m("Data are,", "raw facts", "processed facts", "reports only", "decisions")
b.m("Information is,", "processed data that is meaningful", "raw facts", "hardware", "a program")
b.group("Manual vs Computer Based Systems")
b.m("Compared with a manual system, a computer based system is usually,", "faster and more accurate", "slower", "less accurate", "larger in storage space")
b.m("A manual system needs,", "a large physical space for records", "no space", "a server", "passwords")
b.m("Security in a computer based system can be improved by,", "passwords and backups", "more paper", "keeping files open", "removing the network")
b.m("Records in a manual system are at risk from,", "fire, water and loss", "viruses only", "power failures only", "hacking only")
b.m("Searching and sorting records is easier in a,", "computer based system", "manual system", "notebook", "filing cabinet")
b.m("A disadvantage of a computer based system is,", "the cost of equipment and need for trained staff", "it is slower", "it needs large rooms of files", "it cannot be backed up")
b.m("Making copies of records is easiest in a,", "computer based system", "manual system", "handwritten register", "paper card system")
b.group("System Development Life Cycle")
b.m("SDLC stands for,", "System Development Life Cycle", "Software Data Link Control", "System Design Logic Chart", "Standard Development Language Code")
b.m("The first phase of the SDLC is,", "identification of requirements", "coding", "testing", "deployment")
b.m("The last phase of the SDLC is,", "maintenance", "design", "coding", "requirement identification")
b.m("The correct order of the SDLC is,", "requirements, design, coding, testing, deployment, maintenance", "design, requirements, testing, coding, maintenance, deployment", "coding, testing, design, requirements, deployment, maintenance", "testing, coding, design, deployment, requirements, maintenance")
b.m("The SDLC phase that comes after design is,", "coding", "testing", "deployment", "maintenance")
b.m("The SDLC phase that comes after testing and debugging is,", "deployment", "design", "coding", "requirement gathering")
b.m("The SDLC can go back to the first step when,", "new requirements arise", "testing is complete", "coding begins", "the system is switched off")
b.m("The person who studies the existing system to find new requirements is the,", "system analyst", "data entry operator", "librarian", "network cable installer")
b.group("Requirement Gathering")
b.m("Watching how books are issued at a library counter is,", "observation", "interview", "questionnaire", "prototyping")
b.m("Meeting the librarian to discuss needs is an,", "interview", "observation", "questionnaire", "acceptance test")
b.m("Interviews are especially useful to identify,", "personal requirements and attitudes", "hardware faults", "syntax errors", "network speed")
b.m("A written set of questions given to users is a,", "questionnaire", "prototype", "unit test", "pilot")
b.m("The best method to collect views from hundreds of users is a,", "questionnaire", "interview with each one", "observation of each one", "direct deployment")
b.m("Examining reports and library cards used in an organisation is,", "document sample collection", "prototyping", "observation", "integration testing")
b.m("A working model of the proposed system shown to users for feedback is a,", "prototype", "questionnaire", "manual", "backup")
b.m("Showing screenshots and sample records to users is part of,", "prototyping", "maintenance", "direct deployment", "coding")
b.group("Design and Coding")
b.m("Deciding what the user sees on the screen is part of,", "designing the user interface", "testing", "maintenance", "deployment")
b.m("Deciding the hardware and software needed to run the system takes place in the,", "design phase", "maintenance phase", "testing phase", "requirement phase only")
b.m("Writing the program in a suitable computer language is the,", "coding phase", "design phase", "testing phase", "deployment phase")
b.m("Well-written, simple code,", "reduces maintenance cost", "increases errors", "needs more testing time always", "cannot be read")
b.m("Designing databases and software infrastructure happens in the,", "design phase", "coding phase", "deployment phase", "observation stage")
b.group("Testing")
b.m("The main objective of the testing phase is to,", "find and correct errors", "write the code", "train users", "collect requirements")
b.m("Testing each part of the system separately is,", "unit testing", "integration testing", "system testing", "acceptance testing")
b.m("Testing combined units that have already been tested is,", "integration testing", "unit testing", "acceptance testing", "observation")
b.m("Testing the complete system with given inputs for expected outputs is,", "system testing", "unit testing", "pilot testing", "prototyping")
b.m("Testing carried out with the users, who approve or request changes, is,", "acceptance testing", "unit testing", "integration testing", "document sampling")
b.m("Testing the Accounts and Establishment branch units independently is,", "unit testing", "acceptance testing", "integration testing", "system testing")
b.m("The correct order of testing is,", "unit, integration, system, acceptance", "acceptance, system, unit, integration", "system, unit, acceptance, integration", "integration, acceptance, unit, system")
b.m("Acceptance testing is usually done,", "near the end of testing", "before requirements are gathered", "before coding", "during design")
b.m("Removing errors found during testing is,", "debugging", "deploying", "prototyping", "interviewing")
b.group("Deployment")
b.m("Installing and starting to use the tested system is,", "deployment", "design", "coding", "requirement gathering")
b.m("Stopping the old system completely and starting the new system at once is,", "direct deployment", "parallel deployment", "pilot deployment", "phased deployment")
b.m("Running the old and new systems together for a period is,", "parallel deployment", "direct deployment", "pilot deployment", "phased deployment")
b.m("Using the new system first in one selected area is,", "pilot deployment", "direct deployment", "parallel deployment", "phased deployment")
b.m("Introducing the new system in stages is,", "phased deployment", "pilot deployment", "direct deployment", "parallel deployment")
b.m("A national system first installed in one district is an example of,", "pilot deployment", "direct deployment", "parallel deployment", "unit testing")
b.m("Computerising dictionaries first, then course books, then fiction is,", "phased deployment", "pilot deployment", "direct deployment", "parallel deployment")
b.m("The riskiest deployment method if the new system fails is,", "direct deployment", "parallel deployment", "pilot deployment", "phased deployment")
b.m("The most costly deployment method because work is done twice is,", "parallel deployment", "direct deployment", "pilot deployment", "phased deployment")
b.m("An advantage of parallel deployment is that,", "the old system is available if the new one fails", "it is the cheapest", "it is the fastest", "no training is needed")
b.m("An advantage of direct deployment is that it is,", "quick and low cost", "very safe", "tested in one area", "done in stages")
b.group("Maintenance and SDLC Models")
b.m("Keeping a system working well after installation is,", "maintenance", "deployment", "coding", "prototyping")
b.m("A reason for maintenance is,", "new user requirements", "starting the requirement study", "writing the first code", "choosing the analyst")
b.m("Adding new technology to improve efficiency happens during,", "maintenance", "requirement gathering", "unit testing", "prototyping")
b.m("A model in which each stage must be finished before the next begins is the,", "waterfall model", "iterative incremental model", "prototype model only", "spiral of data")
b.m("A limitation of the waterfall model is that,", "the user sees the system only at the end", "it has no stages", "it never ends", "it needs no requirements")
b.m("A model that develops the system in repeated cycles and small portions is the,", "iterative incremental model", "waterfall model", "direct model", "manual model")
b.m("In the iterative incremental model, each cycle,", "adds functions and improves the design", "starts from nothing", "removes features", "skips testing")
b.m("'Iterative' means,", "repeated cycles", "one stage only", "manual", "unplanned")
b.m("'Incremental' means,", "adding small portions at a time", "removing parts", "doing everything at once", "stopping development")
b.m("Developers learn from earlier versions in the,", "iterative incremental model", "waterfall model", "manual system", "direct deployment")
b.group("Applying the Concepts")
b.m("A shop installs barcode scanners and billing software. The bill printed is the,", "output", "input", "process", "goal")
b.m("In an online exam-results system, entering index numbers is,", "input", "output", "process", "maintenance")
b.m("Calculating total marks and grades in a results system is,", "process", "input", "output", "deployment")
b.m("A school wants to know the problems teachers face with the old system. Fewer than five people are involved. The best method is,", "interviews", "a questionnaire to the whole country", "pilot deployment", "unit testing")
b.m("After the system is used for a year, users want a new report. This is handled in,", "maintenance", "requirement gathering of the first cycle", "unit testing", "direct deployment")
b.m("A bank cannot afford any failure in a new system. The best deployment is,", "parallel", "direct", "none", "phased only in one day")
b.m("A new system's screens are shown to users before full coding to get feedback. This is,", "prototyping", "acceptance testing", "maintenance", "direct deployment")
b.m("A team writes the program in Pascal from the approved design. This is the,", "coding phase", "design phase", "testing phase", "requirement phase")
b.m("Users of a hospital system test it and sign approval. This is,", "acceptance testing", "unit testing", "integration testing", "observation")
b.m("Which is NOT an SDLC phase in the lesson?", "advertising", "design", "testing", "maintenance")
b.m("Which is NOT a requirement-gathering method?", "integration testing", "observation", "interview", "questionnaire")
b.m("Which is NOT a deployment method?", "prototyping", "direct", "parallel", "pilot")
b.m("Which is NOT a type of testing in the lesson?", "pilot testing", "unit testing", "system testing", "acceptance testing")
b.m("In a computer based payroll system, the payslip is the,", "output", "input", "process", "user")
b.m("Hours worked entered into a payroll system are the,", "input", "output", "process", "storage device")
b.m("Calculating fines automatically for late books reduces,", "errors and time", "the number of books", "the need for a library", "security")

b.m("A teacher's mark book kept by hand is part of a,", "manual information system", "computer based information system", "network", "prototype")
b.m("Which phase decides whether to use a database and what tables are needed?", "design", "deployment", "maintenance", "acceptance testing")
b.m("Errors in coding, planning and requirements are found mainly in the,", "testing phase", "requirement phase", "deployment phase", "maintenance contract")
b.m("Training staff to use a new system is usually done during,", "deployment", "requirement gathering", "unit testing", "design of the interface")

spec = {
 "book": "Grade 11 ICT",
 "chapter": "Lesson 2: Information Systems",
 "strands": "ICT",
 "subtitle": "Chapter Question Paper &nbsp;&bull;&nbsp; MCQ &bull; One-Word &bull; Structured Questions",
 "note": "Covers 2.1–2.2: systems and their components; manual and computer based information systems; the System Development Life Cycle (requirements, design, coding, testing, deployment, maintenance); requirement-gathering methods; testing and deployment types; waterfall and iterative incremental models.",
 "exp_title": "STRUCTURED & SCENARIO QUESTIONS",
 "exp_title_short": "Structured Questions",
 "exp_instr": "Answer each question briefly, using examples where asked.",
 "mcqs": b.items,
 "oneword": [
  {"group":"Systems","q":"Interacting components working towards a goal.","a":"System"},
  {"q":"The three components of a system.","a":"Input, process, output"},
  {"q":"System that changes data into information.","a":"Information system"},
  {"q":"System where every task is done by hand.","a":"Manual information system"},
  {"q":"Two ways to secure data in a computer system.","a":"Passwords and backups"},
  {"group":"SDLC","q":"First phase of the SDLC.","a":"Identification of requirements"},
  {"q":"Last phase of the SDLC.","a":"Maintenance"},
  {"q":"Person who studies the existing system.","a":"System analyst"},
  {"q":"Method of watching work being done.","a":"Observation"},
  {"q":"Model of the system shown for feedback.","a":"Prototype"},
  {"q":"Gathering method suitable for many users.","a":"Questionnaire"},
  {"group":"Testing and deployment","q":"Testing one part on its own.","a":"Unit testing"},
  {"q":"Testing combined units.","a":"Integration testing"},
  {"q":"Testing by users before approval.","a":"Acceptance testing"},
  {"q":"Old and new systems run together.","a":"Parallel deployment"},
  {"q":"New system tried first in one area.","a":"Pilot deployment"},
  {"q":"New system introduced in stages.","a":"Phased deployment"},
  {"q":"Old system replaced at once.","a":"Direct deployment"},
  {"group":"Models","q":"Linear SDLC model with one stage after another.","a":"Waterfall model"},
  {"q":"Model built in repeated cycles of small portions.","a":"Iterative incremental model"},
 ],
 "experiments": [
  {"group":"Systems","q":"Identify the input, process and output of a school canteen billing system.","a":"Input: items bought and quantities. Process: look up prices and calculate the total. Output: the bill (and updated stock)."},
  {"q":"Give four benefits of a computer based library information system.","a":"Shows whether a book is available and where; bar codes for issue/return; automatic fines; fast searching; lists of defaulters; online reservation; e-books."},
  {"q":"Compare a manual and a computer based information system under speed, storage space and security.","a":"Computer based is faster, needs less physical space and can be secured with passwords and backups; manual is slow, needs large space and records can be lost or damaged."},
  {"group":"SDLC","q":"List the six phases of the SDLC in order.","a":"Identification of requirements, design, coding, testing and debugging, deployment, maintenance."},
  {"q":"Name the five requirement-gathering methods and give a library example of two.","a":"Observation, interviews, questionnaires, document sample collection, prototyping. e.g. observing book issuing; interviewing the librarian; examining library cards."},
  {"q":"Describe the four types of testing in order.","a":"Unit: each part alone. Integration: tested units combined. System: whole system checked with inputs and expected outputs. Acceptance: users try it and approve or ask for changes."},
  {"group":"Deployment","q":"Explain direct and parallel deployment and give one advantage of each.","a":"Direct: old system stopped and new started at once; quick and cheap. Parallel: both run together for a period; safe because the old system is a backup."},
  {"q":"A new island-wide land-registry system is to be introduced. Suggest a deployment method and justify it.","a":"Pilot deployment: install it in one district first; problems can be fixed before spreading to all districts, reducing risk."},
  {"group":"Models","q":"Compare the waterfall and iterative incremental models.","a":"Waterfall: linear, each stage finished before the next, user sees the result only at the end. Iterative incremental: repeated cycles, small parts added each time, user feedback improves each version."},
  {"q":"Give three reasons why a system needs maintenance.","a":"To meet new user requirements, to fix issues found during use, and to add new technology for better efficiency."},
 ],
 "diagrams": [],
}

if __name__ == "__main__":
    out = sys.argv[1]
    ans = sys.argv[2] if len(sys.argv) > 2 else out[:-4] + " - ANSWERS.pdf"
    build(spec, out, ans)
