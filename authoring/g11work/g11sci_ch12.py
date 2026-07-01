# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_paper import build
from mcqkit import Bank

b = Bank(1212)
b.group("Electrochemical Cells")
b.m("In an electrochemical cell, chemical energy is converted into,", "electrical energy", "heat only", "light", "nuclear energy")
b.m("When a zinc strip is placed in dilute sulphuric acid,", "zinc dissolves and hydrogen gas is given off", "copper is deposited", "oxygen is given off", "nothing happens")
b.m("The half reaction for zinc dissolving is,", "Zn → Zn^{2+} + 2e", "Zn^{2+} + 2e → Zn", "Zn + 2e → Zn^{2-}", "Zn → Zn^{+} + e")
b.m("The half reaction forming hydrogen gas is,", "2H^{+} + 2e → H2", "H2 → 2H^{+} + 2e", "2H^{-} → H2 + 2e", "H^{+} → H + e")
b.m("A reaction showing either the loss or the gain of electrons by one species is a,", "half reaction", "neutralisation", "precipitation", "decomposition")
b.m("Sulphuric acid in water dissociates into,", "H^{+} and SO4^{2-} ions", "H2 and SO4", "OH^{-} and SO4^{2-}", "H2O and SO3")
b.m("In the zinc-copper cell in dilute H2SO4, hydrogen bubbles appear at the,", "copper strip", "zinc strip", "ammeter", "wire")
b.m("In the zinc-copper cell, electrons flow through the external wire,", "from zinc to copper", "from copper to zinc", "from the acid to zinc", "in both directions")
b.m("Conductors dipped into the electrolyte of a cell are called,", "electrodes", "insulators", "ions", "terminals only")
b.m("Loss of electrons is called,", "oxidation", "reduction", "neutralisation", "electrolysis")
b.m("Gain of electrons is called,", "reduction", "oxidation", "ionisation", "dissociation")
b.m("The electrode at which oxidation takes place is the,", "anode", "cathode", "salt bridge", "electrolyte")
b.m("The electrode at which reduction takes place is the,", "cathode", "anode", "battery", "ammeter")
b.m("In a zinc-copper cell, the zinc electrode is the,", "anode and negative terminal", "cathode and positive terminal", "anode and positive terminal", "cathode and negative terminal")
b.m("In a zinc-copper cell, the copper electrode is the,", "cathode and positive terminal", "anode and negative terminal", "anode and positive terminal", "electrolyte")
b.m("In a cell made of two metals, the anode is the metal that is,", "higher in the activity series", "lower in the activity series", "heavier", "shinier")
b.m("In an iron-copper cell, the anode is,", "iron", "copper", "the acid", "hydrogen")
b.m("In a zinc-iron cell, the positive terminal is,", "iron", "zinc", "the acid", "neither")
b.m("In a zinc-iron cell in acid, gas bubbles appear at the,", "iron electrode", "zinc electrode", "ammeter", "both electrodes equally")
b.m("A car battery is a large collection of,", "cells", "resistors", "transistors", "fuses")
b.group("Electrolytes")
b.m("Chemical changes brought about by passing electricity through a liquid are,", "electrolytic processes", "photochemical processes", "physical changes", "neutralisations")
b.m("Liquids or solutions that conduct electricity are,", "electrolytes", "non-electrolytes", "insulators", "semiconductors")
b.m("Which conducts electricity?", "salt solution", "kerosene", "coconut oil", "ethanol")
b.m("Which is a non-electrolyte?", "kerosene", "aqueous copper sulphate", "dilute sulphuric acid", "molten sodium chloride")
b.m("Solid sodium chloride does not conduct because,", "its ions are not free to move", "it has no ions", "it is a metal", "it is covalent")
b.m("Molten (fused) sodium chloride conducts because,", "its ions become mobile", "it forms electrons", "it becomes covalent", "it contains water")
b.m("Pure water is a very poor conductor because,", "it has almost no ions", "it is ionic", "it is a metal", "it is too dense")
b.m("Hydrochloric acid solution conducts because,", "HCl molecules ionise in water", "it is covalent", "it contains electrons", "it is a gas")
b.m("An electrolytic cell consists of a source of electricity, an electrolyte, two electrodes and,", "connecting wires", "a transistor", "a thermometer", "a magnet")
b.group("Electrolysis Rules")
b.m("Using electricity to drive a non-spontaneous chemical reaction is,", "electrolysis", "corrosion", "combustion", "fermentation")
b.m("In electrolysis, the electrode connected to the positive terminal of the battery is the,", "anode", "cathode", "electrolyte", "diaphragm")
b.m("In electrolysis, positive ions (cations) move towards the,", "negative electrode (cathode)", "positive electrode (anode)", "battery", "middle")
b.m("Negative ions (anions) move towards the,", "positive electrode", "negative electrode", "bottom of the cell", "battery")
b.m("When both Na^{+} and H^{+} are present, the ion reduced at the cathode is,", "H^{+} (hydrogen is lower in the activity series)", "Na^{+}", "both equally", "neither")
b.m("When both Cu^{2+} and H^{+} are present, the ion reduced at the cathode is,", "Cu^{2+}", "H^{+}", "both", "neither")
b.m("At the anode, chloride ions are oxidised to,", "chlorine gas", "hydrogen gas", "sodium", "oxygen only")
b.m("If a metal other than platinum is used as the anode,", "the metal atoms are oxidised and the anode dissolves", "chlorine is always given off", "nothing happens", "the anode grows")
b.group("Electrolysis Examples")
b.m("Electrolysis of molten sodium chloride gives,", "sodium at the cathode and chlorine at the anode", "hydrogen and oxygen", "sodium hydroxide", "copper and oxygen")
b.m("At the cathode in molten NaCl, the reaction is,", "Na^{+} + e → Na", "2Cl^{-} → Cl2 + 2e", "Na → Na^{+} + e", "2H^{+} + 2e → H2")
b.m("In the electrolysis of aqueous sodium chloride, the gas at the cathode is,", "hydrogen", "chlorine", "oxygen", "sodium vapour")
b.m("In the electrolysis of aqueous sodium chloride, the gas at the anode is,", "chlorine", "hydrogen", "oxygen", "nitrogen")
b.m("After electrolysis of aqueous sodium chloride, the solution contains,", "sodium hydroxide", "hydrochloric acid", "pure water", "sodium metal")
b.m("In the electrolysis of aqueous copper sulphate with carbon electrodes, the cathode,", "becomes coated with copper", "gives off chlorine", "dissolves", "gives off oxygen")
b.m("In the electrolysis of copper sulphate with carbon electrodes, the gas at the anode is,", "oxygen", "hydrogen", "chlorine", "sulphur dioxide")
b.m("During electrolysis of copper sulphate with carbon electrodes, the blue colour,", "fades as Cu^{2+} ions are removed", "becomes darker", "turns green", "does not change")
b.m("Electrolysis of acidulated water gives,", "hydrogen at the cathode and oxygen at the anode", "oxygen at the cathode and hydrogen at the anode", "chlorine and hydrogen", "only oxygen")
b.m("In electrolysis of acidulated water, the volume of hydrogen compared with oxygen is,", "twice", "half", "equal", "four times")
b.m("The overall reaction of the electrolysis of water is,", "2H2O → 2H2 + O2", "H2O → H2 + O", "2H2 + O2 → 2H2O", "H2O → H^{+} + OH^{-} only")
b.m("At the anode, hydroxide ions are oxidised by,", "4OH^{-} → 2H2O + O2 + 4e", "2H^{+} + 2e → H2", "Cu^{2+} + 2e → Cu", "Na^{+} + e → Na")
b.m("In pure water at 25 °C, the concentration of H^{+} is,", "1.0 x 10^{-7} mol dm^{-3}", "1 mol dm^{-3}", "7 mol dm^{-3}", "zero")
b.group("Industrial Electrolysis")
b.m("Sodium metal is produced industrially in the,", "Downs cell", "diaphragm cell", "blast furnace", "Solvay tower")
b.m("Calcium chloride is added to sodium chloride in the Downs cell to,", "lower the melting point", "raise the melting point", "colour the flame", "remove chlorine")
b.m("The melting point of pure sodium chloride is about,", "840 °C", "100 °C", "1500 °C", "0 °C")
b.m("In the Downs cell, a steel mesh diaphragm is used to,", "keep sodium and chlorine apart so they do not react", "conduct electricity", "cool the cell", "add calcium")
b.m("The by-product of sodium production in the Downs cell is,", "chlorine", "hydrogen", "oxygen", "sodium hydroxide")
b.m("Sodium is used in,", "street lamps that give yellow light and as a coolant in nuclear reactors", "making PVC", "bleaching paper", "electroplating gold")
b.m("Chlorine is used to,", "kill bacteria in drinking water, bleach paper and make PVC", "make sodium lamps", "cool nuclear reactors", "fill balloons")
b.m("Sodium hydroxide is produced industrially by the,", "diaphragm cell method", "Downs cell", "Haber process", "contact process")
b.m("Aluminium is extracted from bauxite by,", "electrolysis", "heating with carbon in a blast furnace", "distillation", "filtration")
b.m("Impure copper from ores is purified by,", "electrolytic refining", "distillation", "filtration", "magnetic separation")
b.group("Electroplating")
b.m("Coating an object with a thin layer of metal using electrolysis is,", "electroplating", "galvanising by dipping", "painting", "rusting")
b.m("In electroplating, the object to be plated is made the,", "cathode", "anode", "electrolyte", "battery")
b.m("In electroplating, the anode is made of,", "the plating metal", "the object", "carbon always", "plastic")
b.m("The electrolyte used for electroplating contains,", "a salt of the plating metal", "any acid", "pure water", "sugar")
b.m("To copper-plate an iron spoon, the electrolyte is,", "copper sulphate solution", "sodium chloride solution", "iron sulphate", "zinc sulphate")
b.m("When copper-plating with a copper anode, the anode reaction is,", "Cu → Cu^{2+} + 2e", "4OH^{-} → 2H2O + O2 + 4e", "Cu^{2+} + 2e → Cu", "2H^{+} + 2e → H2")
b.m("In copper-plating, the copper anode,", "gradually dissolves", "gets thicker", "gives off chlorine", "stays unchanged")
b.m("For a good-quality plating, the electrolyte concentration should be,", "low, so the metal deposits slowly and evenly", "very high", "zero", "boiling")
b.m("Goldsmiths use electroplating to,", "coat jewellery with gold", "melt gold", "make gold harder", "colour gold red")
b.m("Metals commonly used for plating are,", "less reactive metals such as tin, copper, silver and chromium", "sodium and potassium", "calcium and magnesium", "lithium and caesium")
b.m("Plating gives an object properties such as,", "resistance to rusting and an attractive lustre", "magnetism", "radioactivity", "greater weight")
b.group("Corrosion and Rusting")
b.m("The slow destruction of metals by reaction with air and water is,", "corrosion", "electroplating", "reduction", "galvanising")
b.m("Corrosion of iron and steel is specifically called,", "rusting", "tarnishing", "electrolysis", "plating")
b.m("Market iron nails are dipped in dilute HCl before rusting experiments to,", "remove their zinc coating", "make them rust faster by adding acid", "clean off oil only", "magnetise them")
b.m("In the rusting experiment, water is boiled and covered with oil to,", "remove dissolved air and keep air out", "add oxygen", "speed up rusting", "make the nail shiny")
b.m("A nail in boiled water covered with oil does not rust because,", "air (oxygen) is absent", "water is absent", "the oil reacts with the nail", "the nail is too clean")
b.m("A nail kept with anhydrous calcium chloride in a closed tube does not rust because,", "water (moisture) is absent", "air is absent", "the tube is hot", "calcium chloride coats the nail")
b.m("Rusting of iron requires,", "both oxygen and water", "only oxygen", "only water", "neither")
b.m("Rusting is faster near the sea because,", "salt (electrolyte) speeds up corrosion", "there is less oxygen", "the air is dry", "the temperature is low")
b.m("Rust is mainly,", "hydrated iron(III) oxide", "iron carbonate", "iron chloride", "pure iron")
b.m("When iron rusts, iron atoms are,", "oxidised (lose electrons)", "reduced (gain electrons)", "unchanged", "converted to zinc")
b.m("Iron objects rust more easily outdoors because,", "they are exposed to more moisture and air", "there is no oxygen outdoors", "sunlight stops rusting", "the temperature is lower")
b.group("Preventing Corrosion")
b.m("Which method prevents rusting by keeping out air and water?", "painting", "dipping in salt water", "scratching the surface", "leaving it wet")
b.m("Coating iron with zinc is called,", "galvanising", "tinning", "electrolysis", "alloying")
b.m("Galvanised iron does not rust even when scratched because,", "zinc is more reactive and corrodes instead of iron", "zinc is less reactive", "the iron becomes zinc", "scratches heal")
b.m("Attaching blocks of magnesium or zinc to a ship's hull to protect it is,", "sacrificial protection", "electroplating", "tinning", "painting")
b.m("In sacrificial protection, the attached metal must be,", "more reactive than iron", "less reactive than iron", "the same as iron", "a non-metal")
b.m("Tin-plated cans rust quickly once scratched because,", "iron is more reactive than tin and corrodes", "tin is more reactive than iron", "tin dissolves the iron", "tin is magnetic")
b.m("Oiling or greasing machine parts prevents rust by,", "excluding air and water", "adding electrons", "making iron less reactive", "removing zinc")
b.m("Stainless steel resists rusting because it is,", "an alloy of iron with chromium and nickel", "pure iron", "coated with paint", "galvanised")
b.m("Rusting is economically harmful because,", "iron and steel structures must be repaired or replaced", "it makes iron more valuable", "it increases iron production", "it is fast")
b.m("Which metal is used most by humans and produced in the largest quantity?", "iron", "gold", "sodium", "copper")

b.group("Mixed Questions")
b.m("Torches, calculators and mobile phones are powered by,", "electrochemical cells", "electrolytic cells", "solar panels only", "the mains only")
b.m("In the zinc-copper cell, the zinc plate becomes negatively charged because,", "zinc atoms leave electrons on it as they form ions", "copper gives it electrons", "hydrogen collects on it", "the acid is negative")
b.m("Sulphate ions in the zinc-acid reaction,", "take no part in the change (spectator ions)", "are reduced", "are oxidised", "form hydrogen")
b.m("Which pair of electrodes gives a cell in dilute acid?", "zinc and copper", "copper and copper", "zinc and zinc", "carbon and carbon")
b.m("A battery is used in electrolysis to,", "supply the energy to drive a non-spontaneous reaction", "absorb the products", "cool the electrolyte", "store the gases")
b.m("Using a silver anode in electrolysis, the anode reaction is,", "Ag → Ag^{+} + e", "Ag^{+} + e → Ag", "2Cl^{-} → Cl2 + 2e", "4OH^{-} → O2")
b.m("Electrolysis of brine is used industrially to make,", "sodium hydroxide, chlorine and hydrogen", "sodium metal only", "copper", "aluminium")
b.m("Which statement about the cathode in electrolysis is correct?", "it is negative and reduction occurs there", "it is positive and oxidation occurs there", "anions are discharged there", "it always dissolves")
b.m("Ornaments with a golden or silvery shine are often,", "electroplated", "galvanised", "rusted", "painted with oil")

spec = {
 "book": "Grade 11 Science — Part II",
 "chapter": "Chapter 12: Electrochemistry",
 "strands": "Chemistry",
 "note": "Covers 12.1–12.3: electrochemical cells (half reactions, oxidation and reduction, anode and cathode, activity series); electrolytes and electrolysis (molten NaCl, aqueous NaCl, CuSO4, acidulated water); industrial electrolysis (Downs cell, NaOH, aluminium, copper refining) and electroplating; corrosion and rusting and its prevention.",
 "exp_title": "EQUATIONS & ACTIVITIES",
 "exp_title_short": "Equations & Activities",
 "exp_instr": "Write half reactions with electrons shown as e; state where each reaction occurs.",
 "mcqs": b.items,
 "oneword": [
  {"group":"Cells","q":"Loss of electrons.","a":"Oxidation"},
  {"q":"Gain of electrons.","a":"Reduction"},
  {"q":"Electrode where oxidation occurs.","a":"Anode"},
  {"q":"Electrode where reduction occurs.","a":"Cathode"},
  {"q":"Negative terminal of a zinc-copper cell.","a":"Zinc"},
  {"q":"Gas given off at the copper strip of a Zn-Cu cell in acid.","a":"Hydrogen"},
  {"group":"Electrolysis","q":"Liquid or solution that conducts electricity.","a":"Electrolyte"},
  {"q":"Electrode connected to the positive terminal in electrolysis.","a":"Anode"},
  {"q":"Gas at the anode in electrolysis of brine.","a":"Chlorine"},
  {"q":"Gas at the cathode in electrolysis of brine.","a":"Hydrogen"},
  {"q":"Product left in solution after electrolysis of brine.","a":"Sodium hydroxide"},
  {"q":"Gas at the anode in electrolysis of CuSO4 with carbon electrodes.","a":"Oxygen"},
  {"q":"Cell used to make sodium from molten NaCl.","a":"Downs cell"},
  {"q":"Substance added to lower the melting point of NaCl.","a":"Calcium chloride"},
  {"group":"Plating and corrosion","q":"Coating an object with metal by electrolysis.","a":"Electroplating"},
  {"q":"Electrode that must be the object being plated.","a":"Cathode"},
  {"q":"Corrosion of iron.","a":"Rusting"},
  {"q":"Two things needed for rusting.","a":"Oxygen (air) and water"},
  {"q":"Coating iron with zinc.","a":"Galvanising"},
  {"q":"Protection using a more reactive metal block.","a":"Sacrificial protection"},
 ],
 "experiments": [
  {"group":"Cells","q":"For a zinc-copper cell in dilute H2SO4, write the anode and cathode half reactions and the overall ionic equation.","a":"Anode (Zn, −): Zn → Zn^{2+} + 2e. Cathode (Cu, +): 2H^{+} + 2e → H2. Overall: Zn + 2H^{+} → Zn^{2+} + H2."},
  {"q":"In an iron-copper cell, identify the anode, cathode and negative terminal and give one observation.","a":"Iron is higher in the activity series: anode and negative terminal; copper is the cathode (positive). The iron dissolves and hydrogen bubbles form on the copper."},
  {"group":"Electrolysis","q":"Give the electrode reactions for the electrolysis of molten NaCl.","a":"Cathode: Na^{+} + e → Na. Anode: 2Cl^{-} → Cl2 + 2e. Overall: 2NaCl → 2Na + Cl2."},
  {"q":"Explain why hydrogen, not sodium, forms at the cathode in aqueous NaCl.","a":"Both Na^{+} and H^{+} move to the cathode; hydrogen is lower in the activity series, so H^{+} is more easily reduced: 2H^{+} + 2e → H2."},
  {"q":"State and explain the observations during electrolysis of aqueous CuSO4 with carbon electrodes.","a":"Copper deposits on the cathode (Cu^{2+} + 2e → Cu); oxygen bubbles at the anode (4OH^{-} → 2H2O + O2 + 4e); the blue colour fades as Cu^{2+} ions are removed."},
  {"q":"In the electrolysis of acidulated water, why is the volume of gas at the cathode twice that at the anode?","a":"2H2O → 2H2 + O2: two molecules of hydrogen are produced for every one molecule of oxygen."},
  {"group":"Plating and corrosion","q":"How would you copper-plate an iron spoon? Give the electrode reactions.","a":"Spoon = cathode, copper plate = anode, copper sulphate solution = electrolyte, low current. Anode: Cu → Cu^{2+} + 2e (dissolves). Cathode: Cu^{2+} + 2e → Cu (deposits on spoon)."},
  {"q":"Describe an experiment to show that both air and water are needed for rusting.","a":"Tube A: nail in ordinary water (air + water) rusts. Tube B: nail in boiled water with an oil layer (no air) does not rust. Tube C: nail with anhydrous CaCl2 in a stoppered tube (no water) does not rust."},
  {"q":"Explain how galvanising and sacrificial protection prevent rusting.","a":"Zinc (or magnesium) is more reactive than iron, so it is oxidised instead of the iron; zinc coating also excludes air and water, and protects even when scratched."},
  {"q":"Give two uses each of sodium and chlorine produced by electrolysis.","a":"Sodium: sodium vapour street lamps; coolant in nuclear reactors. Chlorine: disinfecting drinking water; bleaching paper and cloth; making HCl and PVC."},
 ],
 "diagrams": [],
}

if __name__ == "__main__":
    out = sys.argv[1]
    ans = sys.argv[2] if len(sys.argv) > 2 else out[:-4] + " - ANSWERS.pdf"
    build(spec, out, ans)
