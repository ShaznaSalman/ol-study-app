# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_paper import build
from mcqkit import Bank

b = Bank(1111)
b.group("Conductors, Insulators and Semiconductors")
b.m("Which group contains only electrical conductors?", "copper, aluminium, iron", "ebonite, glass, plastic", "copper, polythene, wood", "asbestos, silver, glass")
b.m("Metals conduct electricity because,", "their outer electrons are free to move", "they have no electrons", "their atoms are charged", "they contain holes only")
b.m("Materials that conduct only a small amount of electricity, such as silicon and germanium, are,", "semiconductors", "insulators", "superconductors", "electrolytes")
b.m("Silicon and germanium belong to group,", "IV", "III", "V", "I")
b.m("In a silicon crystal, each atom forms covalent bonds with,", "four neighbouring atoms", "two neighbouring atoms", "eight neighbouring atoms", "no atoms")
b.m("At 0 K a pure silicon crystal,", "has all bonds complete and no free carriers", "conducts very well", "has many holes", "melts")
b.m("When a bond breaks in a semiconductor at room temperature, a free electron and a,", "hole are produced", "proton are produced", "neutron are produced", "photon are produced")
b.m("A hole behaves like a,", "positive charge", "negative charge", "neutral particle", "magnetic pole")
b.m("In a semiconductor, the charge carriers are,", "both electrons and holes", "electrons only", "holes only", "ions")
b.m("In metallic conductors, the charge carriers are,", "free electrons", "holes", "ions", "protons")
b.m("In a pure (intrinsic) semiconductor, the number of free electrons is,", "equal to the number of holes", "greater than the number of holes", "less than the number of holes", "zero at room temperature")
b.m("When the temperature of a metal rises, its resistance,", "increases", "decreases", "stays the same", "becomes zero")
b.m("When the temperature of a semiconductor rises, its conductivity,", "increases", "decreases", "stays the same", "becomes zero")
b.m("A pure semiconductor such as crystalline silicon is called,", "intrinsic", "extrinsic", "n-type", "p-type")
b.group("Doping: n-type and p-type")
b.m("Adding a tiny amount of another element to a semiconductor to increase its conductivity is,", "doping", "rectification", "biasing", "smoothing")
b.m("Doping silicon with phosphorus (group V) gives,", "an n-type semiconductor", "a p-type semiconductor", "an insulator", "an intrinsic semiconductor")
b.m("Doping silicon with boron (group III) gives,", "a p-type semiconductor", "an n-type semiconductor", "a metal", "a superconductor")
b.m("In n-type semiconductors the majority carriers are,", "electrons", "holes", "protons", "ions")
b.m("In p-type semiconductors the majority carriers are,", "holes", "electrons", "neutrons", "ions")
b.m("Group V atoms such as arsenic and antimony used in doping are called,", "donor atoms", "acceptor atoms", "carrier atoms", "intrinsic atoms")
b.m("Group III atoms such as aluminium, gallium and indium used in doping are called,", "acceptor atoms", "donor atoms", "free atoms", "noble atoms")
b.m("A semiconductor whose carriers have been increased by doping is called,", "extrinsic", "intrinsic", "an insulator", "a conductor")
b.m("A phosphorus atom in silicon leaves one electron free because phosphorus has,", "five outer electrons but forms four bonds", "three outer electrons", "no outer electrons", "eight outer electrons")
b.group("The p-n Junction and Diode")
b.m("When a p-n junction forms, electrons and holes recombine near the junction, forming a,", "depletion layer", "conduction band", "metal layer", "capacitor")
b.m("The potential barrier of a silicon p-n junction is about,", "0.7 V", "0.3 V", "1.5 V", "7 V")
b.m("The potential barrier of a germanium p-n junction is about,", "0.3 V", "0.7 V", "3 V", "0.03 V")
b.m("Applying an external voltage across a p-n junction is called,", "biasing", "doping", "rectifying", "smoothing")
b.m("A p-n junction is forward biased when,", "p is connected to + and n to -", "p is connected to - and n to +", "both are connected to +", "no battery is connected")
b.m("In reverse bias, the depletion layer,", "widens and almost no current flows", "narrows and a large current flows", "disappears", "glows")
b.m("A device made of a single p-n junction is a,", "junction diode", "transistor", "capacitor", "resistor")
b.m("The terminal of a diode marked by a white or silver ring is the,", "cathode", "anode", "base", "emitter")
b.m("A diode allows current to flow,", "in one direction only", "in both directions equally", "only in AC circuits", "never")
b.m("In the diode-and-bulb activity, the bulb lights only when the diode is,", "forward biased", "reverse biased", "removed", "heated")
b.m("A silicon diode conducts in forward bias when the applied voltage is greater than about,", "0.7 V", "7 V", "0.07 V", "70 V")
b.m("A diode connected in series with a device protects it from,", "a battery connected the wrong way round", "lightning", "overheating only", "high frequency")
b.group("Rectification")
b.m("Converting alternating current into direct current is called,", "rectification", "amplification", "doping", "induction")
b.m("Dynamos and generators usually produce,", "alternating current", "direct current only", "no current", "static charge")
b.m("A single diode in an AC circuit gives,", "half-wave rectification", "full-wave rectification", "no output", "amplification")
b.m("In half-wave rectification, current flows through the load,", "only during one half of each cycle", "during both halves", "never", "in both directions")
b.m("Four diodes arranged to rectify both halves of the AC cycle form a,", "bridge rectifier", "transistor", "potential divider", "half-wave rectifier")
b.m("In a bridge rectifier, the current passes through how many diodes at a time?", "two", "one", "four", "three")
b.m("In a bridge rectifier using silicon diodes, the voltage drop across the diodes is about,", "1.4 V", "0.7 V", "2.8 V", "0 V")
b.m("A 4.5 V battery feeds a bridge rectifier with silicon diodes. The voltage left for the load is about,", "3.1 V", "4.5 V", "1.4 V", "0.7 V")
b.m("Connecting a large capacitor across the output of a rectifier to reduce the variation in voltage is,", "smoothing", "doping", "biasing", "amplifying")
b.m("Which capacitance is suitable for smoothing?", "1000 μF", "1 pF", "0.1 μF", "10 pF")
b.m("Smoothing is more effective when the capacitance is,", "larger", "smaller", "zero", "negative")
b.m("Compared with half-wave, a full-wave rectified output is,", "smoother", "less smooth", "the same", "pure AC")
b.m("A centre-zero galvanometer connected to a dynamo through a bridge rectifier deflects,", "in one direction only", "both ways", "not at all", "randomly")
b.group("LEDs and Solar Cells")
b.m("A diode that emits light when forward biased is a,", "light emitting diode (LED)", "solar cell", "photodiode only", "rectifier diode")
b.m("LEDs are made of semiconductors such as,", "gallium arsenide", "copper", "carbon", "lead")
b.m("The longer lead of an LED is the,", "anode", "cathode", "base", "emitter")
b.m("On the base of an LED, the side with the flat cut is the,", "cathode", "anode", "collector", "base")
b.m("LEDs are popular for lighting because they,", "use very little power and last about 50 000 hours", "are very hot", "use a lot of power", "work only with AC")
b.m("Increasing the current through an LED,", "increases brightness but shortens its life", "decreases brightness", "has no effect", "changes its colour")
b.m("A p-n junction that produces an e.m.f. when light falls on it is a,", "solar cell", "LED", "transistor", "capacitor")
b.m("Many solar cells connected in series and parallel form a,", "solar panel", "battery cover", "bridge rectifier", "transformer")
b.m("Solar cells were first developed for,", "satellites", "radios", "cars", "street lamps")
b.m("Which is an advantage of solar cells?", "they use free sunlight and do not pollute", "they work only at night", "they are very short-lived", "they need fuel")
b.group("Transistors")
b.m("A transistor is made of,", "two p-n junctions (three semiconductor regions)", "one p-n junction", "three p-n junctions", "a metal and an insulator")
b.m("The two types of transistors are,", "npn and pnp", "nn and pp", "npnp and pnpn", "p and n")
b.m("The three terminals of a transistor are,", "emitter, base and collector", "anode, cathode and gate", "live, neutral and earth", "source, drain and gate")
b.m("The terminal that controls the flow of carriers from emitter to collector is the,", "base", "collector", "emitter", "cathode")
b.m("In the transistor symbol, the arrow is on the,", "emitter", "base", "collector", "cathode")
b.m("In an npn transistor, conventional current flows,", "from collector to emitter", "from emitter to collector", "from base to collector only", "nowhere")
b.m("For normal operation, the emitter-base junction is forward biased and the base-collector junction is,", "reverse biased", "forward biased", "shorted", "disconnected")
b.m("In an npn transistor, the collector is connected to the,", "positive terminal", "negative terminal", "earth", "base")
b.m("A transistor used so that a small base current controls a large collector current is acting as a,", "current amplifier", "rectifier", "solar cell", "capacitor")
b.m("In the amplifier activity, bulb L2 in the output circuit lights only when,", "a current flows in the input (base) circuit", "the output switch is open", "the input switch is open", "the transistor is removed")
b.m("The input current of a transistor amplifier is the,", "base current IB", "collector current IC", "emitter voltage", "mains current")
b.m("A transistor can amplify an audio signal from a signal generator to drive a,", "loudspeaker", "solar panel", "rectifier", "fuse")
b.m("The 0.1 μF capacitor at the input of the audio amplifier passes,", "only the alternating signal to the base", "only direct current", "no current", "mains voltage")
b.m("A transistor switches ON (conducts) when the base-emitter voltage is about,", "0.7 V or more", "0.1 V", "7 V", "0 V")
b.m("When the base-emitter voltage is below 0.7 V, the transistor acts as,", "an open switch (off)", "a closed switch (on)", "an amplifier with large gain", "a rectifier")
b.m("A transistor reaches maximum collector current when VBE is about,", "0.8 V", "0.3 V", "3 V", "0 V")
b.m("In digital circuits, transistors are mostly used as,", "switches", "solar cells", "fuses", "capacitors")
b.group("Automatic Switches and Sensors")
b.m("A light dependent resistor (LDR) has,", "low resistance in light and high resistance in the dark", "high resistance in light", "constant resistance", "no resistance")
b.m("In the dark, the resistance of an LDR is of the order of,", "100 kΩ", "1 Ω", "0 Ω", "1 mΩ")
b.m("In bright light, the resistance of an LDR is of the order of,", "1 Ω", "100 kΩ", "1 MΩ", "infinite")
b.m("An LDR and a resistor connected in series across a battery to give a varying voltage at the base form a,", "potential divider", "rectifier", "bridge", "smoothing circuit")
b.m("A transistor circuit with an LDR that switches a lamp on at dusk is an example of,", "an automatic switch", "a rectifier", "an amplifier of sound", "a solar cell")
b.m("In the dusk switch, when it gets dark the base voltage,", "rises above 0.7 V and the lamp lights", "falls to zero and the lamp goes off", "stays at 3 V", "becomes negative")
b.m("A variable resistor (volume controller) in the switch circuit is used to,", "adjust the light level at which the lamp switches on", "rectify the current", "increase the battery voltage", "store charge")
b.m("With R1 = 10 kΩ and a 3 V supply, the base reaches 0.7 V when R2 is about,", "3043 Ω", "10 kΩ", "700 Ω", "30 kΩ")
b.m("An integrated circuit such as UM-66 can be used to produce,", "a musical audio signal", "solar electricity", "rectified mains", "light")
b.m("Transistors are identified in the market by codes such as,", "2SC-828 or 2SD-400", "1N-4001 only", "UM-66 only", "LDR")
b.m("A common rectifier diode used in school activities is the,", "1N-4001", "2SD-313", "UM-66", "LDR")
b.m("Which electronic component stores charge and is used for smoothing?", "capacitor", "diode", "LDR", "transistor")
b.m("Which component would convert the light falling on it directly into electrical energy?", "solar cell", "LDR", "LED", "capacitor")
b.m("Which component gives out light from electrical energy most efficiently?", "LED", "filament bulb", "solar cell", "LDR")
b.m("A circuit that turns on a fan automatically when the room gets hot would use a transistor and a,", "temperature sensor (thermistor)", "LDR only", "solar cell", "capacitor only")
b.m("Electronic devices such as phones and computers mainly need,", "direct current at low voltage", "high-voltage AC", "no current", "230 V DC")

b.group("Mixed Questions")
b.m("Which material is an electrical insulator?", "ebonite", "brass", "nichrome", "aluminium")
b.m("Nichrome and manganin are,", "alloys that conduct electricity", "semiconductors", "insulators", "LEDs")
b.m("Holes move in a semiconductor because,", "electrons from neighbouring atoms jump into them", "protons move", "the nucleus moves", "they are attracted to the positive terminal")
b.m("When a voltage is applied across a semiconductor, holes move towards the,", "negative terminal", "positive terminal", "middle", "earth")
b.m("The p-side of the depletion layer becomes,", "negatively charged", "positively charged", "neutral", "a conductor")
b.m("Which component would you use to make a circuit work only when it is dark?", "LDR", "LED", "capacitor", "fuse")
b.m("A forward-biased silicon diode has a voltage drop of about,", "0.7 V", "7 V", "0 V", "230 V")
b.m("An LED gives only one colour; its coloured plastic cover,", "helps identify the colour when it is off", "produces the colour", "changes the voltage", "rectifies the current")
b.m("In a pnp transistor, the emitter is connected to the,", "positive terminal", "negative terminal", "earth only", "LDR")
b.m("Large LED screens are now used in,", "televisions", "fuses", "transformers", "dynamos")

spec = {
 "book": "Grade 11 Science — Part II",
 "chapter": "Chapter 11: Electronics",
 "strands": "Physics",
 "note": "Covers 11.1–11.5: conductors, insulators and semiconductors; electrons and holes; intrinsic and extrinsic (n-type and p-type) semiconductors; the p-n junction, biasing and the junction diode; half-wave and full-wave (bridge) rectification and smoothing; LEDs and solar cells; transistors as amplifiers and switches; LDR automatic switches.",
 "exp_title": "CIRCUIT QUESTIONS & ACTIVITIES",
 "exp_title_short": "Circuit Questions & Activities",
 "exp_instr": "Answer briefly; draw circuit symbols or graphs where asked.",
 "mcqs": b.items,
 "oneword": [
  {"group":"Semiconductors","q":"Material that conducts a little electricity, e.g. silicon.","a":"Semiconductor"},
  {"q":"Positive charge carrier left when a bond breaks.","a":"Hole"},
  {"q":"Pure semiconductor.","a":"Intrinsic semiconductor"},
  {"q":"Adding impurity atoms to a semiconductor.","a":"Doping"},
  {"q":"Semiconductor doped with a group V element.","a":"n-type"},
  {"q":"Semiconductor doped with a group III element.","a":"p-type"},
  {"q":"Region around a p-n junction with no free carriers.","a":"Depletion layer"},
  {"q":"Potential barrier of a silicon junction.","a":"0.7 V"},
  {"group":"Diodes","q":"Connecting p to + and n to -.","a":"Forward bias"},
  {"q":"Terminal of a diode marked by a ring.","a":"Cathode"},
  {"q":"Converting AC to DC.","a":"Rectification"},
  {"q":"Four-diode full-wave rectifier.","a":"Bridge rectifier"},
  {"q":"Reducing ripple using a capacitor.","a":"Smoothing"},
  {"q":"Diode that gives out light.","a":"Light emitting diode (LED)"},
  {"q":"Junction that produces e.m.f. in light.","a":"Solar cell"},
  {"group":"Transistors","q":"Three terminals of a transistor.","a":"Emitter, base, collector"},
  {"q":"Terminal shown with the arrow.","a":"Emitter"},
  {"q":"Base-emitter voltage needed to switch a silicon transistor on.","a":"About 0.7 V"},
  {"q":"Use of a transistor where a small IB controls a large IC.","a":"Current amplifier"},
  {"q":"Resistor whose resistance falls in light.","a":"Light dependent resistor (LDR)"},
 ],
 "experiments": [
  {"group":"Semiconductors","q":"Explain how phosphorus doping makes silicon an n-type semiconductor.","a":"Phosphorus has five outer electrons; four form covalent bonds with silicon atoms and the fifth is free to move, so electrons become the majority carriers (n-type)."},
  {"q":"Why does the conductivity of a semiconductor increase with temperature while that of a metal decreases?","a":"In a semiconductor more bonds break, producing more electrons and holes. In a metal, faster vibrating atoms obstruct the free electrons, increasing resistance."},
  {"group":"Diodes and rectifiers","q":"Describe the activity showing that a diode conducts in one direction only.","a":"Connect a 1N-4001 diode, a 2.5 V bulb, a switch and 3 V battery in series: the bulb lights (forward bias). Reverse the battery: the bulb does not light (reverse bias)."},
  {"q":"Sketch the output voltage-time graphs for (a) half-wave and (b) full-wave rectification, and (c) after smoothing.","a":"(a) Positive half-cycles only, gaps between. (b) Every half-cycle positive, no gaps. (c) Nearly steady DC with a small ripple."},
  {"q":"Explain why a 4.5 V battery is used to light a 2.5 V bulb through a bridge rectifier, and why 3 V is not enough.","a":"Current passes through two silicon diodes, losing 2 x 0.7 = 1.4 V. 4.5 - 1.4 = 3.1 V is enough; 3 - 1.4 = 1.6 V is not."},
  {"q":"How can a diode protect a DC device if the battery is connected the wrong way?","a":"Put a diode in series: with correct polarity it is forward biased and the device works; reversed, the diode is reverse biased and no current flows, preventing damage."},
  {"group":"Transistors","q":"State the biasing conditions for an npn transistor to operate.","a":"Emitter-base junction forward biased (base about 0.7 V above emitter); base-collector junction reverse biased (collector connected to the positive terminal)."},
  {"q":"From the transistor amplifier activity, state two conclusions.","a":"A collector current flows only when a base current flows; a small base current IB produces a large collector current IC (current amplification)."},
  {"q":"Describe how an LDR and a transistor make a lamp switch on automatically at dusk.","a":"The LDR and a variable resistor form a potential divider at the base. In darkness the LDR resistance rises, the base voltage rises above 0.7 V, the transistor switches on and the lamp lights."},
  {"q":"Give two reasons why LEDs and solar cells are important for the future.","a":"LEDs use very little power and last about 50 000 hours; solar cells use free sunlight without pollution and last long, helping to solve the energy crisis."},
 ],
 "diagrams": [],
}

if __name__ == "__main__":
    out = sys.argv[1]
    ans = sys.argv[2] if len(sys.argv) > 2 else out[:-4] + " - ANSWERS.pdf"
    build(spec, out, ans)
