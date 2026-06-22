# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build_paper import build
from mcqkit import Bank

b = Bank(707)
b.group("Acids in Daily Life")
b.m("Which of these substances is acidic?", "lime juice", "soap", "milk of magnesia", "lime (calcium hydroxide)")
b.m("Vinegar contains,", "acetic acid", "hydrochloric acid", "sulphuric acid", "nitric acid")
b.m("Three acids commonly used in the laboratory are,", "HCl, HNO3 and H2SO4", "NaOH, KOH and NH4OH", "NaCl, KCl and CuSO4", "CH4, CO2 and H2O")
b.m("The element present in all acids is,", "hydrogen", "oxygen", "chlorine", "sulphur")
b.m("An acid is a compound that, in water, releases,", "hydrogen ions (H+)", "hydroxide ions (OH-)", "sodium ions", "electrons")
b.m("Hydrochloric acid ionises in water as,", "HCl → H+ + Cl-", "HCl → H- + Cl+", "HCl → H2 + Cl2", "HCl → OH- + Cl+")
b.group("Strong and Weak Acids")
b.m("An acid that ionises completely in water is a,", "strong acid", "weak acid", "base", "salt")
b.m("Which is a strong acid?", "sulphuric acid", "acetic acid", "carbonic acid", "phosphoric acid")
b.m("Which is a weak acid?", "acetic acid", "hydrochloric acid", "nitric acid", "sulphuric acid")
b.m("In a dilute solution of hydrochloric acid, there are,", "only H+ and Cl- ions (no HCl molecules)", "mostly HCl molecules", "OH- ions only", "Na+ ions")
b.m("In a solution of a weak acid,", "only some molecules are ionised; the rest remain as molecules", "all molecules are ionised", "no ions are present", "only OH- ions are present")
b.m("Carbonic acid has the formula,", "H2CO3", "HCl", "H3PO4", "CH3COOH")
b.m("An acid of low concentration is called a,", "dilute acid", "weak acid", "strong acid", "base")
b.group("Properties of Acids")
b.m("The warning symbol on bottles of concentrated acid shows that acids are,", "corrosive", "explosive", "radioactive", "poisonous gases")
b.m("A common taste of acids is,", "sour", "bitter", "sweet", "salty")
b.m("Dilute acids react with metals above hydrogen in the activity series to give,", "a salt and hydrogen gas", "a salt and oxygen", "a base and water", "carbon dioxide only")
b.m("Magnesium reacts with dilute hydrochloric acid to form,", "magnesium chloride and hydrogen", "magnesium oxide and chlorine", "magnesium hydroxide", "magnesium carbonate and water")
b.m("Which metal does NOT give hydrogen with dilute hydrochloric acid?", "copper", "magnesium", "zinc", "iron")
b.m("Acids react with carbonates and bicarbonates to give,", "a salt, water and carbon dioxide", "a salt and hydrogen", "a base and oxygen", "only water")
b.m("Calcium carbonate reacts with dilute HCl to form CaCl2, H2O and,", "CO2", "H2", "O2", "Cl2")
b.m("Acids turn blue litmus,", "red", "blue", "green", "colourless")
b.m("The gas produced when an acid reacts with a carbonate turns lime water,", "milky", "blue", "red", "clear")
b.group("Uses of Acids")
b.m("Aqua regia, which dissolves gold and platinum, is a mixture of concentrated,", "nitric acid and hydrochloric acid in the ratio 1 : 3", "sulphuric acid and water", "acetic acid and nitric acid", "hydrochloric acid and sodium hydroxide")
b.m("Battery acid is dilute,", "sulphuric acid", "hydrochloric acid", "nitric acid", "acetic acid")
b.m("Concentrated sulphuric acid is used to dry gases because it is a,", "dehydrating agent", "reducing agent", "base", "salt")
b.m("Rubber latex is coagulated using,", "an acid (e.g. formic or acetic acid)", "a base", "salt water", "ammonia")
b.m("Acids are used in the manufacture of fertilisers such as,", "ammonium sulphate and triple superphosphate", "urea only", "potassium chloride only", "calcium hydroxide")
b.m("Rust is removed from steel objects using,", "an acid", "a base", "a salt", "an indicator")
b.group("Bases and Alkalis")
b.m("A base is a compound that, in water, increases the concentration of,", "hydroxide ions (OH-)", "hydrogen ions (H+)", "chloride ions", "carbonate ions")
b.m("Which substance is a base?", "milk of magnesia", "vinegar", "lime juice", "vitamin C")
b.m("A gas that shows basic properties is,", "ammonia", "carbon dioxide", "hydrogen chloride", "sulphur dioxide")
b.m("Sodium hydroxide ionises in water as,", "NaOH → Na+ + OH-", "NaOH → Na- + OH+", "NaOH → NaO + H+", "NaOH → Na + H2O")
b.m("Which is a strong base?", "potassium hydroxide", "ammonia solution", "magnesium hydroxide suspension", "acetic acid")
b.m("Ammonia solution (NH4OH) is a,", "weak base", "strong base", "strong acid", "neutral salt")
b.m("Bases that dissolve readily in water are called,", "alkalis", "salts", "indicators", "oxides")
b.m("Bases have a texture that feels,", "slimy or soapy", "rough", "sticky like glue", "sandy")
b.m("Bases turn red litmus,", "blue", "red", "colourless", "yellow")
b.m("Bases react with acids to give,", "a salt and water", "hydrogen gas", "carbon dioxide", "oxygen")
b.m("Milk of magnesia, used as an antacid, is a suspension of,", "magnesium hydroxide", "magnesium chloride", "sodium hydroxide", "calcium carbonate")
b.m("Sodium hydroxide is used in the production of,", "soap, paper and artificial silk", "fertiliser only", "glass only", "aqua regia")
b.group("Indicators")
b.m("Substances that show whether a solution is acidic or basic by a colour change are,", "indicators", "catalysts", "salts", "electrolytes")
b.m("Methyl orange in an acidic solution is,", "red", "yellow", "pink", "colourless")
b.m("Methyl orange in a basic solution is,", "yellow", "red", "blue", "pink")
b.m("Phenolphthalein in a basic solution is,", "pink", "colourless", "red", "yellow")
b.m("Phenolphthalein in an acidic solution is,", "colourless", "pink", "blue", "yellow")
b.m("A solution turns red litmus blue. The solution is,", "basic", "acidic", "neutral", "a salt solution")
b.m("Soap solution added to phenolphthalein turns,", "pink", "colourless", "red", "green")
b.m("A limitation of indicators like litmus is that they,", "do not show how strong an acid or base is", "never change colour", "work only with salts", "are always poisonous")
b.group("The pH Scale")
b.m("The pH scale usually runs from,", "0 to 14", "1 to 7", "0 to 100", "7 to 14")
b.m("The pH of pure water is,", "7", "0", "14", "1")
b.m("A solution with pH 2 is,", "strongly acidic", "weakly acidic", "neutral", "strongly basic")
b.m("A solution with pH 13 is,", "strongly basic", "weakly basic", "neutral", "strongly acidic")
b.m("A solution with pH 8 is,", "weakly basic", "strongly acidic", "neutral", "strongly basic")
b.m("As the pH decreases from 6 to 1, the solution becomes,", "more acidic", "more basic", "neutral", "less acidic")
b.m("Universal indicator (pH) paper is made by,", "mixing several indicators", "using litmus only", "soaking paper in salt", "coating paper with acid")
b.m("Arranged in ascending order of pH, which is correct?", "sulphuric acid, vinegar, water, sodium hydroxide", "water, vinegar, sulphuric acid, sodium hydroxide", "sodium hydroxide, water, vinegar, sulphuric acid", "vinegar, sulphuric acid, sodium hydroxide, water")
b.m("Lime juice has a pH of about 2. Soap solution has a pH of about,", "10", "2", "7", "0")
b.group("Salts")
b.m("Common salt is,", "sodium chloride", "sodium hydroxide", "sodium carbonate", "sodium nitrate")
b.m("Jeewani solution and saline used for patients contain,", "salts", "strong acids", "strong bases", "indicators")
b.m("NaOH reacts with HCl to form,", "NaCl and H2O", "NaH and HClO", "Na2O and HCl", "NaCl and H2")
b.m("KOH reacts with HCl to give the salt,", "potassium chloride", "potassium hydroxide", "potassium sulphate", "potassium nitrate")
b.m("Magnesium hydroxide reacts with nitric acid to form,", "magnesium nitrate and water", "magnesium sulphate and water", "magnesium chloride and hydrogen", "magnesium oxide")
b.m("Sulphuric acid reacts with sodium hydroxide to give,", "sodium sulphate and water", "sodium chloride and water", "sodium nitrate", "sodium carbonate and CO2")
b.m("The salt formed from a strong acid and a strong base is,", "neutral", "acidic", "basic", "always insoluble")
b.m("Calcium sulphate can be formed by reacting,", "calcium hydroxide with sulphuric acid", "calcium hydroxide with hydrochloric acid", "sodium hydroxide with sulphuric acid", "calcium with nitric acid")
b.m("Salts are generally,", "crystalline solids with high melting points", "liquids at room temperature", "gases", "soft waxes")
b.m("Copper sulphate is used,", "as a fungicide and in electroplating", "as a food flavour", "as an antacid", "to make aqua regia")
b.m("Benedict's and Fehling's reagents contain,", "copper sulphate", "sodium chloride", "potassium nitrate", "calcium carbonate")
b.m("Sodium chloride is used to make sodium carbonate by the,", "Solvay process", "Haber process", "contact process", "blast furnace")
b.m("Sodium chloride is used as a,", "food preservative and flavour", "fungicide", "dehydrating agent", "fertiliser only")
b.group("Neutralisation")
b.m("The combination of H+ ions from an acid with OH- ions from a base to form water is,", "neutralisation", "ionisation", "electrolysis", "dilution")
b.m("The ionic equation for neutralisation is,", "H+ + OH- → H2O", "Na+ + Cl- → NaCl", "H+ + Cl- → HCl", "H2 + O2 → H2O")
b.m("After complete neutralisation, the solution is,", "neither acidic nor basic (if a strong acid and strong base)", "strongly acidic", "strongly basic", "an indicator")
b.m("Antacid tablets relieve stomach acidity because they contain,", "a weak base", "a strong acid", "a salt of copper", "an indicator")
b.m("Farmers add quicklime or ash to soil to,", "neutralise acidity", "make the soil more acidic", "add nitrogen", "kill earthworms")
b.m("A bee sting is acidic. A suitable treatment is,", "baking soda (sodium bicarbonate)", "vinegar", "lime juice", "dilute hydrochloric acid")
b.m("A wasp sting is basic. A suitable treatment is,", "vinegar or lime juice", "baking soda", "soap", "ammonia")
b.m("The itching from kahambiliya is due to formic acid. A suitable remedy is,", "a weak base such as baking soda", "vinegar", "lime juice", "hydrochloric acid")
b.m("Baking soda has the formula,", "NaHCO3", "Na2CO3", "NaOH", "NaCl")
b.m("Three unlabelled solutions are NaOH, dilute HCl and NaCl, and only blue litmus is given. The solution that turns blue litmus red is,", "HCl", "NaOH", "NaCl", "none of them")
b.m("Continuing the test, red litmus (made in the previous step) turns blue with,", "NaOH", "HCl", "NaCl", "water only")
b.m("Which of these will NOT react with sodium carbonate?", "dilute sodium hydroxide", "dilute hydrochloric acid", "acetic acid", "dilute sulphuric acid")
b.m("Which pair both turn red litmus blue?", "ammonia solution and calcium hydroxide solution", "HCl and H2SO4", "water and vinegar", "acetic acid and ammonia")
b.m("Which pair both have pH greater than 7?", "NH3 (aq) and Ca(OH)2 (aq)", "H2SO4 and HCl", "CH3COOH and H2O", "HCl and H2O")
b.m("When a concentrated acid is diluted, you must,", "add the acid slowly to water", "add water quickly to the acid", "heat the acid", "add a base first")

b.group("Mixed Questions")
b.m("Nitric acid ionises in water to give,", "H+ and NO3- ions", "OH- and NO3+ ions", "N and O2", "H2 and NO2")
b.m("Phosphoric acid has the formula,", "H3PO4", "H2SO4", "HNO3", "H2CO3")
b.m("Which of these is a property of BOTH acids and bases?", "they change the colour of indicators", "they taste sour", "they feel slimy", "they release hydrogen with all metals")
b.m("Zinc reacts with dilute sulphuric acid to form,", "zinc sulphate and hydrogen", "zinc oxide and water", "zinc hydroxide", "zinc sulphide and oxygen")
b.m("Sodium carbonate reacts with dilute HCl to produce,", "NaCl, H2O and CO2", "NaOH and CO2", "NaCl and H2", "Na2O and HCl")
b.m("Potassium hydroxide reacts with sulphuric acid to form,", "potassium sulphate and water", "potassium chloride and water", "potassium nitrate", "potassium oxide and hydrogen")
b.m("The pH of a solution changes from 4 to 6 when water is added. The solution has become,", "less acidic", "more acidic", "basic", "neutral exactly")
b.m("Limewater is a solution of,", "calcium hydroxide", "calcium carbonate", "calcium chloride", "calcium sulphate")
b.m("Which statement about a weak acid is correct?", "its solution contains both ions and un-ionised molecules", "it has a pH above 7", "it ionises completely", "it does not react with bases")
b.m("Which solution would have the lowest pH?", "1 mol dm^{-3} hydrochloric acid", "1 mol dm^{-3} acetic acid", "pure water", "soap solution")
b.m("Which substance would you use to neutralise spilled acid on a laboratory bench?", "sodium bicarbonate", "dilute hydrochloric acid", "vinegar", "sodium chloride")
b.m("Formic acid is the irritant in,", "kahambiliya and ant stings", "lime juice", "vinegar", "soap")
b.m("Toothpaste is slightly basic so that it,", "neutralises acids produced by bacteria in the mouth", "dissolves teeth", "adds acid to the mouth", "kills all bacteria by burning")
b.m("Vinegar is used in food processing because it is,", "a weak acid that preserves food", "a strong base", "a neutral salt", "an indicator")
b.m("Acids are used in the textile industry to make,", "synthetic threads", "soap", "glass", "cement")
b.m("Which ion is responsible for acidic properties?", "H+", "OH-", "Na+", "Cl-")
b.m("Which ion is responsible for basic properties?", "OH-", "H+", "SO4 2-", "NO3-")

spec = {
 "book": "Grade 11 Science — Part I",
 "chapter": "Chapter 7: Acids, Bases and Salts",
 "strands": "Chemistry",
 "note": "Covers 7.1–7.4: acids (ionisation, strong and weak, properties, uses); bases and alkalis (strong and weak, properties, uses); indicators and the pH scale; salts and their uses; neutralisation and its applications.",
 "exp_title": "EQUATIONS, TESTS & ACTIVITIES",
 "exp_title_short": "Equations, Tests & Activities",
 "exp_instr": "Write balanced equations where asked and explain your answers.",
 "mcqs": b.items,
 "oneword": [
  {"group":"Acids and bases","q":"Ion released by an acid in water.","a":"Hydrogen ion (H+)"},
  {"q":"Ion whose concentration a base increases in water.","a":"Hydroxide ion (OH-)"},
  {"q":"Acid that ionises completely in water.","a":"Strong acid"},
  {"q":"Acid in vinegar.","a":"Acetic acid"},
  {"q":"Mixture of concentrated HNO3 and HCl (1 : 3).","a":"Aqua regia"},
  {"q":"Acid used in car batteries.","a":"Sulphuric acid"},
  {"q":"Gas given off when an acid reacts with a metal.","a":"Hydrogen"},
  {"q":"Gas given off when an acid reacts with a carbonate.","a":"Carbon dioxide"},
  {"q":"Base that dissolves readily in water.","a":"Alkali"},
  {"q":"A weak base used in the laboratory.","a":"Ammonia solution (NH4OH)"},
  {"q":"Antacid suspension of magnesium hydroxide.","a":"Milk of magnesia"},
  {"group":"Indicators and pH","q":"Colour of litmus in acid.","a":"Red"},
  {"q":"Colour of phenolphthalein in a base.","a":"Pink"},
  {"q":"Colour of methyl orange in an acid.","a":"Red"},
  {"q":"pH of a neutral solution.","a":"7"},
  {"q":"Paper made of several indicators that gives a pH value.","a":"Universal indicator (pH) paper"},
  {"group":"Salts and neutralisation","q":"Products of an acid reacting with a base.","a":"Salt and water"},
  {"q":"Type of salt formed by a strong acid and a strong base.","a":"Neutral salt"},
  {"q":"H+ + OH- → H2O.","a":"Neutralisation"},
  {"q":"Salt used as a fungicide and in electroplating.","a":"Copper sulphate"},
  {"q":"Process using NaCl to make sodium carbonate.","a":"Solvay process"},
  {"q":"Substance applied to a bee sting.","a":"Baking soda (sodium bicarbonate)"},
  {"q":"Substance applied to a wasp sting.","a":"Vinegar (or lime juice)"},
 ],
 "experiments": [
  {"group":"Equations","q":"Write balanced equations for: (a) magnesium with dilute hydrochloric acid; (b) calcium carbonate with dilute hydrochloric acid.","a":"(a) Mg + 2HCl → MgCl2 + H2. (b) CaCO3 + 2HCl → CaCl2 + H2O + CO2."},
  {"q":"Write balanced equations for: (a) sodium hydroxide with sulphuric acid; (b) magnesium hydroxide with nitric acid.","a":"(a) 2NaOH + H2SO4 → Na2SO4 + 2H2O. (b) Mg(OH)2 + 2HNO3 → Mg(NO3)2 + 2H2O."},
  {"q":"Show how HCl and NaOH ionise in water and write the ionic equation for their neutralisation.","a":"HCl → H+ + Cl-; NaOH → Na+ + OH-; neutralisation: H+ + OH- → H2O (Na+ and Cl- remain as the salt NaCl)."},
  {"group":"Tests","q":"How would you test the gas produced when zinc reacts with dilute acid?","a":"Bring a burning splinter to the mouth of the tube: the gas burns with a 'pop' sound, showing hydrogen."},
  {"q":"How would you test the gas from an acid and a carbonate?","a":"Bubble it through lime water: it turns milky, showing carbon dioxide."},
  {"q":"You have NaOH, dilute HCl and NaCl solutions and only blue litmus. How do you identify them?","a":"The one turning blue litmus red is HCl. Dip that red litmus in the other two: the one turning it blue is NaOH; no change in either test is NaCl."},
  {"group":"Activities","q":"Describe how to classify lime juice, vinegar, soap solution and dilute NaOH using phenolphthalein and methyl orange.","a":"Methyl orange: red in acids (lime juice, vinegar), yellow in bases (soap, NaOH). Phenolphthalein: colourless in acids, pink in bases."},
  {"q":"Arrange in ascending order of pH and give approximate values: sodium hydroxide, sulphuric acid, water, vinegar.","a":"Sulphuric acid (about 1) < vinegar (about 3) < water (7) < sodium hydroxide (about 13)."},
  {"q":"Explain why ash or quicklime is added to acidic paddy soil.","a":"They are basic and neutralise the acid in the soil, raising the pH to a level suitable for crops."},
  {"q":"Explain, with the reaction type, why an antacid relieves heartburn.","a":"Heartburn is caused by excess hydrochloric acid in the stomach; the antacid (a weak base such as magnesium hydroxide) neutralises it, forming a salt and water."},
 ],
 "diagrams": [],
}

if __name__ == "__main__":
    out = sys.argv[1]
    ans = sys.argv[2] if len(sys.argv) > 2 else out[:-4] + " - ANSWERS.pdf"
    build(spec, out, ans)
