# -*- coding: utf-8 -*-
"""Grade 11 Science third-term test: original questions covering Chapters 1-15.
PAPER1 items: (q, [opts], correct_index, why)."""

PAPER1 = [
 # ch1 tissues
 ("Which plant tissue is responsible for the increase in length of a root?",
  ["apical meristem", "lateral meristem", "sclerenchyma", "phloem"], 0,
  "Apical meristems at root and shoot tips divide to give primary growth in length; lateral meristem (cambium) gives growth in girth."),
 ("Which animal tissue covers the body and lines the cavities of organs?",
  ["epithelial tissue", "connective tissue", "muscle tissue", "nervous tissue"], 0,
  "Epithelial tissue forms coverings and linings; connective tissue binds and supports, muscle contracts and nervous tissue carries impulses."),
 ("Xylem vessels are adapted for carrying water because they are",
  ["dead, hollow tubes with lignified walls", "living cells with large nuclei", "cells with sieve plates", "cells packed with chloroplasts"], 0,
  "Mature xylem vessels have no cytoplasm or end walls, so water moves freely, and lignin strengthens the walls. Sieve plates belong to phloem."),
 # ch2 photosynthesis
 ("In the starch test on a leaf, the leaf is boiled in alcohol to",
  ["remove the chlorophyll", "kill the leaf", "soften the cell walls", "add starch to the leaf"], 0,
  "Boiling in water kills and softens the leaf; boiling in alcohol (in a water bath) dissolves the chlorophyll so the iodine colour can be seen."),
 ("The by-product of photosynthesis is",
  ["oxygen", "glucose", "carbon dioxide", "water"], 0,
  "6CO2 + 6H2O → C6H12O6 + 6O2. Glucose is the main product; oxygen is released as a by-product through the stomata."),
 ("A destarched potted plant has one leaf enclosed in a flask containing potassium hydroxide. After exposure to light, that leaf gives a negative starch test because",
  ["carbon dioxide was absent", "light was absent", "water was absent", "chlorophyll was destroyed"], 0,
  "KOH absorbs carbon dioxide, so no photosynthesis and no starch formed in that leaf, showing CO2 is necessary."),
 # ch3 mixtures
 ("Which of the following is a homogeneous mixture?",
  ["brass", "clay in water", "oil and water", "cement mortar"], 0,
  "Brass (copper and zinc) has uniform composition throughout. The others show visibly different parts."),
 ("40 g of sugar is dissolved in 160 g of water. The mass fraction of sugar is",
  ["0.2", "0.25", "0.4", "0.8"], 0,
  "Mass fraction = mass of sugar ÷ total mass = 40 ÷ (40 + 160) = 40 ÷ 200 = 0.2."),
 ("The best method to obtain pure water from sea water is",
  ["distillation", "filtration", "decantation", "paper chromatography"], 0,
  "Distillation boils off the water and condenses the vapour, leaving dissolved salts behind. Filtration cannot remove dissolved substances."),
 ("The concentration of a solution containing 0.5 mol of NaCl in 250 cm^{3} of solution is",
  ["2 mol dm^{-3}", "0.5 mol dm^{-3}", "0.125 mol dm^{-3}", "1 mol dm^{-3}"], 0,
  "250 cm^{3} = 0.25 dm^{3}; concentration = 0.5 ÷ 0.25 = 2 mol dm^{-3}."),
 # ch4 waves
 ("A sound wave of frequency 500 Hz travels at 340 m s^{-1}. Its wavelength is",
  ["0.68 m", "1.47 m", "170 000 m", "840 m"], 0,
  "v = fλ, so λ = v ÷ f = 340 ÷ 500 = 0.68 m."),
 ("Sound cannot travel through",
  ["a vacuum", "water", "steel", "air"], 0,
  "Sound is a mechanical (longitudinal) wave and needs a medium; in the bell-jar experiment the sound fades as air is pumped out."),
 ("The pitch of a sound depends on its",
  ["frequency", "amplitude", "speed", "wave shape only"], 0,
  "Pitch rises with frequency; loudness depends on amplitude; quality (timbre) depends on the wave shape."),
 # ch5 optics
 ("The image formed by a plane mirror is",
  ["virtual, upright and laterally inverted", "real and inverted", "virtual and magnified", "real and diminished"], 0,
  "A plane mirror gives a virtual, upright, same-size image as far behind the mirror as the object is in front, laterally inverted."),
 ("A convex mirror is used as a rear-view mirror in vehicles because it",
  ["gives a wide field of view", "gives a magnified image", "forms real images", "converges light"], 0,
  "A convex mirror always forms an upright, diminished, virtual image and shows a wide area behind the vehicle."),
 ("Light travels from glass to air. Total internal reflection occurs when the angle of incidence is",
  ["greater than the critical angle", "equal to zero", "less than the critical angle", "exactly 45° always"], 0,
  "Total internal reflection needs light going from a denser to a less dense medium with the angle of incidence greater than the critical angle (about 42° for glass)."),
 ("An object is placed between F and 2F of a convex lens. The image is",
  ["real, inverted and magnified", "virtual and upright", "real, inverted and diminished", "at infinity"], 0,
  "Object between F and 2F gives a real, inverted, magnified image beyond 2F; this is used in projectors."),
 # ch6 body
 ("Which enzyme begins the digestion of protein in the stomach?",
  ["pepsin", "salivary amylase", "lipase", "maltase"], 0,
  "Pepsin works in the acidic stomach (HCl) to break proteins into polypeptides."),
 ("The functional unit of the kidney is the",
  ["nephron", "alveolus", "villus", "neuron"], 0,
  "Each kidney has about a million nephrons, where ultrafiltration and selective reabsorption take place."),
 ("Which part of the brain controls balance and coordination of movement?",
  ["cerebellum", "cerebrum", "medulla oblongata", "spinal cord"], 0,
  "Cerebellum: balance and coordination. Medulla: heartbeat and breathing. Cerebrum: thinking and voluntary actions."),
 ("A shortage of insulin causes",
  ["diabetes mellitus", "goitre", "anaemia", "night blindness"], 0,
  "Insulin from the beta cells of the pancreas lowers blood glucose; without it glucose stays high (diabetes)."),
 # ch7 acids
 ("A solution with pH 3 is",
  ["acidic", "neutral", "weakly basic", "strongly basic"], 0,
  "pH below 7 is acidic, 7 is neutral and above 7 is basic."),
 ("The salt formed when hydrochloric acid neutralises potassium hydroxide is",
  ["potassium chloride", "potassium sulphate", "sodium chloride", "potassium nitrate"], 0,
  "HCl + KOH → KCl + H2O. The metal comes from the base and the non-metal part from the acid."),
 ("When dilute hydrochloric acid reacts with calcium carbonate, the gas released",
  ["turns lime water milky", "burns with a pop sound", "relights a glowing splint", "bleaches litmus"], 0,
  "Acid + carbonate → salt + water + carbon dioxide; CO2 turns lime water milky."),
 # ch8 heat changes
 ("Which of the following is an endothermic process?",
  ["dissolving ammonium chloride in water", "burning methane", "neutralising an acid with a base", "adding water to quicklime"], 0,
  "Dissolving NH4Cl absorbs heat, so the solution gets colder. The others give out heat."),
 ("In an experiment 100 cm^{3} of solution rose by 5 °C. Taking the mass as 0.1 kg and c = 4200 J kg^{-1} °C^{-1}, the heat released is",
  ["2100 J", "420 J", "21 000 J", "4200 J"], 0,
  "Q = mcθ = 0.1 × 4200 × 5 = 2100 J."),
 # ch9 heat
 ("A temperature of 27 °C on the Kelvin scale is",
  ["300 K", "246 K", "27 K", "273 K"], 0,
  "T = θ + 273 = 27 + 273 = 300 K."),
 ("While ice is melting at 0 °C, the heat supplied is used to",
  ["break the bonds between particles", "raise the temperature", "increase the mass", "lower the boiling point"], 0,
  "During a change of state the temperature stays constant; the latent heat overcomes the forces between particles."),
 ("A vacuum flask reduces heat transfer by conduction and convection mainly because of the",
  ["vacuum between the walls", "silvered surfaces", "plastic cap only", "outer metal case"], 0,
  "There are no particles in a vacuum to conduct or form convection currents; silvering reduces radiation."),
 # ch10 power
 ("A 2 kW kettle is used for 30 minutes. The energy used is",
  ["1 kWh", "60 kWh", "2 kWh", "0.5 kWh"], 0,
  "Energy (kWh) = power (kW) × time (h) = 2 × 0.5 = 1 kWh (1 unit)."),
 ("In domestic wiring, switches and fuses are connected in the",
  ["live wire", "neutral wire", "earth wire", "any wire"], 0,
  "Switching and fusing the live wire makes the appliance safe (no high voltage) when the switch is off or the fuse blows."),
 ("The device in a house that cuts off the supply when current leaks to earth is the",
  ["RCCB", "kWh meter", "isolator", "MCB for lights only"], 0,
  "The residual current circuit breaker trips at about 30-35 mA leakage, protecting people from electric shock."),
 # ch11 electronics
 ("To make an n-type semiconductor, silicon is doped with",
  ["phosphorus", "boron", "aluminium", "gallium"], 0,
  "Group V elements (P, As, Sb) give an extra free electron; group III elements make p-type material."),
 ("A diode conducts when it is",
  ["forward biased", "reverse biased", "unconnected", "heated only"], 0,
  "In forward bias (p-side to +) the depletion layer narrows and current flows once the barrier voltage (0.7 V for Si) is exceeded."),
 # ch12 electrochemistry
 ("In a simple zinc-copper cell, the negative terminal is",
  ["zinc", "copper", "dilute sulphuric acid", "the wire"], 0,
  "Zinc is higher in the activity series, so it gives up electrons (anode, negative terminal); electrons flow through the wire to copper."),
 ("In electroplating a spoon with silver, the spoon is made the",
  ["cathode", "anode", "electrolyte", "salt bridge"], 0,
  "The object to be plated is the cathode, where metal ions are reduced and deposited; the plating metal is the anode."),
 # ch13 electromagnetism
 ("A transformer has 100 primary turns and 2000 secondary turns. With 12 V AC input, the output is",
  ["240 V", "0.6 V", "12 V", "2000 V"], 0,
  "Vs/Vp = Ns/Np, so Vs = 12 × 2000/100 = 240 V (a step-up transformer)."),
 # ch14 hydrocarbons
 ("The general formula of the alkanes is",
  ["C_{n}H_{2n+2}", "C_{n}H_{2n}", "C_{n}H_{2n-2}", "C_{n}H_{n}"], 0,
  "Alkanes have only single bonds: CH4, C2H6, C3H8 all fit C_{n}H_{2n+2}. Alkenes such as ethene fit C_{n}H_{2n}."),
 ("The monomer of PVC is",
  ["chloroethene", "ethene", "tetrafluoroethene", "isoprene"], 0,
  "PVC is polyvinyl chloride, made by polymerising chloroethene (C2H3Cl). Ethene gives polythene and C2F4 gives Teflon."),
 # ch15 biosphere
 ("About what percentage of energy is passed from one trophic level to the next?",
  ["10%", "50%", "90%", "100%"], 0,
  "Only about 10% passes on; about 90% is lost as heat at each level, so food chains rarely have more than five links."),
]

PART_A = [
 ("Human body processes", [
   ("(a) Name the part of the alimentary canal where each of the following happens.", 3, [
      "(i) Fatty acids and glycerol enter the lacteals.",
      "(ii) Bile from the gall bladder emulsifies fats.",
      "(iii) Most water is absorbed from undigested food."]),
   ("(b) Name the process in the nephron by which (i) small molecules are forced out of the glomerulus, (ii) all glucose is taken back into the blood.", 2, []),
   ("(c) State three ways the alveoli are adapted for gas exchange.", 3, []),
   ("(d) Name the hormone released by the pituitary when the body is short of water, and state its effect on the kidney.", 2, [])]),
 ("Chemistry: acids, heat of reaction and electrolysis", [
   ("(a) 50 cm^{3} of 1 mol dm^{-3} HCl is mixed with 50 cm^{3} of 1 mol dm^{-3} NaOH in a polystyrene cup. The temperature rises by 6.5 °C. (density of solution 1 g cm^{-3}, c = 4200 J kg^{-1} °C^{-1})", 5, [
      "(i) Write the balanced equation for the reaction.",
      "(ii) Calculate the heat released.",
      "(iii) Calculate the number of moles of water formed and the heat of neutralisation in kJ mol^{-1}.",
      "(iv) Why is a polystyrene cup used?"]),
   ("(b) Aqueous copper(II) sulphate is electrolysed with carbon electrodes.", 5, [
      "(i) Write the half reaction at the cathode.",
      "(ii) Name the gas given off at the anode.",
      "(iii) What happens to the blue colour of the solution? Give a reason.",
      "(iv) State one change in the result if copper electrodes were used instead."])]),
 ("Electricity at home and electronics", [
   ("A house uses a 1500 W iron for 2 hours, a 100 W television for 5 hours and ten 10 W LED bulbs for 6 hours each day.", 0, []),
   ("(a) Calculate the energy used per day in kWh.", 3, []),
   ("(b) Find the monthly (30-day) bill if each unit costs Rs. 25.", 1, []),
   ("(c) The iron works on 230 V. Calculate the current it draws and state a suitable MCB rating for its socket circuit.", 2, []),
   ("(d) Draw the circuit of a full-wave bridge rectifier with a smoothing capacitor and state the purpose of the capacitor.", 4, [])]),
 ("Waves, light and heat", [
   ("(a) A tuning fork of 256 Hz produces a sound of wavelength 1.3 m in air.", 3, [
      "(i) Calculate the speed of sound.",
      "(ii) Is this a transverse or longitudinal wave? Explain."]),
   ("(b) An object 2 cm tall is placed 30 cm from a convex lens of focal length 10 cm. Draw a ray diagram (or state) the nature and position of the image.", 3, []),
   ("(c) Calculate the heat needed to change 0.5 kg of ice at 0 °C into water at 20 °C. (L of ice = 3.36 × 10^{5} J kg^{-1}, c of water = 4200 J kg^{-1} K^{-1})", 4, [])]),
]

PART_B = [
 "Describe an experiment to show that light is necessary for photosynthesis, including how the plant is destarched, the use of a black paper cover and the steps of the starch test with reasons. Write the word and chemical equations for photosynthesis and give two ways in which the leaf is adapted for it.",
 "Explain the difference between homogeneous and heterogeneous mixtures with examples. Describe how you would separate (i) sand and salt, (ii) ethanol and water, (iii) the dyes in black ink. Calculate the mass of glucose needed to make 500 cm^{3} of 0.2 mol dm^{-3} glucose solution (C = 12, H = 1, O = 16).",
 "State Fleming's left-hand rule and Fleming's right-hand rule. Describe the structure and working of a simple DC motor, including the function of the split-ring commutator. Explain why electricity is transmitted at high voltage and the role of transformers in the national grid.",
 "Define hydrocarbons and alkanes. Draw the structural formulae of methane, ethane and ethene, and explain the difference between complete and incomplete combustion with equations. Explain what is meant by polymerisation using ethene, list three uses of polymers and describe two environmental problems caused by plastics and how they can be reduced.",
 "Explain the terms population, community and ecosystem. Draw a food chain of four links and an energy pyramid for it, and explain why the energy pyramid is always upright. Describe how acid rain and the greenhouse effect are caused and suggest four actions that support sustainable development.",
]

MARK_A = [
 ["(a) (i) ileum (small intestine) (ii) duodenum (iii) large intestine (colon) - 1 each",
  "(b) (i) ultrafiltration (ii) selective reabsorption - 1 each",
  "(c) any 3: thin walls (one cell thick); moist surface; large surface area (many alveoli); rich blood capillary supply; well ventilated - 1 each",
  "(d) ADH (antidiuretic hormone) - 1; more water is reabsorbed in the kidney tubules, so less, more concentrated urine - 1"],
 ["(a) (i) HCl + NaOH → NaCl + H2O - 1 (ii) m = 100 g = 0.1 kg; Q = 0.1 × 4200 × 6.5 = 2730 J - 2 (iii) moles = 1 × 0.05 = 0.05 mol; 2730 ÷ 0.05 = 54 600 J = 54.6 kJ mol^{-1} - 1 (iv) polystyrene is a poor conductor, so little heat is lost - 1",
  "(b) (i) Cu^{2+} + 2e → Cu - 1 (ii) oxygen - 1 (iii) fades - 1; Cu^{2+} ions are removed as copper is deposited - 1 (iv) the copper anode dissolves / no oxygen is evolved / the blue colour stays the same - 1"],
 ["(a) iron 1.5 × 2 = 3 kWh; TV 0.1 × 5 = 0.5 kWh; bulbs 10 × 0.01 × 6 = 0.6 kWh; total 4.1 kWh - 3",
  "(b) 4.1 × 30 = 123 units × Rs. 25 = Rs. 3075 - 1",
  "(c) I = P/V = 1500/230 = 6.5 A - 1; 13 A (socket circuit) MCB - 1",
  "(d) four diodes in a bridge with AC input on one diagonal and load on the other, correct diode directions - 2; capacitor in parallel with the load - 1; smooths the output / reduces ripple - 1"],
 ["(a) (i) v = fλ = 256 × 1.3 = 332.8 m s^{-1} (about 333) - 2 (ii) longitudinal; air particles vibrate parallel to the direction of the wave, forming compressions and rarefactions - 1",
  "(b) object beyond 2F (2F = 20 cm) - 1; image between F and 2F, at 15 cm, on the other side - 1; real, inverted, diminished (1 cm tall) - 1",
  "(c) melting: Q1 = mL = 0.5 × 3.36 × 10^{5} = 168 000 J - 2; heating: Q2 = mcθ = 0.5 × 4200 × 20 = 42 000 J - 1; total 210 000 J - 1"],
]

MARK_B = [
 "Destarch: keep the potted plant in the dark for 48 hours so stored starch is used up - 2. Cover part of a leaf on both sides with black paper; expose to sunlight for some hours - 2. Starch test: boil the leaf in water (kill, soften, make permeable) - 1; boil in alcohol in a water bath (remove chlorophyll; alcohol is flammable) - 1; wash in warm water (soften) - 1; add iodine - 1. Result: covered part stays brown, uncovered part blue-black, so light is necessary - 2. Equations: carbon dioxide + water → glucose + oxygen (light, chlorophyll); 6CO2 + 6H2O → C6H12O6 + 6O2 - 2. Adaptations (any 2): broad, thin lamina; many chloroplasts in palisade cells; stomata; veins (xylem and phloem); air spaces - 2. Max 15.",
 "Homogeneous: uniform composition throughout (salt solution, air, brass); heterogeneous: composition varies (sand in water, oil and water, mortar) - 3. (i) add water, stir, filter (sand left), evaporate filtrate (salt) - 3. (ii) fractional distillation: ethanol (78 °C) distils first - 2. (iii) paper chromatography: spot ink above solvent level, dyes separate by different solubility / speed - 2. Calculation: moles = 0.2 × 0.5 = 0.1 mol - 2; Mr of C6H12O6 = 72 + 12 + 96 = 180 - 1; mass = 0.1 × 180 = 18 g - 2.",
 "Left-hand rule: thumb, first and second fingers at right angles; first finger = field, second = current, thumb = force (motion) - 2. Right-hand rule: thumb = motion, first = field, second = induced current - 2. Motor: coil (armature) on an axle between magnet poles; split-ring commutator; carbon brushes; current in the coil gives forces in opposite directions on the two sides forming a couple; coil rotates - 4. Commutator reverses the current every half turn so the coil keeps turning one way - 2. High voltage: for the same power, current is small, so less heat (I^{2}R) is lost in cables - 2. Step-up transformers at power stations (to 132/220 kV), step-down at sub-stations and to 230 V for homes; transformers work only with AC - 3.",
 "Hydrocarbons: compounds of carbon and hydrogen only; alkanes: hydrocarbons with only single C–C bonds, C_{n}H_{2n+2} - 2. Structures of CH4, C2H6 and C2H4 (C=C) - 3. Complete combustion (plenty of oxygen, blue flame): CH4 + 2O2 → CO2 + 2H2O; incomplete (limited oxygen): CO and soot (C), yellow smoky flame - 3. Polymerisation: many ethene monomers join by opening the double bond to form polythene, n CH2=CH2 → -(CH2-CH2)n- - 3. Uses (any 3): bags, pipes (PVC), non-stick pans (Teflon), insulation, containers, tyres - 1. Problems: non-biodegradable, block drains and harm animals; burning gives toxic gases - 2. Reduce: reduce, reuse, recycle; biodegradable / photodegradable polymers - 1.",
 "Population: organisms of one species in one area at one time; community: populations of different species interacting in an area; ecosystem: communities plus the non-living environment - 3. Food chain e.g. grass → grasshopper → frog → snake - 2; energy pyramid with producers widest at the base - 2. Always upright: only about 10% of energy passes up; about 90% lost as heat at each level - 2. Acid rain: SO2 and NO2 from burning fossil fuels dissolve in rain to form sulphuric and nitric acids - 2. Greenhouse effect: CO2, CH4, CFC and water vapour trap heat radiated by the earth, causing global warming - 2. Sustainable actions (any 4): reforestation, 4R waste management, organic fertiliser, biological pest control, renewable energy, shorter food miles, energy efficiency - 2.",
]

PART_A_FULL = [
 ("Human body processes", [
  ("(a)", ["(i) Ileum: the villi absorb digested food; fatty acids and glycerol pass into the lacteals (lymph vessels).",
           "(ii) Duodenum: bile from the liver, stored in the gall bladder, breaks fat into tiny droplets (emulsification), increasing the surface area for lipase.",
           "(iii) Large intestine (colon): absorbs most of the remaining water, forming faeces."]),
  ("(b)", ["(i) Ultrafiltration: the efferent arteriole is narrower than the afferent arteriole, so high pressure forces water, glucose, salts and urea out of the glomerulus into Bowman's capsule; proteins and cells stay in the blood.",
           "(ii) Selective reabsorption: all glucose and amino acids and about 90% of the water are taken back into the blood from the tubule."]),
  ("(c)", ["Walls are one cell thick, so the diffusion distance is short; the surface is moist, so gases dissolve; millions of alveoli give a very large surface area; a dense capillary network keeps a steep concentration gradient."]),
  ("(d)", ["ADH (antidiuretic hormone) from the pituitary gland. It makes the kidney tubules reabsorb more water, so a small volume of concentrated urine is produced and body water is conserved."]),
 ]),
 ("Chemistry: acids, heat of reaction and electrolysis", [
  ("(a)", ["(i) HCl(aq) + NaOH(aq) → NaCl(aq) + H2O(l).",
           "(ii) Total volume 100 cm^{3} → mass 100 g = 0.1 kg. Q = mcθ = 0.1 × 4200 × 6.5 = 2730 J.",
           "(iii) Moles of HCl = 1 × 50/1000 = 0.05 mol, so 0.05 mol of water forms. Heat of neutralisation = 2730 ÷ 0.05 = 54 600 J mol^{-1} = 54.6 kJ mol^{-1} (heat released).",
           "(iv) Polystyrene is a good insulator and has low heat capacity, so very little of the heat produced escapes or is absorbed by the cup."]),
  ("(b)", ["(i) Cathode: Cu^{2+}(aq) + 2e → Cu(s); a pink-brown layer of copper forms.",
           "(ii) Anode: oxygen gas (from OH^{-} ions: 4OH^{-} → 2H2O + O2 + 4e).",
           "(iii) The blue colour fades, because the blue Cu^{2+} ions are removed from the solution as copper is deposited.",
           "(iv) With copper electrodes the anode dissolves (Cu → Cu^{2+} + 2e) instead of giving oxygen, so the concentration of Cu^{2+} and the blue colour stay constant (the principle of refining and plating)."]),
 ]),
 ("Electricity at home and electronics", [
  ("(a)", ["Iron: 1.5 kW × 2 h = 3.0 kWh.", "TV: 0.1 kW × 5 h = 0.5 kWh.", "Bulbs: 10 × 0.01 kW × 6 h = 0.6 kWh.", "Total = 4.1 kWh per day."]),
  ("(b)", ["30 days × 4.1 = 123 kWh = 123 units; 123 × Rs. 25 = Rs. 3075."]),
  ("(c)", ["I = P ÷ V = 1500 ÷ 230 ≈ 6.5 A. The iron uses a socket circuit, protected by a 13 A MCB (higher than 6.5 A, lower than the cable rating)."]),
  ("(d)", ["Four diodes in a bridge: AC supply across one pair of opposite corners, the load across the other pair, diodes arranged so that two conduct in each half cycle and current always flows the same way through the load.",
           "A large capacitor (about 1000 μF) connected in parallel with the load charges at the peaks and discharges between them, smoothing the output (reducing ripple)."]),
 ]),
 ("Waves, light and heat", [
  ("(a)", ["(i) v = fλ = 256 × 1.3 = 332.8 m s^{-1} ≈ 333 m s^{-1}.",
           "(ii) Longitudinal: the air particles vibrate back and forth parallel to the direction the wave travels, forming compressions and rarefactions."]),
  ("(b)", ["f = 10 cm, so 2F is at 20 cm; the object (30 cm) is beyond 2F.",
           "Using 1/v = 1/f − 1/u (real-is-positive): 1/v = 1/10 − 1/30 = 2/30, v = 15 cm. Magnification = 15/30 = 0.5, so the image is 1 cm tall.",
           "The image is real, inverted and diminished, formed between F and 2F on the other side of the lens (as in a camera)."]),
  ("(c)", ["Melting at 0 °C: Q1 = mL = 0.5 × 3.36 × 10^{5} = 168 000 J.",
           "Warming water 0 → 20 °C: Q2 = mcθ = 0.5 × 4200 × 20 = 42 000 J.",
           "Total = 168 000 + 42 000 = 210 000 J (2.1 × 10^{5} J)."]),
 ]),
]

PART_B_FULL = [
 ("Light is necessary for photosynthesis", [
  "Destarching: keep a potted plant in darkness for about 48 hours. With no light it cannot photosynthesise and uses up its stored starch, so any starch found later must have been made during the experiment.",
  "Set-up: cover part of one leaf on both sides with a strip of black paper held by clips, and place the plant in bright sunlight for 4–6 hours. The covered part gets no light; the uncovered part acts as the control.",
  "Starch test: (1) boil the leaf in water for a minute to kill it, stop reactions and make the cells permeable; (2) boil it in alcohol in a hot-water bath to remove the chlorophyll (alcohol is flammable, so never heat it directly); (3) dip it in warm water to soften it; (4) spread it on a tile and add iodine solution.",
  "Result: the uncovered part turns blue-black (starch present) while the covered part stays yellow-brown (no starch). Conclusion: light is necessary for photosynthesis.",
  "Equations: carbon dioxide + water → glucose + oxygen (in light, with chlorophyll); 6CO2 + 6H2O → C6H12O6 + 6O2.",
  "Leaf adaptations: a broad, thin lamina gives a large surface for light and a short path for CO2; palisade cells packed with chloroplasts; stomata for gas exchange; veins bring water and carry away sugar; air spaces in the spongy mesophyll."]),
 ("Mixtures, separation and concentration", [
  "A homogeneous mixture has the same composition, colour and density throughout (salt water, air, brass). A heterogeneous mixture has parts with different composition that can often be seen (sand in water, oil and water, cement mortar).",
  "(i) Sand and salt: add water and stir so the salt dissolves; filter – sand remains on the filter paper; evaporate (or crystallise) the filtrate to obtain the salt.",
  "(ii) Ethanol and water: fractional distillation. Ethanol (boiling point 78 °C) vaporises first, passes up the fractionating column and condenses in the condenser; water (100 °C) remains.",
  "(iii) Dyes in black ink: paper chromatography. Put a small spot of ink on a pencil line above the solvent level; as the solvent rises the dyes travel different distances because of their different solubilities and attraction to the paper.",
  "Calculation: 500 cm^{3} = 0.5 dm^{3}; moles = C × V = 0.2 × 0.5 = 0.1 mol. Mr of C6H12O6 = 6(12) + 12(1) + 6(16) = 180. Mass = 0.1 × 180 = 18 g. Dissolve 18 g of glucose in water and make up to 500 cm^{3} in a volumetric flask."]),
 ("Motor rule, generator rule, DC motor and transmission", [
  "Fleming's left-hand rule (motor effect): hold the thumb, first finger and second finger of the left hand at right angles; the First finger points along the Field, the seCond finger along the Current and the thumb gives the direction of the force (motion).",
  "Fleming's right-hand rule (generator effect): with the right hand, the thumb gives the motion of the conductor, the first finger the field and the second finger the induced current.",
  "DC motor: a rectangular coil (armature) on an axle lies between the poles of a magnet. Its ends connect to the two halves of a split-ring commutator, which touch fixed carbon brushes connected to the battery. Current flows in opposite directions in the two sides of the coil, so the forces on them are opposite and form a couple that rotates the coil.",
  "Every half turn the commutator halves swap brushes, reversing the current in the coil, so the couple always acts in the same direction and the motor keeps turning one way.",
  "Transmission: power P = VI, so at very high voltage the same power is carried by a small current. Heat loss in cables is I^{2}R, so a small current wastes far less energy and thinner cables can be used.",
  "Step-up transformers at the power station raise the voltage to 132 or 220 kV; step-down transformers at sub-stations lower it to 33 or 11 kV and finally to 230 V for homes. Transformers need a changing magnetic field, so they work only with AC."]),
 ("Hydrocarbons, combustion and polymers", [
  "Hydrocarbons contain only carbon and hydrogen. Alkanes are hydrocarbons in which all carbon-carbon bonds are single; general formula C_{n}H_{2n+2} (methane CH4, ethane C2H6, propane C3H8).",
  "Structures: methane – one C with four H on single bonds; ethane – two C joined by a single bond, each with three H; ethene – two C joined by a double bond (C=C), each with two H.",
  "Complete combustion in plenty of oxygen gives carbon dioxide and water and a blue flame: CH4 + 2O2 → CO2 + 2H2O. Incomplete combustion in limited oxygen gives poisonous carbon monoxide and soot (carbon) and a yellow, smoky flame: 2CH4 + 3O2 → 2CO + 4H2O.",
  "Polymerisation: many small molecules (monomers) join to form a very long chain (polymer). In ethene the C=C double bond opens and the units link: n CH2=CH2 → -(CH2-CH2)n-, giving polythene.",
  "Uses: polythene bags and containers, PVC water pipes and cable insulation, Teflon non-stick pans, synthetic rubber tyres.",
  "Problems: most plastics are non-biodegradable, so they block drains (mosquito breeding, floods) and kill animals that swallow them; burning them releases toxic gases such as dioxins. Solutions: reduce use, reuse and recycle; sort waste; use biodegradable or photodegradable polymers and cloth or paper bags."]),
 ("Levels of organisation, energy flow and sustainability", [
  "Population: all organisms of one species living in a particular area at a particular time (e.g. elephants of Yala in 2011). Community: all the populations of different species interacting in an area. Ecosystem: the community together with the non-living (abiotic) environment it interacts with.",
  "Food chain: grass → grasshopper → frog → snake. The energy pyramid has grass (producers) as the widest bar at the bottom, then grasshoppers, frogs and snakes in narrower bars above (units kJ m^{-2} yr^{-1}).",
  "An energy pyramid is always upright because only about 10% of the energy in one trophic level passes to the next; about 90% is lost as heat in respiration, movement and waste. Each higher level therefore always has less energy.",
  "Acid rain: burning fossil fuels releases sulphur dioxide and nitrogen oxides, which dissolve in rain to form sulphurous/sulphuric and nitric acids, lowering the pH below 5.6. It damages buildings, statues, plants and aquatic life.",
  "Greenhouse effect: CO2, methane, CFC and water vapour absorb heat radiated by the earth and re-radiate it back. Extra greenhouse gases from fuel burning, deforestation and decay increase this, causing global warming, melting ice and sea-level rise.",
  "Sustainable development actions: reforestation; the 4R method (reduce, reuse, recycle, replace); organic fertilisers and biological pest control; renewable energy and energy-efficient appliances; buying local food to shorten food miles; protecting traditional tank systems."]),
]
