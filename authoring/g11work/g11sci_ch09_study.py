# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_study import build_notes_twocol
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', 'figs_g11c9') + '/'
meta = {"book": "Grade 11 Science — Part II", "chapter": "Chapter 9: Heat", "strands": "Physics"}
intro = ("**[[Temperature]]** measures the mean kinetic energy of particles; **[[heat]]** is energy that flows because of a temperature difference, "
         "from hot to cold, until **thermal equilibrium**.")
sections = [
 {"heading": "1. Thermometers and Scales", "points": [
   "First thermometer: **Galileo** (about 1600). **Mercury**: uniform expansion, good conductor, liquid -39 to 357 °C, but toxic. **Alcohol**: freezes at -115 °C, coloured. **Digital**: resistance changes.",
   "**Celsius**: ice 0 °C, steam 100 °C (100 divisions). **Fahrenheit**: 32 °F and 212 °F (180 divisions).",
   "**Absolute zero** = -273 °C = 0 K (particles have no kinetic energy). SI unit: **kelvin**; 1 K = 1 °C step.",
 ],
  "equations": [{"lhs": "T (K)", "rhs": "θ (°C) + 273"}]},
 {"heading": "2. Heat Capacity", "points": [
   "Heat unit: **joule** (also calorie). Rumford (1798) and Joule showed heat is energy.",
   "**Heat capacity (C)**: heat per 1 K rise of an object, J K^{-1}; proportional to mass.",
   "**[[Specific heat capacity]] (c)**: heat per kg per K, J kg^{-1} K^{-1}; water 4200, aluminium 900, iron 460, copper 400.",
   "Example: 2 kg water by 10 K → Q = 2 × 4200 × 10 = **84 000 J**. Vessel + water: add both heats.",
 ],
  "equations": [{"lhs": "Q", "rhs": "m c θ"}]},
 {"heading": "3. Change of State and Latent Heat", "points": [
   "Melting point = freezing point; quoted at **1 atmosphere**; boiling point depends on pressure.",
   "During a change of state the temperature stays **constant**; the heat (**[[latent heat]]**) breaks bonds between particles.",
   "**Specific latent heat of fusion** of ice = **3.36 × 10^{5} J kg^{-1}**; freezing releases the same heat.",
   "**Evaporation**: at the surface, below the boiling point; **boiling**: throughout the liquid (bubbles). Sweating cools by evaporation.",
 ],
  "equations": [{"lhs": "Q", "rhs": "m L"}],
  "images": [(FIG + "g11c9_curve.png", "Heating curve of ice to steam")]},
 {"heading": "4. Thermal Expansion", "points": [
   "Solids, liquids and gases **expand** when heated and **contract** when cooled.",
   "Uses and precautions: gaps in **railway rails**, slack **wires**, hot iron **rims** on cart wheels, loosening a metal **lid** with warm water.",
   "**Bimetallic strip**: two metals expand unequally and bend → thermostats in irons and rice cookers.",
   "Liquid in a flask: level first **falls** (glass expands) then **rises** (liquid expands more). Balloon on a heated bottle inflates (air expands).",
 ]},
 {"heading": "5. Heat Transfer", "points": [
   "**[[Conduction]]**: mainly in solids by particle collisions; metals are good conductors (**free electrons**). Insulators: wood, plastic, wool, air.",
   "**[[Convection]]**: fluids; heated fluid expands, becomes less dense and rises. **Sea breeze** (day, sea → land) and **land breeze** (night).",
   "**[[Radiation]]**: electromagnetic waves, **no medium needed** (sun's heat). Dull black surfaces absorb and emit best; shiny and white surfaces reflect.",
   "**Thermos flask**: vacuum (stops conduction and convection), silvered walls (reduce radiation), insulating stopper.",
 ],
  "images": [(FIG + "g11c9_flask.png", "Structure of a thermos flask")]},
]
if __name__ == "__main__":
    build_notes_twocol(meta, intro, sections, sys.argv[1])
