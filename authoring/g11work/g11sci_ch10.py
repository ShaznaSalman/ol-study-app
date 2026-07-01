# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_paper import build
from mcqkit import Bank

b = Bank(1010)
b.group("Electric Power")
b.m("Power is,", "the rate of doing work or of using energy", "the total energy used", "the current in a circuit", "the voltage across a device")
b.m("The power of an electric appliance working at voltage V and drawing current I is,", "P = VI", "P = V/I", "P = I/V", "P = V + I")
b.m("The unit of electric power is the,", "watt (W)", "joule (J)", "ampere (A)", "volt (V)")
b.m("1 watt is equal to,", "1 joule per second", "1 joule per hour", "1 volt per ampere", "1 kilowatt hour")
b.m("A bulb across 12 V draws 2 A. Its power is,", "24 W", "6 W", "14 W", "0.17 W")
b.m("A 2000 W oven works on 230 V. The current it draws is about,", "8.7 A", "460 A", "0.115 A", "2230 A")
b.m("A 6 V bicycle lamp draws 0.6 A. Its power is,", "3.6 W", "10 W", "0.1 W", "6.6 W")
b.m("A torch bulb is rated 2.5 V, 0.3 A. Its power is,", "0.75 W", "8.3 W", "2.8 W", "0.12 W")
b.m("A 750 W water pump runs on 230 V. The current it draws is about,", "3.3 A", "172 A", "0.31 A", "980 A")
b.m("In the heating element of an electric oven, electrical energy is converted,", "only into heat", "into light only", "into sound and light", "into kinetic energy")
b.m("In a motor, besides kinetic energy, part of the electrical energy becomes,", "heat (and sound)", "light only", "chemical energy only", "nuclear energy")
b.group("Electrical Energy")
b.m("The energy used by an appliance of power P in time t is,", "E = Pt", "E = P/t", "E = t/P", "E = P + t")
b.m("Since P = VI, the energy used is also,", "E = VIt", "E = V/It", "E = VI/t", "E = V + I + t")
b.m("With P in watts and t in seconds, energy is in,", "joules", "kilowatt hours", "watts", "amperes")
b.m("A 50 W headlamp used for 1.5 hours uses,", "270 000 J", "75 J", "4500 J", "750 000 J")
b.m("A 6 V lamp drawing 0.6 A for 5 minutes uses,", "1080 J", "18 J", "3.6 J", "108 J")
b.m("A 12 V motorcycle bulb drawing 2 A for 10 minutes uses,", "14 400 J", "240 J", "1440 J", "24 J")
b.m("Two 50 W headlamps and two 10 W rear lamps are on for half an hour. The energy used is,", "216 000 J", "120 J", "60 Wh only", "432 000 J")
b.m("The total energy used by an appliance depends on its power and,", "the time it is used", "its colour", "its mass", "the length of its plug")
b.group("Efficiency and Saving Energy")
b.m("For the same light, which type of bulb uses the least power?", "LED bulb", "filament bulb", "fluorescent tube", "halogen lamp")
b.m("LED bulbs are not yet widely used in Sri Lanka mainly because of their,", "high initial cost", "short life", "high power use", "poor light")
b.m("If 40% of the energy supplied to an appliance is lost as heat, its efficiency is,", "60%", "40%", "100%", "140%")
b.m("The most efficient way to heat water among these is,", "an immersion heater", "a coil cooker with an open pan", "an old coil hot plate", "a ceiling fan")
b.m("A microwave oven is efficient because,", "heat is produced inside the food", "it heats the air of the kitchen", "it has a large coil", "it uses gas")
b.m("An induction cooker heats,", "only the bottom of the cooking pot by a changing magnetic field", "the air around the pot", "the cooker surface first", "using a flame")
b.m("LED-lit LCD televisions compared with cathode-ray-tube televisions use,", "much less power", "more power", "the same power", "no power")
b.m("For cooling a room, the more efficient choice is usually,", "a table fan", "a ceiling fan", "an electric heater", "a filament bulb")
b.m("Ironing all the week's clothes at once saves electricity because,", "energy for heating up the iron is used only once", "the iron becomes more powerful", "less water is needed", "fuses do not blow")
b.m("Which habit saves electricity?", "switching off unwanted lights", "leaving the TV on standby all night", "using filament bulbs", "opening the fridge often")
b.m("Using the most efficient devices helps to,", "reduce the future energy crisis", "increase electricity bills", "make appliances heavier", "raise the mains voltage")
b.group("The National Grid")
b.m("For transmission across the country, generated electricity is stepped up to,", "132 kV or 220 kV", "230 V", "12 V", "11 V")
b.m("The device that raises voltage for transmission is a,", "step-up transformer", "step-down transformer", "fuse", "rectifier")
b.m("The voltage supplied to Sri Lankan homes is,", "230 V", "110 V", "11 kV", "33 kV")
b.m("Mains electricity in Sri Lanka is,", "alternating current at 50 Hz", "direct current", "alternating current at 60 Hz", "direct current at 230 V")
b.m("Electricity enters a house through two wires called,", "live and neutral", "earth and live", "positive and negative", "red and green")
b.group("Domestic Circuit Components")
b.m("The first device the supply passes through, which disconnects it if more than about 40 A flows, is the,", "overload circuit breaker (service fuse)", "RCCB", "MCB", "switch")
b.m("A fuse wire is made of an alloy of,", "lead and tin", "copper and zinc", "iron and nickel", "aluminium and copper")
b.m("A fuse works because when too much current flows,", "the fuse wire heats up and melts", "it becomes magnetic", "it stores charge", "it cools down")
b.m("The electricity meter records energy in,", "kilowatt hours (kWh)", "joules", "watts", "amperes")
b.m("The overload circuit breaker and the electricity meter belong to,", "the electricity supplier", "the householder", "the electrician", "the RCCB")
b.m("The isolator (main switch) can disconnect,", "both the live and neutral wires (double pole)", "only the neutral wire", "only the earth wire", "only one room")
b.m("The isolator allows a maximum current of about,", "30 A", "6 A", "13 A", "100 A")
b.m("The device that protects people from electric shock by detecting leakage current is the,", "RCCB (trip switch)", "MCB", "fuse", "meter")
b.m("An RCCB trips when the leakage current to earth is about,", "35 mA", "35 A", "350 A", "3.5 A")
b.m("The RCCB works on the principle of,", "electromagnetic induction", "the heating effect only", "chemical effect", "static electricity")
b.m("The maximum current of a lighting circuit is limited to,", "6 A", "13 A", "30 A", "40 A")
b.m("Plug (socket) circuits for kitchens are rated for about,", "13 A", "6 A", "1 A", "30 A")
b.m("If too much current flows in one circuit, the MCB,", "switches off that circuit only", "switches off the whole town", "increases the voltage", "does nothing")
b.m("MCBs and fuses protect against,", "overheating of cables and fires due to excess current", "electric shock to people", "lightning", "low voltage")
b.m("In older circuits, a lighting circuit was protected by a,", "5 A fuse", "30 A fuse", "40 A fuse", "1 A fuse")
b.m("A unit containing the isolator, RCCB and MCBs together is called a,", "consumer unit", "transformer", "meter", "plug top")
b.m("Fuses and switches must always be connected in the,", "live wire", "neutral wire", "earth wire", "any wire")
b.group("Live, Neutral and Earth")
b.m("The neutral wire is,", "earthed near the transformer and at about zero potential", "at 230 V", "not connected", "used only for lights")
b.m("A current of about 100 mA through the body,", "can cause death", "is harmless", "is too small to feel", "charges the body")
b.m("A current of about 50 mA through the body is,", "a major electric shock", "unnoticeable", "a safe current", "a short circuit")
b.m("The colour of the live wire insulation (new code) is,", "brown", "blue", "green", "black")
b.m("The colour of the neutral wire insulation (new code) is,", "blue", "brown", "red", "green")
b.m("The earth wire is coloured,", "green (or green and yellow)", "blue", "brown", "black")
b.m("In the old colour code, live and neutral were,", "red and black", "blue and brown", "green and yellow", "white and black")
b.m("The large (top) pin of a three-pin plug is connected to,", "the earth wire and the metal case of the appliance", "the live wire", "the neutral wire", "the fuse only")
b.m("Three-pin plugs are used for metal-cased appliances so that,", "a leakage current flows to earth and trips the RCCB", "the appliance uses less power", "the appliance looks better", "the voltage is lower")
b.m("Two-pin plugs can be used for appliances with,", "plastic (double insulated) covers", "metal cases", "high power", "no switches")
b.m("Bulbs and sockets in a house are connected,", "in parallel", "in series", "one at a time", "through the earth wire")
b.m("Because switches are in the live wire, touching a bulb holder with the switch off,", "does not give a shock", "always gives a shock", "blows the fuse", "trips the meter")
b.m("A cable with a cross-section of 1 mm^{2} is used for currents of about,", "5 A to 6 A", "13 A to 15 A", "30 A", "40 A")
b.m("A ring circuit for sockets allows thinner cables because,", "each socket receives current through two paths", "it carries less voltage", "it uses DC", "it has no fuse")
b.group("Safety")
b.m("After a trip, the correct order is,", "switch off the overload breaker, reset the RCCB or MCB, then switch on the breaker", "push all switches up at once", "replace the fuse with a nail", "leave it off")
b.m("Which is a safe practice?", "standing on a rubber mat while ironing", "touching switches with wet hands", "inserting wires directly into sockets", "connecting many heaters to one multi-plug")
b.m("Before changing a bulb in a bathroom you should,", "switch off the main switch or breaker", "wet your hands", "stand on a metal stool", "leave the switch on")
b.m("During heavy lightning, it is advisable to,", "unplug radios and televisions", "use all appliances", "touch the metal taps", "stand under a tree")
b.m("The RCCB should be tested every few days by,", "pressing its test button", "pulling the main cable", "pouring water on it", "removing the fuse")
b.m("In case of an electrical fire, first,", "disconnect the supply at the main switch", "pour water on the live wires", "open all windows", "touch the burning cable")
b.m("RCCBs do NOT give assured protection against,", "lightning damage", "earth leakage", "electric shock", "a 35 mA leak")
b.group("Kilowatt Hours")
b.m("One kilowatt hour is the energy used by,", "a 1 kW appliance in one hour", "a 1 W appliance in one second", "a 1 kW appliance in one second", "a 1 W appliance in one hour")
b.m("1 kWh is equal to,", "3 600 000 J", "1000 J", "3600 J", "60 000 J")
b.m("One 'unit' on the electricity bill is,", "1 kWh", "1 J", "1 W", "1 kW")
b.m("A 1500 W heater used for half an hour uses,", "0.75 kWh", "750 kWh", "3 kWh", "1.5 kWh")
b.m("Four 100 W bulbs used for 3 hours a day use per day,", "1.2 kWh", "12 kWh", "0.3 kWh", "300 kWh")
b.m("Four 100 W bulbs for 3 h and five 60 W bulbs for 4 h daily use in 30 days,", "72 kWh", "2.4 kWh", "720 kWh", "24 kWh")
b.m("A 2 kW kettle used for 15 minutes uses,", "0.5 kWh", "30 kWh", "2 kWh", "8 kWh")
b.m("A 40 W bulb left on for 25 hours uses,", "1 kWh", "40 kWh", "0.4 kWh", "10 kWh")
b.m("If 60 units cost Rs. 7.50 each and the next 30 cost Rs. 10.00 each, the bill for 75 units is,", "Rs. 600", "Rs. 750", "Rs. 562.50", "Rs. 450")
b.m("Joules are not used on electricity bills because,", "the numbers would be very large", "joules cannot measure electricity", "meters cannot count joules", "joules are too large")
b.m("Which appliance uses the most energy if each is used for 1 hour?", "a 2000 W heater", "a 60 W bulb", "a 100 W TV", "a 10 W LED")
b.m("An appliance rated 230 V, 1150 W has a current of,", "5 A", "0.2 A", "264 A", "50 A")
b.m("Which fuse rating suits a 230 V, 2300 W heater?", "13 A", "3 A", "5 A", "1 A")
b.m("The maximum power that a 6 A lighting circuit at 230 V can supply is about,", "1380 W", "6 W", "230 W", "38 W")
b.m("A 13 A socket at 230 V can safely supply up to about,", "3000 W", "300 W", "13 W", "30 000 W")
b.m("Connecting too many appliances to one socket with a multi-plug may,", "draw too much current and overheat the cable", "reduce the current", "lower the bill", "protect the appliances")
b.m("Using a 30 A fuse wire in a 6 A lighting circuit is dangerous because,", "the cable may overheat before the fuse melts", "the bulbs will be dimmer", "the meter will stop", "the RCCB will be damaged")
b.m("A short circuit happens when,", "live and neutral touch, giving a very large current", "a switch is turned off", "a bulb is removed", "the meter is read")
b.m("An appliance that changes electrical energy mainly into kinetic energy is a,", "fan", "kettle", "filament bulb", "toaster")
b.m("An appliance that changes electrical energy mainly into heat is a,", "rice cooker", "fan", "radio", "drill")
b.m("The power rating of an appliance is printed on its,", "label (rating plate)", "plug", "cable", "fuse")

b.group("Mixed Questions")
b.m("A 100 W bulb and a 60 W bulb are both on for 10 hours. Together they use,", "1.6 kWh", "160 kWh", "16 kWh", "0.16 kWh")
b.m("An electric iron draws 4 A from the 230 V mains. Its power is,", "920 W", "57.5 W", "234 W", "0.017 W")
b.m("Which device must be reset by lifting its lever after it trips?", "an MCB or RCCB", "a fuse wire", "a bulb", "the meter")
b.m("Replacing blown fuse wires is inconvenient, so modern circuits use,", "MCBs", "thicker fuse wires", "no protection", "nails")
b.m("The energy used by a 5 W LED bulb in 200 hours is,", "1 kWh", "5 kWh", "0.2 kWh", "40 kWh")
b.m("A device that converts electrical energy mainly into light and some heat is a,", "bulb", "fan", "kettle", "motor")
b.m("Which statement about the earth wire is correct?", "normally it carries no current", "it always carries the full current", "it is at 230 V", "it is connected to the switch")

spec = {
 "book": "Grade 11 Science — Part II",
 "chapter": "Chapter 10: Power and Energy of Electric Appliances",
 "strands": "Physics",
 "note": "Covers 10.1–10.5: electric power P = VI; electrical energy E = Pt = VIt; efficiency and saving energy; the national grid; domestic circuit components (overload breaker, meter, isolator, RCCB, MCBs, fuses, switches, sockets, wiring colours) and safety; energy in kilowatt hours and electricity bills.",
 "exp_title": "NUMERICAL PROBLEMS & ACTIVITIES",
 "exp_title_short": "Numerical Problems & Activities",
 "exp_instr": "Show your working. Mains voltage = 230 V; 1 kWh = 3.6 x 10^{6} J.",
 "mcqs": b.items,
 "oneword": [
  {"group":"Power and energy","q":"Unit of power.","a":"Watt (W)"},
  {"q":"Equation linking power, voltage and current.","a":"P = VI"},
  {"q":"Equation for electrical energy in terms of P and t.","a":"E = Pt"},
  {"q":"Commercial unit of electrical energy.","a":"Kilowatt hour (kWh)"},
  {"q":"Number of joules in 1 kWh.","a":"3 600 000 J (3.6 x 10^{6} J)"},
  {"q":"Most efficient type of bulb for lighting.","a":"LED bulb"},
  {"q":"Mains voltage in Sri Lanka.","a":"230 V"},
  {"q":"Frequency of the mains supply.","a":"50 Hz"},
  {"group":"Domestic circuit","q":"Device that protects people from electric shock.","a":"RCCB (trip switch)"},
  {"q":"Device that switches off one circuit when overloaded.","a":"Miniature circuit breaker (MCB)"},
  {"q":"Double-pole switch that disconnects the whole house.","a":"Isolator (main switch)"},
  {"q":"Alloy used for fuse wire.","a":"Lead and tin"},
  {"q":"Maximum current of a lighting circuit.","a":"6 A"},
  {"q":"Maximum current of a socket (plug) circuit.","a":"13 A"},
  {"q":"Colour of the live wire (new code).","a":"Brown"},
  {"q":"Colour of the neutral wire (new code).","a":"Blue"},
  {"q":"Colour of the earth wire.","a":"Green (green and yellow)"},
  {"q":"Wire to which switches and fuses must be connected.","a":"Live wire"},
  {"q":"Way bulbs and sockets are connected in a house.","a":"In parallel"},
  {"q":"Unit containing isolator, RCCB and MCBs.","a":"Consumer unit"},
 ],
 "experiments": [
  {"group":"Numerical problems","q":"A 750 W pump runs on 230 V. Find the current and the energy used in 2 hours (in kWh).","a":"I = P/V = 750/230 = 3.26 A; E = 0.75 kW x 2 h = 1.5 kWh"},
  {"q":"A torch bulb is rated 2.5 V, 0.3 A. Find its power. If it is 42% efficient at producing light, what happens to the rest?","a":"P = 2.5 x 0.3 = 0.75 W; 58% of the energy is wasted as heat."},
  {"q":"Two 50 W headlamps and two 10 W tail lamps are on for half an hour. Find the energy used in joules.","a":"Total power = 120 W; t = 1800 s; E = 120 x 1800 = 216 000 J"},
  {"q":"Convert 1 kWh into joules.","a":"1 kWh = 1000 W x 3600 s = 3 600 000 J"},
  {"q":"A 1500 W water heater is used 30 minutes daily, three 40 W bulbs 3 hours daily and two 60 W bulbs 2 hours daily. Find the units used in 30 days.","a":"Heater 0.75 kWh + bulbs 0.36 kWh + 0.24 kWh = 1.35 kWh per day; 30 days = 40.5 kWh (units)"},
  {"q":"First 60 units cost Rs. 7.50 each and the next 30 units Rs. 10.00 each. Find the bill for 75 units.","a":"60 x 7.50 = Rs. 450; 15 x 10.00 = Rs. 150; total Rs. 600"},
  {"group":"Domestic wiring","q":"Name the protective devices in a domestic circuit and the protection each gives.","a":"RCCB: protects people from electric shock (earth leakage) and very large currents. MCBs or fuses: protect cables from overheating and fire when a circuit draws too much current."},
  {"q":"Why are switches and fuses always connected in the live wire?","a":"So that when the switch is off or the fuse blows, the appliance is disconnected from the 230 V live wire and is safe to touch."},
  {"q":"Explain why metal-cased appliances use three-pin plugs.","a":"The earth pin connects the metal case to earth; if the live wire touches the case, current flows to earth and the RCCB trips, preventing a shock."},
  {"q":"An appliance is switched on and the circuit is disconnected. Give two possible reasons.","a":"A short circuit or earth leakage in the appliance (RCCB trips), or the circuit is overloaded so the MCB or fuse cuts off."},
 ],
 "diagrams": [],
}

if __name__ == "__main__":
    out = sys.argv[1]
    ans = sys.argv[2] if len(sys.argv) > 2 else out[:-4] + " - ANSWERS.pdf"
    build(spec, out, ans)
