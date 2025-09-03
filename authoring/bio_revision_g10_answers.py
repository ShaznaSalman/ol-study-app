# -*- coding: utf-8 -*-
"""Worked answers for the Grade 10 Science biology revision sheet (PGC Kurunegala, 34-E)."""
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, black, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, KeepTogether)

ACC = HexColor('#0e6b6b'); MUT = HexColor('#555555'); GRN = HexColor('#1f6f3d')
H1 = ParagraphStyle('H1', fontName='Helvetica-Bold', fontSize=15, leading=19, alignment=1)
H2 = ParagraphStyle('H2', fontName='Helvetica', fontSize=10, leading=13, alignment=1, textColor=MUT)
SEC = ParagraphStyle('SEC', fontName='Helvetica-Bold', fontSize=12, leading=15, textColor=ACC, spaceBefore=9, spaceAfter=3)
Q = ParagraphStyle('Q', fontName='Helvetica-Bold', fontSize=9.6, leading=12.5, spaceBefore=4)
A = ParagraphStyle('A', fontName='Helvetica', fontSize=9.4, leading=12.6, leftIndent=12, textColor=black)
B = ParagraphStyle('B', parent=A, leftIndent=22, bulletIndent=12)
NOTE = ParagraphStyle('N', fontName='Helvetica-Oblique', fontSize=8.8, leading=11.5, leftIndent=12, textColor=MUT)
TC = ParagraphStyle('TC', fontName='Helvetica', fontSize=8.6, leading=10.8)
TH = ParagraphStyle('TH', fontName='Helvetica-Bold', fontSize=8.6, leading=10.8, textColor=white)

story = []
def sec(t): story.append(Paragraph(t, SEC))
def q(num, text, ans=None, bullets=None, note=None):
    blk = [Paragraph('%s %s' % (num, text), Q)]
    if ans: blk.append(Paragraph(ans, A))
    for b_ in bullets or []: blk.append(Paragraph(b_, B, bulletText='•'))
    if note: blk.append(Paragraph(note, NOTE))
    story.append(KeepTogether(blk))
def table(head, rows, widths):
    data = [[Paragraph(h, TH) for h in head]] + [[Paragraph(c, TC) for c in r] for r in rows]
    t = Table(data, colWidths=[w * mm for w in widths], repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), ACC), ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#9aa7a7')),
                           ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, HexColor('#f1f6f6')]),
                           ('LEFTPADDING', (0, 0), (-1, -1), 4), ('RIGHTPADDING', (0, 0), (-1, -1), 4)]))
    story.append(Spacer(1, 3)); story.append(t); story.append(Spacer(1, 3))

story += [Paragraph('Grade 10 Science — Biology Revision', H1),
          Paragraph('Answer Sheet with Explanations  •  for the President Girls\' College, Kurunegala revision paper (34-E)', H2),
          Spacer(1, 4), Table([['']], colWidths=[178 * mm], style=TableStyle([('LINEBELOW', (0, 0), (-1, -1), 1.1, ACC)])), Spacer(1, 4)]

# ---------------------------------------------------------------- 1
sec('1. Chemical Basis of Life')
q('1.', 'How many elements are present in nature?', '<b>92</b> naturally occurring elements.')
q('2.', 'How many elements are in the living body?', 'About <b>25</b> elements.')
q('3.', 'Most abundant elements in living matter?', '<b>Carbon, hydrogen, oxygen and nitrogen</b> (about 96% of body mass). Next come calcium, phosphorus, potassium and sulphur.')
q('4.', 'Four major biomolecules?', '<b>Carbohydrates, proteins, lipids and nucleic acids.</b>')
q('5.', 'Composition and examples of the biomolecules.')
table(['Biomolecule', 'Elements', 'Building unit', 'Examples'], [
    ['Carbohydrates', 'C, H, O (H : O = 2 : 1)', 'Monosaccharides', 'Glucose, sucrose, starch, cellulose'],
    ['Proteins', 'C, H, O, N (sometimes S)', 'Amino acids (about 20 kinds)', 'Enzymes, haemoglobin, keratin, albumin'],
    ['Lipids', 'C, H, O (much less O than carbohydrates)', 'Fatty acids + glycerol', 'Coconut oil, butter, animal fat, wax'],
    ['Nucleic acids', 'C, H, O, N, P', 'Nucleotides', 'DNA, RNA']], [30, 48, 42, 58])
q('6.', 'Types of carbohydrates with examples.')
table(['Type', 'Examples'], [
    ['Monosaccharides (simple sugars)', 'Glucose, fructose, galactose'],
    ['Disaccharides (two units)', 'Sucrose (glucose + fructose), maltose (glucose + glucose), lactose (glucose + galactose)'],
    ['Polysaccharides (many units)', 'Starch (plant store), glycogen (animal store), cellulose (plant cell wall)']], [60, 118])
q('7.', 'Compare the types of carbohydrates.')
table(['Feature', 'Monosaccharides', 'Disaccharides', 'Polysaccharides'], [
    ['Taste', 'Sweet', 'Sweet', 'Not sweet'],
    ['Solubility in water', 'Soluble', 'Soluble', 'Insoluble or slightly soluble'],
    ['Form', 'Crystalline', 'Crystalline', 'Non-crystalline (powder / fibres)'],
    ['Benedict\'s test', 'Positive (reducing)', 'Maltose and lactose positive; sucrose negative', 'Negative'],
    ['Size', 'Smallest', 'Two units', 'Very large molecules']], [34, 44, 52, 48])
q('8.', 'Roles of the biomolecules, minerals, vitamins and water.', bullets=[
    '<b>Carbohydrates:</b> main energy source (glucose); energy store (starch, glycogen); structure (cellulose).',
    '<b>Proteins:</b> growth and repair of tissues; enzymes and hormones; antibodies; transport (haemoglobin).',
    '<b>Lipids:</b> energy store (gives about twice the energy of carbohydrates); insulation; protect organs; part of cell membranes; dissolve vitamins A, D, E, K.',
    '<b>Nucleic acids:</b> DNA stores and passes on genetic information; RNA helps make proteins.',
    '<b>Minerals:</b> build bones and teeth (Ca, P); form haemoglobin (Fe); control body processes (Na, K, I).',
    '<b>Vitamins:</b> needed in small amounts to control metabolism and prevent deficiency diseases.',
    '<b>Water:</b> solvent, transport medium, temperature control, raw material for photosynthesis.'])
q('9.', 'Draw the structure of DNA and a nucleotide.', bullets=[
    '<b>Nucleotide:</b> draw a phosphate group joined to a pentose sugar, with a nitrogen base attached to the sugar.',
    '<b>DNA:</b> draw a double helix (twisted ladder). The two sides are sugar–phosphate chains. The rungs are paired bases: <b>A–T</b> and <b>C–G</b>.'],
    note='Proposed by Watson and Crick in 1953.')
q('10.', 'Enzymes as proteins that catalyse reactions.', 'Enzymes are <b>biological catalysts</b> made of protein. They speed up chemical reactions in cells without being used up. Each enzyme is <b>specific</b> to one substrate. They work best at an optimum temperature (about 37 °C in humans) and pH, and are destroyed by high temperature. Examples: amylase (starch to maltose), pepsin (protein), lipase (lipid).')
q('11.', 'Starch + amylase activity with iodine.')
table(['Time', 'Observation with iodine'], [
    ['After 2 minutes', 'Blue-black colour (starch present)'], ['After 4 minutes', 'Dark blue, slightly lighter'],
    ['After 6 minutes', 'Lighter blue / purple'], ['After 8 minutes', 'Very faint colour'],
    ['After 10 minutes', 'No blue-black; stays the yellow-brown colour of iodine']], [45, 133])
q('', 'a. Reason for observations 1 and 5.', 'At 2 minutes, most starch is still present, so iodine gives blue-black. By 10 minutes amylase has broken down all the starch, so there is no colour change.')
q('', 'b. Role of enzymes.', 'They speed up (catalyse) the reaction, so starch is digested quickly at body temperature.')
q('', 'c. End product.', '<b>Maltose</b> (a disaccharide sugar).')
q('12.', 'Unique properties of water important for life.', bullets=[
    '<b>Respiratory medium:</b> oxygen dissolves in water; gas exchange surfaces must be moist; fish use dissolved oxygen.',
    '<b>Solvent:</b> dissolves many substances, so reactions in cells take place in solution.',
    '<b>Thermal regulation:</b> high specific heat capacity keeps body temperature steady; evaporation of sweat cools the body.',
    '<b>Transport medium:</b> blood plasma, xylem and phloem carry dissolved substances.',
    '<b>Living medium:</b> many organisms live in water; ice floats and insulates water below so aquatic life survives.'])
q('13–14.', 'Importance of minerals and vitamins, and deficiencies.')
table(['Nutrient', 'Importance', 'Deficiency'], [
    ['Calcium', 'Bones, teeth, blood clotting, muscle contraction', 'Rickets, weak bones (osteoporosis)'],
    ['Iron', 'Making haemoglobin', 'Anaemia'],
    ['Iodine', 'Making thyroxine', 'Goitre'],
    ['Phosphorus', 'Bones, teeth, ATP, nucleic acids', 'Weak bones'],
    ['Vitamin A', 'Healthy eyes and skin', 'Night blindness'],
    ['Vitamin B1', 'Nerve function, energy release', 'Beriberi'],
    ['Vitamin C', 'Healthy gums, wound healing', 'Scurvy (bleeding gums)'],
    ['Vitamin D', 'Absorbing calcium', 'Rickets'],
    ['Vitamin K', 'Blood clotting', 'Bleeding, slow clotting']], [28, 80, 70])
q('15.', 'Food tests.')
table(['Food / element', 'Test', 'Observation (positive)', 'Other'], [
    ['Starch', 'Iodine solution', 'Blue-black colour', 'Done cold'],
    ['Sucrose', 'Boil with dilute HCl, neutralise with NaHCO3, then Benedict\'s test', 'Brick-red precipitate', 'Gives no result with Benedict\'s directly'],
    ['Glucose', 'Benedict\'s solution, heat', 'Blue → green → yellow → brick-red precipitate', 'Reducing sugar'],
    ['Protein', 'Biuret test (NaOH + dilute CuSO4)', 'Violet / purple colour', 'Not heated'],
    ['Lipids', 'Sudan III; or grease-spot test', 'Red layer on top; translucent spot on paper', 'Spot stays when dry'],
    ['Water', 'Anhydrous copper sulphate (or cobalt chloride paper)', 'White → blue (paper blue → pink)', ''],
    ['Nitrogen', 'Heat with soda lime', 'Ammonia gas turns moist red litmus blue', 'Shows protein'],
    ['Carbon', 'Heat strongly (with CuO); pass gas into lime water', 'Lime water turns milky (or food chars black)', 'CO2 released']], [26, 58, 54, 40])

# ---------------------------------------------------------------- 2
sec('2. Structure of Plant and Animal Cells')
q('1 / 7.', 'Concept of a typical cell.', 'No single cell has every feature. A <b>typical cell</b> is a model cell drawn with all the common structures found in plant or animal cells.')
q('2.', 'Who first discovered the cell?', '<b>Robert Hooke</b> (1665), looking at cork with his microscope.')
q('3.', 'Who introduced the cell theory?', '<b>Matthias Schleiden</b> (plants, 1838) and <b>Theodor Schwann</b> (animals, 1839); <b>Rudolf Virchow</b> added the third point (1855).')
q('4.', 'Three points of the cell theory.', bullets=['All living organisms are made of one or more cells.', 'The cell is the basic structural and functional unit of life.', 'All cells arise from pre-existing cells.'])
q('5.', 'Observing cells with a compound microscope.', bullets=[
    '1. Place a thin onion peel (or cheek cells scraped with a clean spatula) in a drop of water on a clean slide.',
    '2. Stain: iodine for onion; methylene blue for cheek cells.',
    '3. Lower a cover slip at an angle to avoid air bubbles; remove extra liquid with filter paper.',
    '4. Observe first under low power, then under high power.'])
q('6.', 'Outline cheek cells and onion peel cells.', bullets=[
    '<b>Cheek cell:</b> irregular, flat, rounded shape; cell membrane; cytoplasm; central nucleus; no cell wall.',
    '<b>Onion peel cell:</b> rectangular cells in rows like bricks; cell wall; cytoplasm along the edge; nucleus at one side; large central vacuole; no chloroplasts.'])
q('8.', 'Similarities and differences of plant and animal cells.')
table(['Feature', 'Plant cell', 'Animal cell'], [
    ['Cell wall', 'Present (cellulose)', 'Absent'], ['Chloroplasts', 'Present in green cells', 'Absent'],
    ['Vacuole', 'Large, central, permanent', 'Small, temporary or absent'], ['Centrioles', 'Absent', 'Present'],
    ['Shape', 'Fixed, regular', 'Irregular, varies'], ['Food store', 'Starch', 'Glycogen'],
    ['Similar in both', 'Cell membrane, cytoplasm, nucleus, mitochondria, ribosomes, ER, Golgi body', '']], [36, 72, 70])
q('9.', 'Organelles seen with light vs electron microscope.', bullets=[
    '<b>Light microscope:</b> cell wall, cell membrane (as an edge), cytoplasm, nucleus, chloroplasts, vacuole.',
    '<b>Electron microscope only:</b> mitochondria detail, ribosomes, endoplasmic reticulum, Golgi body, lysosomes, centrioles, nuclear membrane detail.'])
q('10.', 'Structure of a chromosome.', 'Draw an X shape: two <b>chromatids</b> joined at the <b>centromere</b>. Label chromatid, centromere and genes (DNA). Each chromosome is made of DNA coiled around proteins.')
q('11.', 'Non-living parts of a cell.', '<b>Cell wall</b>, <b>vacuole (cell sap)</b>, starch grains, oil droplets and crystals.')
q('12.', 'Structure and function of organelles.')
table(['Organelle', 'Function'], [
    ['Cell membrane', 'Controls what enters and leaves (selectively permeable)'], ['Cell wall', 'Support and shape; fully permeable'],
    ['Nucleus', 'Controls cell activities; holds chromosomes (DNA)'], ['Mitochondria', 'Aerobic respiration; releases energy (ATP)'],
    ['Chloroplast', 'Photosynthesis'], ['Ribosomes', 'Protein synthesis'],
    ['Endoplasmic reticulum', 'Transport inside the cell; rough ER has ribosomes'], ['Golgi body', 'Packages and secretes substances'],
    ['Lysosomes', 'Digest worn-out parts and foreign material'], ['Vacuole', 'Stores water and salts; keeps cell turgid'],
    ['Centrioles', 'Form spindle fibres in animal cell division']], [45, 133])
q('13.', 'Cell growth and cell division.', '<b>Cell growth</b> is an increase in cell size as new materials are made. When a cell reaches a certain size it divides. <b>Cell division</b> makes new cells for growth, repair and reproduction.')
q('14–15.', 'Mitosis and meiosis compared.')
table(['Feature', 'Mitosis', 'Meiosis'], [
    ['Where', 'Body (somatic) cells: root and shoot tips, skin', 'Reproductive organs (anther, ovary, testis)'],
    ['Number of divisions', 'One', 'Two'], ['Daughter cells', '2', '4'],
    ['Chromosome number', 'Same as parent (2n)', 'Half of parent (n)'],
    ['Daughter cells are', 'Identical to the parent', 'Different (variation)'], ['Purpose', 'Growth and repair; asexual reproduction', 'Forming gametes']], [40, 70, 68],
)
story.append(Paragraph('Diagram tip: for mitosis draw 1 cell → 2 identical cells; for meiosis draw 1 cell → 2 → 4 cells with half the chromosomes.', NOTE))

# ---------------------------------------------------------------- 3
sec('3. Characteristics of Living Matter')
q('1.', 'The eight characteristics.', bullets=[
    '<b>Cellular organisation:</b> made of cells; cell → tissue → organ → system → organism.',
    '<b>Nutrition:</b> obtaining food for energy and materials (autotrophs and heterotrophs).',
    '<b>Respiration:</b> releasing energy from food inside cells.',
    '<b>Sensitivity (irritability):</b> responding to stimuli.',
    '<b>Excretion:</b> removing metabolic wastes such as CO2 and urea.',
    '<b>Movement:</b> moving the body or its parts.',
    '<b>Reproduction:</b> producing offspring.',
    '<b>Growth and development:</b> irreversible increase in dry mass, and specialisation of cells.'])
q('2a.', 'Product identified by the frog apparatus.', '<b>Carbon dioxide.</b>')
table(['Vessel', 'Ingredient', 'Reason'], [
    ['A', 'Potassium hydroxide (KOH) solution', 'Absorbs CO2 from the air entering the system'],
    ['B', 'Lime water', 'Shows the air going to the frog has no CO2'],
    ['D', 'Lime water', 'Detects CO2 given out by the frog']], [18, 60, 100])
q('III.', 'Role of the last vessel (aspirator, labelled F).', 'Water flows out, so air is <b>drawn through</b> the apparatus continuously.',
  note='The paper says "E vessel"; the diagram labels the aspirator as F.')
q('IV.', 'Another organism for vessel C.', 'Germinating seeds, a mouse, an earthworm or a cockroach.')
q('V–VI.', 'Observations in B and D and reasons.', '<b>B stays clear</b> because KOH removed the CO2. <b>D turns milky</b> because the frog releases CO2 in respiration, forming calcium carbonate.')
q('02 I.', 'Aim of the KOH / germinating seeds activity.', 'To show that <b>oxygen is absorbed</b> during respiration.')
q('II.', 'Conclusion.', 'Germinating seeds take in oxygen when they respire.')
q('III.', 'Role of the rubber tubes.', 'They keep the flask <b>airtight</b> and allow the clip to be opened or closed to set the water level at the start.')
q('IV.', 'Observations in A and B.', '<b>A:</b> coloured water rises up the tube. <b>B:</b> no clear rise, as the CO2 released replaces the O2 used.')
q('VI.', 'Reason for KOH in A.', 'KOH absorbs the CO2 released, so the drop in gas volume shows only the oxygen used.')
q('VII.', 'Assumptions.', 'Temperature and air pressure stay constant; the apparatus is airtight; the seeds give out no other gas; KOH absorbs all the CO2.')
q('VIII.', 'Why germinating seeds?', 'They are alive and respire very fast, so the change is quick to see. They also do not photosynthesise.')
q('IX.', 'Why coloured water?', 'So the movement of the water level is easy to see.')
q('03 I.', 'Instrument.', '<b>Auxanometer</b> (arc auxanometer).')
q('II.', 'What it measures.', 'The <b>growth (increase in length)</b> of the plant stem.')
q('III.', 'Advantage of the pulley and indicator.', 'It <b>magnifies</b> a tiny growth, so it can be read easily on the scale.')
q('IV.', 'Three stages of growth and development.', '<b>Cell division</b>, <b>cell enlargement (elongation)</b> and <b>cell differentiation</b>.')

# ---------------------------------------------------------------- 4
sec('4. Classification of Organisms')
q('04 A i.', 'Four advantages of classification.', bullets=['Makes it easy to study the huge variety of organisms.', 'Shows relationships between organisms.', 'Helps identify new organisms.', 'Gives a common, worldwide way of naming and sharing information.'])
q('ii.', 'Three domains.', '<b>Bacteria, Archaea and Eukarya.</b>')
q('iii.', 'Four advantages of bacteria.', bullets=['Decompose dead matter and recycle nutrients.', 'Fix nitrogen (Rhizobium in legume roots).', 'Make curd, yoghurt, cheese and vinegar.', 'Produce antibiotics, vitamins, insulin and biogas.'])
q('iv.', 'Kingdom Protista.', 'Eukaryotic. Mostly unicellular; some multicellular without true tissues. May be autotrophic or heterotrophic. Examples: <b>Amoeba, Paramecium, Euglena, Chlamydomonas, Plasmodium</b>, seaweeds.')
q('v.', 'Mushroom.', 'Kingdom <b>Fungi</b>. Others: <b>yeast</b> and <b>bread mould (Mucor)</b>, or Penicillium.')
q('vi.', 'Feature dividing kingdom Plantae.', 'Presence or absence of <b>flowers</b>: flowering and non-flowering plants.')
q('vii.', 'Features of kingdom Plantae.', 'Multicellular eukaryotes; cellulose cell walls; chlorophyll in chloroplasts; autotrophic by photosynthesis; store food as starch.')
q('viii.', 'Plant dichotomous key.', bullets=['Plants → <b>Non-flowering plants</b> and <b>Flowering plants</b>.', 'Non-flowering → <b>Seedless plants</b> (mosses, ferns) and <b>Gymnosperms</b> (naked seeds: Cycas, Pinus).', 'Flowering → <b>Monocotyledons</b> and <b>Dicotyledons</b>.'])
q('B i.', 'Monocots vs dicots.')
table(['Feature', 'Monocotyledon', 'Dicotyledon'], [
    ['Cotyledons in seed', 'One', 'Two'], ['Root system', 'Fibrous (adventitious)', 'Tap root'], ['Leaf venation', 'Parallel', 'Reticulate (net)'],
    ['Floral parts', 'Usually in threes', 'Usually in fours or fives'], ['Secondary growth', 'Absent', 'Present'],
    ['Examples', 'Paddy, maize, coconut, grass', 'Mango, bean, jak, hibiscus'],
    ['Similarities', 'Both are flowering plants with seeds inside fruits, and both photosynthesise', '']], [40, 70, 68])
q('ii.', 'Angiosperms and gymnosperms.', '<b>Angiosperms</b> are flowering plants whose seeds are enclosed in a fruit. <b>Gymnosperms</b> are non-flowering seed plants whose seeds are naked (not in a fruit), e.g. Cycas, Pinus.')
q('5.', 'Animal kingdom dichotomous key.', bullets=['Animal kingdom → <b>Invertebrates</b> and <b>Vertebrates</b>.', 'Invertebrates → <b>Cnidaria, Annelida, Mollusca, Arthropoda, Echinodermata</b>.', 'Vertebrates → <b>Pisces, Amphibia, Reptilia, Aves, Mammalia</b>.'])
q('6 i.', 'Features of Arthropoda.', 'Jointed legs; segmented body; hard <b>exoskeleton of chitin</b>; bilateral symmetry; the largest phylum.')
q('ii.', 'Five arthropods.', 'Cockroach, butterfly, spider, crab, prawn, centipede, mosquito.')
q('iii.', 'Features of Annelida.', 'Long, cylindrical body divided into <b>ring-like segments</b>; moist skin for breathing; bristles (chaetae) in some; e.g. earthworm, leech.')
q('iv.', 'Features of Mollusca.', '<b>Soft, unsegmented body</b>, usually inside a <b>calcium carbonate shell</b>; muscular foot; e.g. snail, slug, oyster, squid.')
story.append(Paragraph('Question 6 v asks you to complete a table, but no table is printed in the paper.', NOTE))
q('7 i.', 'Vertebrate classes.')
table(['Feature', 'Pisces', 'Amphibia', 'Reptilia', 'Aves', 'Mammalia'], [
    ['Heart', '2 chambers', '3 chambers', '3 chambers (crocodile 4)', '4 chambers', '4 chambers'],
    ['Respiration', 'Gills', 'Gills (larva); lungs and skin (adult)', 'Lungs', 'Lungs with air sacs', 'Lungs'],
    ['Skin', 'Scales', 'Moist, smooth, no scales', 'Dry, horny scales', 'Feathers', 'Hair, glands'],
    ['Reproduction', 'External fertilisation; eggs in water', 'External; eggs in water; metamorphosis', 'Internal; shelled eggs on land', 'Internal; hard-shelled eggs', 'Internal; most give birth; milk'],
    ['Warm / cold blooded', 'Cold', 'Cold', 'Cold', 'Warm', 'Warm'],
    ['External ears', 'Absent', 'Absent', 'Absent', 'Absent', 'Present (pinna)']], [26, 27, 33, 32, 29, 31])
story.append(Paragraph('The table heading says "Phylum", but these five groups are classes of phylum Chordata.', NOTE))
q('ii.', 'Rules of binomial nomenclature.', bullets=['Two names: genus name, then species name.', 'Genus begins with a capital letter; species is all small letters.', 'Printed in italics, or underlined separately when handwritten.', 'Names are in Latin (or Latinised).'])
q('iii.', 'Scientific name of humans.', '<i>Homo sapiens</i>')

# ---------------------------------------------------------------- 5
sec('5. Reproduction in Plants')
q('6 A i.', 'Two main methods of reproduction.', '<b>Asexual</b> and <b>sexual</b> reproduction.')
q('ii.', 'Natural vegetative reproduction.', bullets=['Underground stems: ginger, potato, onion.', 'Bulbils: pineapple, Agave.', 'Leaves: Bryophyllum (akkapana).', 'Runners / suckers: grass, banana, gotukola.'])
q('iii.', 'Underground stem.', 'A stem that grows under the soil, stores food and has nodes, buds and scale leaves. It helps the plant survive bad seasons and reproduce.')
q('iv.', 'Uses.', 'Store food; survive unfavourable conditions; vegetative reproduction; used by people as food.')
q('v.', 'Four types.', '<b>Rhizome</b> (ginger, turmeric), <b>corm</b> (habarala, kiri ala), <b>bulb</b> (onion), <b>stem tuber</b> (potato).')
q('vi.', 'Advantages and disadvantages.', 'Advantages: quick growth from stored food; offspring identical to a good parent; survive dry seasons. Disadvantages: no variation; overcrowding; diseases pass to all offspring.')
q('7 i.', 'Artificial vegetative propagation.', 'Producing new plants from vegetative parts using methods made by people.')
q('ii.', 'Four methods.', '<b>Stem cuttings, layering, grafting, tissue culture.</b>')
q('iii.', 'Advantages and disadvantages.', 'Advantages: offspring keep the good parent features; faster fruiting; many plants from one parent; seedless varieties can be grown. Disadvantages: no variation; disease spreads easily; needs skill and care.')
q('iv.', 'Two types of layering.', '<b>Ground (soil) layering</b> and <b>aerial layering (marcotting)</b>.')
q('v.', 'Scion and stock.', 'The <b>stock</b> is the rooted lower plant. The <b>scion</b> is the shoot or bud of the desired plant joined onto it. Their cambium layers must touch.')
q('vi.', 'Steps of tissue culture.', 'Take a small tissue (explant) → sterilise it → grow it on a sterile nutrient medium with hormones → a <b>callus</b> forms → plantlets develop → harden them and plant out.')
q('8 i.', 'Sexual reproduction.', 'Reproduction in which male and female <b>gametes fuse</b> to form a zygote.')
q('ii.', 'Sexual organ of flowering plants.', 'The <b>flower</b>.')
q('iii–iv.', 'Flower, gynoecium and androecium diagrams.', 'Label: <b>sepal (calyx), petal (corolla), stamen</b> = anther + filament (androecium), <b>pistil</b> = stigma + style + ovary with ovules (gynoecium), receptacle and pedicel.')
q('v.', 'Male and female gametes.', 'Male: <b>male gamete (nucleus) in the pollen grain</b>. Female: <b>ovum (egg cell) in the ovule</b>.')
q('vi.', 'Functions of flower parts.')
table(['Part', 'Function'], [
    ['Anther', 'Produces pollen grains'], ['Stigma', 'Receives pollen grains'], ['Corolla', 'Attracts insects and protects inner parts'],
    ['Ovule', 'Contains the ovum; becomes the seed'], ['Calyx', 'Protects the flower in the bud stage'], ['Ovary', 'Holds ovules; becomes the fruit']], [40, 138])
q('II a.', 'Self- and cross-pollination.', '<b>Self-pollination:</b> pollen goes to the stigma of the same flower or another flower on the same plant. <b>Cross-pollination:</b> pollen goes to the stigma of a flower on another plant of the same species.')
q('b.', 'Adaptations that prevent self-pollination.', 'Unisexual flowers; self-sterility; hercogamy; dichogamy; extrose (outward-facing) anthers.')
q('c.', 'Terms.', bullets=[
    '<b>Unisexual:</b> flower has only stamens or only pistil.', '<b>Bisexual:</b> flower has both stamens and pistil.',
    '<b>Monoecious:</b> male and female flowers on the same plant (maize, coconut).', '<b>Dioecious:</b> male and female flowers on different plants (papaw).',
    '<b>Hercogamy:</b> a physical barrier between anther and stigma.', '<b>Dichogamy:</b> anthers and stigma mature at different times.',
    '<b>Self-sterility:</b> pollen cannot fertilise ovules of the same flower.'])
q('III.', 'Fertilisation and the changes that follow.', 'The pollen grain grows a pollen tube down the style into the ovule. A male gamete fuses with the ovum to form a <b>zygote</b>, which divides by mitosis into an <b>embryo</b>. Then: <b>ovary → fruit</b>, <b>ovary wall → fruit wall (pericarp)</b>, <b>ovule → seed</b>.')

sec('6. Dispersal of Fruits and Seeds')
q('1 i.', 'Dispersal.', 'Carrying fruits and seeds away from the parent plant. This reduces competition and lets plants colonise new places.')
q('ii.', 'Agents.', '<b>Wind, water, animals</b> and <b>explosion</b> (self-dispersal).')
table(['Method', 'Adaptations', 'Examples'], [
    ['Wind', 'Light; wings, hairs or parachutes', 'Hora, cotton, Tridax, kapok'],
    ['Water', 'Fibrous, air-filled, waterproof coat; floats', 'Coconut, lotus, mangrove'],
    ['Animals', 'Hooks or spines; or bright, fleshy, sweet fruits', 'Mango, guava, Desmodium, Xanthium'],
    ['Explosion', 'Pods dry and burst, throwing seeds', 'Balsam, okra, bean']], [28, 82, 68])

sec('7. Seed Germination')
q('1 i.', 'Factors needed.', '<b>Water, oxygen, a suitable temperature</b> and a living (viable) seed.')
q('ii.', 'Two types.', '<b>Epigeal</b> (cotyledons come above the soil, e.g. bean) and <b>hypogeal</b> (cotyledons stay in the soil, e.g. paddy, maize).')
q('iii.', 'Seed dormancy.', 'When a viable seed does not germinate even though conditions are suitable.')
q('iv.', 'Two causes.', 'Hard, impermeable seed coat; immature embryo; chemical inhibitors in the seed.')
q('v.', 'Breaking dormancy.', 'Soaking in water; scratching or chipping the seed coat; treating with hot water or acid; chilling; treating with plant hormones (gibberellin).')

# ---------------------------------------------------------------- 8
sec('8. Human Reproduction')
q('1 / 2 i.', 'Hormone for male secondary sexual characteristics.', '<b>Testosterone</b>.', note='Questions 1 and 2 in this section are printed twice; one answer covers both.')
q('ii.', 'Five male characteristics.', 'Deeper voice; facial and body hair; broader shoulders; muscle development; growth of the sex organs and start of sperm production.')
q('iii.', 'Female characteristics.', 'Breast development; wider hips; pubic and underarm hair; start of menstruation; fat under the skin.')
q('iv.', 'Hormone responsible.', '<b>Oestrogen</b> (with progesterone).')
q('3.', 'Labelling the reproductive systems.', bullets=[
    '<b>Female:</b> ovary, fallopian tube (oviduct), fimbriae, uterus, endometrium, cervix, vagina.',
    '<b>Male:</b> urinary bladder, seminal vesicle, prostate gland, vas deferens, urethra, penis, epididymis, testis, scrotum.'],
    note='The male diagram is numbered 1–8. Match each label to where its line points: bladder and seminal vesicle are at the top, testis and scrotum at the bottom.')
table(['Organ', 'Function'], [
    ['Testes', 'Produce sperm and testosterone'], ['Epididymis', 'Stores sperm until they mature'], ['Vas deferens', 'Carries sperm to the urethra'],
    ['Prostate gland', 'Secretes fluid that nourishes sperm and helps them move (part of semen)'], ['Penis', 'Passes semen into the vagina; passes urine'],
    ['Ovary', 'Produces ova; secretes oestrogen and progesterone'], ['Fallopian tube', 'Carries the ovum to the uterus; site of fertilisation'],
    ['Uterus', 'Embryo implants and develops'], ['Vagina', 'Receives sperm; birth canal']], [40, 138])
q('iii.', 'Functions of the male reproductive system.', 'Producing sperm, producing testosterone, and transferring sperm into the female body.')
q('4 i.', 'Menstrual cycle.', 'A cycle of changes in the ovary and uterus, repeating about every <b>28 days</b>, that prepares the body for pregnancy.')
q('ii.', 'Two locations.', 'The <b>ovary</b> and the <b>uterus</b>.')
table(['Phase', 'Hormone', 'Function'], [
    ['Follicular (ovary)', 'FSH; oestrogen', 'A Graafian follicle matures; ends in ovulation (LH surge)'],
    ['Luteal (ovary)', 'LH; progesterone', 'Corpus luteum forms and secretes progesterone'],
    ['Menstrual (uterus, ~4 days)', 'Fall in progesterone', 'Endometrium breaks down and bleeds out'],
    ['Proliferation (uterus, ~10 days)', 'Oestrogen', 'Endometrium is rebuilt and thickens'],
    ['Secretory (uterus, ~14 days)', 'Progesterone', 'Endometrium thickens further, becomes glandular and ready for implantation']], [48, 38, 92])
q('iv.', 'Sperm cell labels.', '<b>Head</b> (acrosome at the tip, nucleus), <b>middle piece</b> (mitochondria for energy), <b>tail</b> (for swimming).')
q('5 i.', 'Parturition.', 'The birth of a baby at the end of pregnancy (about 280 days).')
q('ii.', 'Fertilisation.', 'Fusion of a sperm with an ovum, usually in the fallopian tube.')
q('iii.', 'Fertilised egg.', '<b>Zygote</b>.')
q('iv.', 'Sexually transmitted diseases.')
table(['Disease', 'Pathogen'], [['Gonorrhoea', 'Bacterium: Neisseria gonorrhoeae'], ['Syphilis', 'Bacterium: Treponema pallidum'],
                                ['Herpes', 'Virus: Herpes simplex'], ['AIDS', 'Virus: HIV']], [50, 128])

# ---------------------------------------------------------------- 9
sec('9. Inheritance')
q('1–2.', 'Inheritance and heredity.', 'Inheritance is the passing of genetic information from parents to offspring. Heredity is the passing of traits from parents to offspring. Both answers are printed in the paper.')
q('3.', 'Father of inheritance.', '<b>Gregor Mendel</b>.')
q('4.', 'Common inherited characteristics.', 'Tongue rolling (folding), free or attached earlobes, dimples, curly or straight hair, eye colour.')
q('5.', 'Rare inherited characteristics.', 'Widow\'s peak, albinism, polydactyly (extra fingers), colour blindness, haemophilia.')
q('6.', 'Non-inherited characteristics.', 'Characters gained during life: scars, language spoken, skills, muscles from exercise, dyed hair.')
q('7.', 'Plant Mendel used.', 'The <b>garden pea</b>.')
q('8.', 'Why the garden pea?', 'Clear contrasting characters (tall/short); self-pollinating, so pure lines are easy; easy to cross by hand; short life cycle; many seeds.')
q('9.', 'Scientific name.', '<i>Pisum sativum</i>')
q('10.', 'Chromosome structure.', 'See Section 2, question 10: two chromatids joined at a centromere, made of DNA carrying genes.')
q('11.', 'Pure-breeding plant.', 'A plant that always produces offspring with the same character when self-pollinated, e.g. TT tall or tt short.')
q('12.', 'Homozygous and heterozygous.', '<b>Homozygous:</b> both genes for a character are the same (TT or tt). <b>Heterozygous:</b> the two genes are different (Tt).')
q('13 a.', 'Homozygous pure-breeding tall plant.', 'A tall plant with two dominant tall genes (<b>TT</b>); self-pollinated, it gives only tall plants.')
q('13 activity.', 'Bead probability (each vessel has equal red and white beads).')
table(['Outcome', 'Probability'], [['Red both times', '1/2 × 1/2 = <b>1/4</b>'], ['White both times', '<b>1/4</b>'],
                                  ['Red first, white second', '<b>1/4</b>'], ['White first, red second', '<b>1/4</b>']], [70, 108])
q('5.', 'Ratio.', 'Only red : red and white : only white = <b>1 : 2 : 1</b>. This matches the Mendel genotype ratio TT : Tt : tt. Your tally results should be close to this.')

def footer(c, d):
    c.saveState(); c.setFont('Helvetica', 7.5); c.setFillColor(MUT)
    c.drawString(16 * mm, 9 * mm, 'Grade 10 Science — Biology Revision Answers'); c.drawRightString(194 * mm, 9 * mm, 'Page %d' % d.page); c.restoreState()

doc = BaseDocTemplate(sys.argv[1], pagesize=A4, leftMargin=16 * mm, rightMargin=16 * mm, topMargin=14 * mm, bottomMargin=15 * mm)
doc.addPageTemplates([PageTemplate(id='p', frames=[Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height)], onPage=footer)])
doc.build(story)
print('WROTE', sys.argv[1])
