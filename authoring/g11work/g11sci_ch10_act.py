# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_activities_rich

meta = {"book": "Grade 11 Science — Part II", "chapter": "Chapter 10: Power and Energy of Electric Appliances", "strands": "Physics"}

activities = [
 {"title": "Survey of Household Appliances and their Power",
  "aim": "To find the power ratings of home appliances and estimate the energy they use.",
  "materials": ["home electric appliances", "their rating labels or instruction sheets", "notebook"],
  "steps": ["With an adult, read the power rating (W) on each appliance.",
            "Estimate how many hours each is used per day.",
            "Calculate the daily energy in kWh = power (kW) x time (h) and the monthly total."],
  "observation": "Heating appliances (kettle, iron, heater, oven) have the highest ratings; LED bulbs and phone chargers the lowest.",
  "conclusion": "Energy used depends on power and time; reducing the use of high-power appliances saves the most electricity.",
  "setup": "conductivity"},
 {"title": "Reading the Electricity Meter",
  "aim": "To measure the electrical energy used by a home in a week.",
  "materials": ["the house electricity meter", "notebook"],
  "steps": ["Record the meter reading at the same time on two days one week apart.",
            "Subtract to find the units (kWh) used.",
            "Compare with the electricity bill rates to estimate the cost."],
  "observation": "The difference in readings gives the number of units used in the week.",
  "conclusion": "The meter measures energy in kilowatt hours; 1 unit = 1 kWh = 3.6 x 10^{6} J.",
  "setup": "conductivity"},
 {"title": "Identifying Parts of a Domestic Circuit (Teacher Demonstration)",
  "aim": "To identify the components of a domestic circuit and their purposes.",
  "materials": ["a consumer unit or display board with isolator, RCCB and MCBs", "three-pin plug and socket", "cables of different colours"],
  "steps": ["Identify the isolator, RCCB and MCBs and note their current ratings.",
            "Press the RCCB test button and observe (teacher).",
            "Examine a three-pin plug and identify the live, neutral and earth terminals by colour."],
  "observation": "The RCCB switches off when tested; the earth pin is the largest; live is brown, neutral blue, earth green.",
  "conclusion": "Each device has a protective role: RCCB for people, MCBs for cables; the earth wire carries leakage current safely to earth.",
  "setup": "conductivity"},
]

if __name__ == "__main__":
    build_activities_rich(meta, activities, sys.argv[1])
