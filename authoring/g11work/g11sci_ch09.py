# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_paper import build
from mcqkit import Bank

b = Bank(909)
b.group("Temperature")
b.m("Temperature is a measure of the,", "mean kinetic energy of the particles of a body", "total heat in a body", "mass of a body", "volume of a body")
b.m("Touching objects is not a good way to measure temperature because,", "it is not accurate and gives no numerical value", "it is dangerous", "it is too accurate", "objects have no temperature")
b.m("The first thermometer was invented around 1600 AD by,", "Galileo Galilei", "Isaac Newton", "Lord Kelvin", "James Joule")
b.m("In a glass-mercury thermometer, a narrow tube is used so that,", "a small expansion produces a clearly visible rise", "less mercury is needed only", "it does not break", "the mercury freezes")
b.m("Mercury is used in thermometers because it,", "expands uniformly, conducts heat well and is liquid over a wide range", "is cheap and non-toxic", "is colourless", "boils at 100 °C")
b.m("Mercury remains liquid from about,", "-39 °C to 357 °C", "0 °C to 100 °C", "-115 °C to 78 °C", "-273 °C to 0 °C")
b.m("Use of mercury thermometers is declining because mercury is,", "toxic", "expensive", "a poor conductor", "colourless")
b.m("An alcohol thermometer is better for very low temperatures because ethanol,", "freezes at about -115 °C", "boils at 357 °C", "is red in colour naturally", "does not expand")
b.m("Alcohol in thermometers is coloured because pure ethanol is,", "colourless and hard to see", "poisonous", "too dense", "a poor conductor")
b.m("Digital thermometers use,", "an electrical property such as resistance that changes with temperature", "the expansion of mercury", "the expansion of gas only", "colour changes")
b.group("Temperature Scales")
b.m("The two fixed points of the Celsius scale are,", "the melting point of ice and the boiling point of water at 1 atmosphere", "body temperature and room temperature", "absolute zero and 100 °C", "the freezing point of mercury and of alcohol")
b.m("On the Celsius scale, the interval between the fixed points is divided into,", "100 divisions", "180 divisions", "273 divisions", "212 divisions")
b.m("On the Fahrenheit scale, the melting point of ice is,", "32 °F", "0 °F", "100 °F", "212 °F")
b.m("On the Fahrenheit scale, the boiling point of water is,", "212 °F", "100 °F", "180 °F", "373 °F")
b.m("The lowest possible temperature is called,", "absolute zero", "the freezing point", "the fixed point", "the triple point")
b.m("Absolute zero is approximately,", "-273 °C", "0 °C", "-100 °C", "-39 °C")
b.m("The SI unit of temperature is the,", "kelvin (K)", "degree Celsius", "degree Fahrenheit", "joule")
b.m("A temperature difference of 1 K is equal to a difference of,", "1 °C", "273 °C", "1.8 °C", "0 °C")
b.m("To convert a Celsius temperature to kelvin,", "add 273", "subtract 273", "multiply by 273", "divide by 273")
b.m("50 °C in kelvin is,", "323 K", "223 K", "50 K", "373 K")
b.m("373 K in degrees Celsius is,", "100 °C", "373 °C", "646 °C", "0 °C")
b.m("The melting point of ice on the Kelvin scale is about,", "273 K", "0 K", "100 K", "373 K")
b.m("A temperature of 0 K means the particles have,", "no kinetic energy", "maximum kinetic energy", "the kinetic energy of ice", "melted")
b.m("The Kelvin scale was introduced by,", "Lord Kelvin", "Anders Celsius", "Gabriel Fahrenheit", "Galileo")
b.group("Heat")
b.m("Heat is,", "energy transferred because of a temperature difference", "the same as temperature", "a substance", "measured in kelvin")
b.m("The SI unit of heat is the,", "joule", "kelvin", "watt", "degree Celsius")
b.m("Heat flows naturally,", "from a body at higher temperature to one at lower temperature", "from cold to hot", "only through metals", "from low mass to high mass")
b.m("When a hot iron block is placed in cold water, eventually they reach the same temperature. This state is,", "thermal equilibrium", "absolute zero", "latent heat", "convection")
b.m("The scientist who first showed heat to be a form of energy (1798) was,", "Count Rumford (Benjamin Thompson)", "James Joule", "Lord Kelvin", "Galileo")
b.m("Another unit used for heat energy is the,", "calorie", "kelvin", "newton", "pascal")
b.group("Heat Capacity and Specific Heat Capacity")
b.m("Equal amounts of heat are given to water and to coconut oil of equal mass. The temperatures rise by different amounts because,", "they have different specific heat capacities", "they have different masses", "the burners are different", "heat is lost only from oil")
b.m("The heat needed to raise the temperature of an object by one degree is its,", "heat capacity", "specific heat capacity", "latent heat", "temperature")
b.m("The unit of heat capacity is,", "J K^{-1}", "J kg^{-1} K^{-1}", "J kg^{-1}", "K")
b.m("The heat needed to raise the temperature of 1 kg of a substance by 1 K is its,", "specific heat capacity", "heat capacity", "latent heat", "thermal conductivity")
b.m("The unit of specific heat capacity is,", "J kg^{-1} K^{-1}", "J K^{-1}", "J kg^{-1}", "W m^{-1}")
b.m("If the mass of an object of the same material is doubled, its heat capacity,", "doubles", "halves", "stays the same", "becomes zero")
b.m("The heat needed to change the temperature of mass m by θ is,", "Q = mcθ", "Q = mc/θ", "Q = m/cθ", "Q = c/mθ")
b.m("The heat needed to raise 6 kg of copper (c = 400 J kg^{-1} K^{-1}) by 20 K is,", "48 000 J", "2400 J", "120 J", "4800 J")
b.m("The heat needed to raise 2 kg of water (c = 4200 J kg^{-1} K^{-1}) by 10 K is,", "84 000 J", "8400 J", "42 000 J", "21 000 J")
b.m("20 000 J is given to 2 kg of copper (c = 400 J kg^{-1} K^{-1}) at 30 °C. The final temperature is,", "55 °C", "25 °C", "45 °C", "80 °C")
b.m("0.5 kg of aluminium (c = 900 J kg^{-1} K^{-1}) is heated from 30 °C to 50 °C. The heat needed is,", "9000 J", "18 000 J", "4500 J", "900 J")
b.m("The heat needed to raise 2 kg of iron (c = 460 J kg^{-1} K^{-1}) from 25 °C to 65 °C is,", "36 800 J", "18 400 J", "920 J", "46 000 J")
b.m("Water is used in car radiators and hot-water bottles because it has a,", "high specific heat capacity", "low specific heat capacity", "low boiling point", "high density")
b.m("When a vessel and the water in it are heated together, the total heat needed is,", "heat for the vessel + heat for the water", "heat for the water only", "heat for the vessel only", "half of the heat for the water")
b.m("In Q = mcθ, a temperature change of 20 °C is the same as a change of,", "20 K", "293 K", "253 K", "68 K")
b.group("Change of State and Latent Heat")
b.m("The temperature at which a solid turns into a liquid is its,", "melting point", "boiling point", "freezing point of a gas", "dew point")
b.m("For a pure substance, the melting point and freezing point are,", "the same", "different by 100 °C", "unrelated", "always 0 °C")
b.m("Melting and boiling points are normally quoted at a pressure of,", "1 atmosphere", "0 atmosphere", "10 atmospheres", "any pressure")
b.m("While ice is melting at 0 °C, the heat supplied,", "breaks the bonds between molecules without raising the temperature", "raises the temperature", "is lost completely", "makes the ice colder")
b.m("Heat absorbed or released during a change of state without a change in temperature is,", "latent heat", "specific heat capacity", "heat capacity", "radiation")
b.m("Conversion of a solid into a liquid is called,", "fusion", "vaporisation", "condensation", "sublimation")
b.m("The specific latent heat of fusion of ice is,", "3.36 x 10^{5} J kg^{-1}", "4200 J kg^{-1}", "2.26 x 10^{6} J kg^{-1}", "336 J kg^{-1}")
b.m("When water at 0 °C freezes to ice at 0 °C, it,", "releases latent heat", "absorbs latent heat", "gets colder", "gains mass")
b.m("The heat needed to change 1 kg of a liquid at its boiling point into gas is the,", "specific latent heat of vaporisation", "specific latent heat of fusion", "specific heat capacity", "heat capacity")
b.m("Evaporation differs from boiling because evaporation,", "takes place only at the surface and below the boiling point", "takes place throughout the liquid", "needs no heat", "happens only at 100 °C")
b.m("Bubbles form in a boiling liquid because,", "vaporisation takes place inside the liquid", "air is pumped in", "the liquid is evaporating at the surface only", "the liquid is freezing")
b.m("Sweating cools the body because evaporation,", "absorbs latent heat from the skin", "releases heat to the skin", "adds water to the body", "stops conduction")
b.m("Clothes dry slowly on rainy days because,", "the air is already humid so evaporation is slow", "the sun is too strong", "there is too much wind", "water boils faster")
b.m("A steam burn is worse than a burn from boiling water at the same temperature because steam,", "releases latent heat as it condenses on the skin", "is hotter than 100 °C always", "has no latent heat", "is invisible")
b.m("The heat needed to melt 2 kg of ice at 0 °C (L = 3.36 x 10^{5} J kg^{-1}) is,", "6.72 x 10^{5} J", "3.36 x 10^{5} J", "1.68 x 10^{5} J", "8400 J")
b.group("Thermal Expansion")
b.m("The increase in length, area or volume of a substance when heated is,", "thermal expansion", "contraction", "convection", "fusion")
b.m("A heated iron ball no longer passes through a ring it fitted when cold because,", "the ball has expanded", "the ring has expanded more", "the ball has contracted", "iron melts")
b.m("Gaps are left between railway rails to,", "allow for expansion on hot days", "save steel", "drain rain water", "reduce friction")
b.m("Electric and telephone wires are hung loosely between posts so that,", "they can contract in cold weather without breaking", "they look better", "birds can sit on them", "they expand more")
b.m("A tight metal lid on a glass bottle can be loosened by warming it because,", "metal expands more than glass", "glass expands more than metal", "the lid contracts", "the bottle melts")
b.m("Iron rims are fitted to wooden cart wheels by,", "heating the rim so it expands, fitting it, and letting it cool and contract", "cooling the rim", "hammering it cold", "gluing it")
b.m("A bimetallic strip bends when heated because,", "its two metals expand by different amounts", "both metals contract", "it melts", "it becomes magnetic")
b.m("Bimetallic strips are used to control temperature in,", "electric irons and rice cookers", "thermometers only", "batteries", "loudspeakers")
b.m("When a flask of coloured water with a narrow tube is first put in hot water, the liquid level,", "falls slightly, then rises", "rises immediately only", "falls and stays down", "does not change")
b.m("The initial fall of the liquid level in that activity is because,", "the glass flask expands first", "the liquid contracts", "the liquid evaporates", "air enters")
b.m("A balloon on an empty bottle inflates when the bottle is placed in hot water because,", "the air inside expands", "the balloon is heated directly", "water enters the balloon", "air contracts")
b.m("Two stuck glasses (one inside the other) are separated by,", "putting cold water in the inner glass and the outer glass in warm water", "putting both in hot water", "putting both in ice", "hitting them")
b.group("Heat Transfer")
b.m("The three methods of heat transfer are,", "conduction, convection and radiation", "evaporation, condensation and boiling", "melting, freezing and boiling", "reflection, refraction and dispersion")
b.m("The main method of heat transfer through solids is,", "conduction", "convection", "radiation", "evaporation")
b.m("Metals are good conductors of heat mainly because they have,", "free electrons", "large atoms", "high density only", "no atoms")
b.m("Which group contains only good conductors of heat?", "silver, copper, aluminium", "wood, plastic, wool", "copper, wood, clay", "asbestos, iron, plastic")
b.m("Which is a heat insulator?", "wool", "copper", "silver", "aluminium")
b.m("A bird fluffs its feathers in cold weather to,", "trap air, a poor conductor, to reduce heat loss", "fly faster", "absorb more radiation only", "cool down")
b.m("Seals living in cold water are protected from heat loss by,", "a thick layer of fat (blubber)", "thin skin", "metal scales", "feathers")
b.m("Heat transfer in liquids and gases by the movement of the heated fluid is,", "convection", "conduction", "radiation", "evaporation")
b.m("A purple crystal at the bottom of a beaker of water heated below shows coloured water,", "rising above the heated region (convection current)", "spreading only sideways", "sinking", "not moving")
b.m("In convection, heated fluid rises because it,", "expands and becomes less dense", "becomes more dense", "loses mass", "freezes")
b.m("During the day, the land heats faster than the sea and air rises over the land. The wind then blows,", "from the sea to the land (sea breeze)", "from the land to the sea", "upwards only", "nowhere")
b.m("At night, a land breeze blows,", "from the land towards the sea", "from the sea to the land", "vertically", "only in deserts")
b.m("The method of heat transfer that does not need a medium is,", "radiation", "conduction", "convection", "evaporation")
b.m("Heat from the sun reaches the earth by,", "radiation", "conduction", "convection", "evaporation")
b.m("Which surface absorbs thermal radiation best?", "dull black", "shiny silver", "polished white", "mirror")
b.m("Which surface reflects thermal radiation best?", "shiny polished", "dull black", "rough dark", "matt black")
b.m("Cooking pots are often black underneath so that they,", "absorb more heat", "reflect more heat", "look clean", "conduct less")
b.m("People wear white clothes in hot weather because white,", "reflects most heat radiation", "absorbs most heat radiation", "is a good conductor", "produces convection")
b.m("The inner walls of a thermos flask are silvered to reduce heat transfer by,", "radiation", "conduction", "convection", "evaporation")
b.m("The vacuum between the double walls of a thermos flask reduces heat transfer by,", "conduction and convection", "radiation only", "evaporation only", "reflection")
b.m("The stopper of a thermos flask reduces heat loss by,", "convection and evaporation (and conduction, being an insulator)", "radiation only", "reflection", "absorption")
b.m("A thermos flask can be used to,", "keep hot things hot and cold things cold", "heat food", "cool food quickly", "make ice")

b.group("Mixed Questions")
b.m("The temperature of the air was recorded as lowest in Nuwara Eliya and highest in Trincomalee. The quantity being compared is,", "temperature", "heat", "latent heat", "specific heat capacity")
b.m("Two bodies at the same temperature are placed in contact. Heat will,", "not flow between them", "flow from the larger to the smaller", "flow from the smaller to the larger", "flow continuously")
b.m("Which has the greater heat capacity?", "a bucket of water at 30 °C", "a cup of water at 30 °C", "both are equal", "cannot say")
b.m("A 0.4 kg glass vessel (c = 840 J kg^{-1} K^{-1}) is heated by 10 K. The heat absorbed is,", "3360 J", "840 J", "8400 J", "336 J")
b.m("A metal spoon in a hot cup of tea gets warm at the handle by,", "conduction", "convection", "radiation", "evaporation")
b.m("The hand held above a fire (not in the smoke) is warmed mainly by,", "radiation", "conduction", "convection only", "evaporation")
b.m("Water is a,", "poor conductor of heat", "good conductor of heat like metals", "perfect insulator", "superconductor")

spec = {
 "book": "Grade 11 Science — Part II",
 "chapter": "Chapter 9: Heat",
 "strands": "Physics",
 "note": "Covers 9.1–9.5: temperature and thermometers; Celsius, Fahrenheit and Kelvin scales; heat, heat capacity, specific heat capacity and Q = mcθ; change of state and latent heat; thermal expansion of solids, liquids and gases and its applications; conduction, convection and radiation.",
 "exp_title": "NUMERICAL PROBLEMS & ACTIVITIES",
 "exp_title_short": "Numerical Problems & Activities",
 "exp_instr": "Show your working. c(water) = 4200 J kg^{-1} K^{-1}; specific latent heat of fusion of ice = 3.36 x 10^{5} J kg^{-1}.",
 "mcqs": b.items,
 "oneword": [
  {"group":"Temperature","q":"Instrument used to measure temperature.","a":"Thermometer"},
  {"q":"Lowest possible temperature.","a":"Absolute zero (-273 °C or 0 K)"},
  {"q":"SI unit of temperature.","a":"Kelvin (K)"},
  {"q":"Melting point of ice in kelvin.","a":"273 K"},
  {"q":"Boiling point of water on the Fahrenheit scale.","a":"212 °F"},
  {"q":"Liquid used in thermometers for very low temperatures.","a":"Alcohol (ethanol)"},
  {"group":"Heat","q":"SI unit of heat.","a":"Joule (J)"},
  {"q":"State in which two bodies in contact have the same temperature.","a":"Thermal equilibrium"},
  {"q":"Heat needed to raise 1 kg of a substance by 1 K.","a":"Specific heat capacity"},
  {"q":"Heat absorbed during a change of state at constant temperature.","a":"Latent heat"},
  {"q":"Conversion of a solid into a liquid.","a":"Fusion"},
  {"q":"Vaporisation at the surface below the boiling point.","a":"Evaporation"},
  {"group":"Expansion and transfer","q":"Strip of two metals that bends when heated.","a":"Bimetallic strip"},
  {"q":"Heat transfer through solids by particle collisions.","a":"Conduction"},
  {"q":"Heat transfer by movement of a fluid.","a":"Convection"},
  {"q":"Heat transfer that needs no medium.","a":"Radiation"},
  {"q":"Daytime wind from the sea to the land.","a":"Sea breeze"},
  {"q":"Surface that absorbs radiation best.","a":"Dull black surface"},
  {"q":"Flask that keeps liquids hot or cold.","a":"Thermos (vacuum) flask"},
  {"q":"Particles that make metals good conductors.","a":"Free electrons"},
 ],
 "experiments": [
  {"group":"Numerical problems","q":"Convert (a) 27 °C to kelvin, (b) 250 K to °C.","a":"(a) 27 + 273 = 300 K. (b) 250 - 273 = -23 °C."},
  {"q":"Find the heat needed to raise the temperature of 3 kg of water from 20 °C to 70 °C.","a":"Q = mcθ = 3 x 4200 x 50 = 630 000 J"},
  {"q":"14 400 J is given to 0.8 kg of aluminium (c = 900 J kg^{-1} K^{-1}) at 30 °C. Find its final temperature.","a":"θ = Q/(mc) = 14 400/(0.8 x 900) = 20 °C; final = 30 + 20 = 50 °C"},
  {"q":"A 600 g copper vessel contains 1 kg of water at 25 °C. Find the heat needed to bring them to 100 °C (c copper = 400, c water = 4200 J kg^{-1} K^{-1}).","a":"Vessel: 0.6 x 400 x 75 = 18 000 J; water: 1 x 4200 x 75 = 315 000 J; total = 333 000 J"},
  {"q":"Find the heat needed to melt 0.5 kg of ice at 0 °C.","a":"Q = mL = 0.5 x 3.36 x 10^{5} = 1.68 x 10^{5} J"},
  {"group":"Activities","q":"Describe an activity to show that equal masses of water and coconut oil have different specific heat capacities.","a":"Heat equal masses in identical beakers with identical burners for the same time; measure the temperature rises. The oil's temperature rises more, so it needs less heat per kg per degree: a lower specific heat capacity."},
  {"q":"Describe the ball-and-ring experiment and what it shows.","a":"The cold ball passes through the ring; after heating it does not pass; after cooling it passes again. Solids expand when heated and contract when cooled."},
  {"q":"Explain how a bimetallic strip switches off an electric iron when it gets too hot.","a":"The two metals expand by different amounts, so the strip bends away from the contact as it heats, breaking the circuit; on cooling it straightens and reconnects."},
  {"q":"Explain the formation of a sea breeze.","a":"By day the land heats faster than the sea; air over the land warms, expands and rises; cooler air from the sea moves in to replace it: sea breeze (convection)."},
  {"q":"Name the parts of a thermos flask that reduce conduction, convection and radiation.","a":"Vacuum between double walls: conduction and convection. Silvered walls: radiation. Insulating stopper: conduction, convection and evaporation."},
 ],
 "diagrams": [],
}

if __name__ == "__main__":
    out = sys.argv[1]
    ans = sys.argv[2] if len(sys.argv) > 2 else out[:-4] + " - ANSWERS.pdf"
    build(spec, out, ans)
