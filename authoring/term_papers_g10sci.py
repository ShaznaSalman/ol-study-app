# -*- coding: utf-8 -*-
"""Grade 10 Science: (1) 3rd-term full paper + marking scheme, (2) quick-quiz paper, 10 MCQs per chapter."""
import sys, os, json, glob, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_paper import build, styles, banner, esc, fmt, _doc, _title, LETTERS, BLANK
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'SL_OL', 'SCI', 'G10')
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
SKIP = re.compile(r'review|further|exercise|mixed|more |concepts|scenario|facts|applications', re.I)

def load():
    chs = []
    for f in sorted(glob.glob(os.path.join(ROOT, '*.json'))):
        d = json.load(open(f, encoding='utf-8'))
        c, keys = d['chapter'], d['answer_keys']
        mc = [dict(q=q['stem'], opts=q['options'], ans=keys[q['id']]['correct_index'], topic=q['topic'] or '')
              for q in c['questions'] if q['kind'] == 'mcq']
        chs.append((c['number'], c['title'], mc))
    return chs

def pick(mcqs, n, used):
    """Round-robin: first unused question of each core topic group, then review groups."""
    groups, order = {}, []
    for q in mcqs:
        if q['q'] in used:
            continue
        groups.setdefault(q['topic'], []).append(q)
        if q['topic'] not in order:
            order.append(q['topic'])
    core = [g for g in order if not SKIP.search(g)] or order
    rest = [g for g in order if g not in core]
    out = []
    while len(out) < n and any(groups[g] for g in order):
        for g in core + rest:
            if groups[g] and len(out) < n:
                out.append(groups[g].pop(0))
    for q in out:
        used.add(q['q'])
    return out

REWORD = {
 "In Activity 2, as rougher sandpaper is used under the block, the limiting friction,":
   "When rougher sandpaper is placed under a block that is pulled with a Newton balance, the limiting friction,",
 "In Activity 2, when the distance is kept constant and the force increased, the moment,":
   "When the perpendicular distance from the pivot is kept constant and the force is increased, the moment,",
 "To study animal cells in the activity, which cells are observed?":
   "Which cells are usually observed under the microscope to study a typical animal cell?",
}

def shuffle_options(mcqs, seed):
    """Deterministically shuffle options so the correct letter is spread over A-D."""
    import random
    rng = random.Random(seed)
    out = []
    for q in mcqs:
        idx = list(range(len(q['opts'])))
        rng.shuffle(idx)
        q = dict(q, opts=[q['opts'][i] for i in idx], ans=idx.index(q['ans']), q=REWORD.get(q['q'], q['q']))
        out.append(q)
    return out

chapters = load()
used = set()
quiz, paper1 = [], []
for num, title, mc in chapters:
    sel = pick(mc, 10, used)
    sel[0] = dict(sel[0], group="Chapter %d: %s" % (num, title))
    quiz += sel
for num, title, mc in chapters:
    paper1 += pick(mc, 2, used)
quiz = shuffle_options(quiz, 2026)
paper1 = shuffle_options(paper1, 1011)

# ---------- (2) quick quiz paper ----------
spec = {"book": "Grade 10 Science", "chapter": "Quick Quiz: 10 Key Questions from Every Chapter",
        "strands": "Chapters 1 to 20 (Part I and Part II)",
        "note": "200 multiple-choice questions, 10 per chapter, covering the most important ideas of each lesson.",
        "subtitle": "Quick Quiz Paper &nbsp;&bull;&nbsp; 20 chapters &times; 10 MCQs",
        "mcqs": quiz, "oneword": [], "experiments": [], "diagrams": []}
if __name__ == "__main__":
    q = os.path.join(OUT, "G10-Sci - Quick Quiz - 10 Questions per Chapter.pdf")
    build(spec, q, q.replace('.pdf', ' - ANSWERS.pdf'))

# ---------- (1) third-term paper ----------
PART_A = [
 ("Cells and cell division", [
   ("(a) Name the cell organelle described by each statement.", 4, [
      "(i) The site of aerobic respiration, where energy is released.",
      "(ii) Contains chlorophyll and carries out photosynthesis.",
      "(iii) Controls all activities of the cell and contains the chromosomes.",
      "(iv) The site of protein synthesis."]),
   ("(b) State three differences between a plant cell and an animal cell.", 3, []),
   ("(c) Give two differences between mitosis and meiosis, and name one place in the human body where each occurs.", 3, [])]),
 ("Atomic structure, bonding and the mole", [
   ("(a) Sodium has atomic number 11 and mass number 23.", 4, [
      "(i) Write its electronic configuration.",
      "(ii) State the period and the group of the Periodic Table to which it belongs.",
      "(iii) How many neutrons does a sodium atom have?",
      "(iv) Write the symbol of the ion formed by sodium."]),
   ("(b) Draw a dot-and-cross diagram to show the bonding in sodium chloride (NaCl). Name the type of bond.", 3, []),
   ("(c) Calculate the relative molecular mass of calcium carbonate (CaCO3) and the number of moles in 25 g of it. (Ca = 40, C = 12, O = 16)", 3, [])]),
 ("Motion and Newton's laws", [
   ("A car of mass 1000 kg starts from rest and reaches a velocity of 20 m/s in 10 s along a straight road. (g = 10 m/s^{2})", 0, []),
   ("(a) Calculate the acceleration of the car.", 2, []),
   ("(b) Calculate the distance travelled in the 10 s.", 2, []),
   ("(c) Calculate the resultant force acting on the car.", 2, []),
   ("(d) State Newton's third law and give one example from everyday life.", 2, []),
   ("(e) Sketch the velocity-time graph for the motion and state what the area under it represents.", 2, [])]),
 ("Turning effect, equilibrium and pressure", [
   ("(a) A uniform metre rule is balanced at its centre (50 cm mark). A 2 N weight hangs at the 20 cm mark and an unknown weight W hangs at the 70 cm mark.", 5, [
      "(i) State the principle of moments.",
      "(ii) Calculate W.",
      "(iii) What happens to the rule if W is moved to the 80 cm mark? Give a reason."]),
   ("(b) Calculate the pressure due to water at a depth of 2 m in a tank. (density of water = 1000 kg/m^{3}, g = 10 m/s^{2})", 2, []),
   ("(c) Explain why a dam wall is built thicker at the bottom than at the top, and name two devices that use liquid pressure.", 3, [])]),
]
PART_B = [
 "Describe the structure of a typical flower with a labelled diagram. Explain the difference between self-pollination and cross-pollination, and describe what happens after pollination up to the formation of the seed.",
 "Explain, with examples, how an ionic bond and a covalent bond are formed. Compare the properties (melting point, solubility in water and electrical conductivity) of ionic and covalent compounds, giving reasons.",
 "Define friction and explain static, limiting and dynamic friction. Describe an activity to show that limiting friction depends on the normal reaction. Give two advantages and two disadvantages of friction and two methods of reducing it.",
 "State Ohm's law and describe an experiment to verify it, including the circuit diagram and the graph obtained. Two resistors of 4 ohm and 6 ohm are connected (i) in series and (ii) in parallel to a 12 V battery; calculate the total resistance and the current drawn from the battery in each case.",
 "In pea plants, tall (T) is dominant over dwarf (t). Two heterozygous tall plants are crossed. Using a Punnett square, show the genotypes and phenotypes of the offspring and their ratios. Explain the terms dominant, recessive, homozygous and heterozygous, and state Mendel's law of segregation.",
]
MARK_A = [
 ["(a) (i) mitochondrion (ii) chloroplast (iii) nucleus (iv) ribosome - 1 each",
  "(b) any 3: cell wall present / absent; chloroplasts present / absent; large central vacuole / small or none; regular shape / irregular; starch grains / glycogen - 1 each",
  "(c) differences (any 2, 1 each): mitosis 2 daughter cells, meiosis 4; mitosis keeps the chromosome number (2n), meiosis halves it (n); mitosis daughter cells identical, meiosis varied; mitosis one division, meiosis two. Places: mitosis - skin / growing tissues; meiosis - testes / ovaries - 1"],
 ["(a) (i) 2, 8, 1 (ii) period 3, group 1 (iii) 23 - 11 = 12 (iv) Na+ - 1 each",
  "(b) Na shows 1 electron transferred to Cl; Na+ with 8 outer electrons, Cl- with 8 (dots and crosses distinct) - 2; ionic (electrovalent) bond - 1",
  "(c) Mr = 40 + 12 + 3 x 16 = 100 - 2; n = m / M = 25 / 100 = 0.25 mol - 1"],
 ["(a) a = (v - u) / t = (20 - 0) / 10 = 2 m/s^{2} - 2",
  "(b) s = ut + 1/2 at^{2} = 0 + 1/2 x 2 x 100 = 100 m (or average velocity 10 m/s x 10 s) - 2",
  "(c) F = ma = 1000 x 2 = 2000 N - 2",
  "(d) for every action there is an equal and opposite reaction (equal in magnitude, opposite in direction, on different bodies) - 1; example: walking, rocket, swimmer pushing water, recoil of a gun - 1",
  "(e) straight line from the origin rising to 20 m/s at 10 s, axes labelled - 1; area = distance travelled - 1"],
 ["(a) (i) at equilibrium, sum of clockwise moments = sum of anticlockwise moments about the same point - 1; (ii) 2 x 30 = W x 20, W = 3 N - 3; (iii) rule tips clockwise (towards W); clockwise moment 3 x 30 = 90 N cm is greater than 60 N cm - 1",
  "(b) P = h d g = 2 x 1000 x 10 = 20 000 Pa (N/m^{2}) - 2",
  "(c) pressure increases with depth, so the force on the wall is greatest at the bottom - 2; any two: hydraulic jack / press / brake, water tower supply, syringe, dropper - 1"],
]
MARK_B = [
 "Diagram labelled: sepal, petal, stamen (anther, filament), carpel/pistil (stigma, style, ovary, ovule) - 5. Self-pollination: pollen from anther to stigma of the same flower / same plant; cross-pollination: to a flower on a different plant of the same species - 3. After pollination: pollen grain germinates on stigma, pollen tube grows down the style, male gamete fuses with egg cell in the ovule (fertilization), zygote forms the embryo, ovule becomes the seed, ovary becomes the fruit - 7.",
 "Ionic: transfer of electrons from metal to non-metal, forming oppositely charged ions held by electrostatic attraction; example NaCl or MgO with diagram - 4. Covalent: sharing of electron pairs between non-metal atoms; example H2, O2, H2O, CH4 with diagram - 4. Comparison: ionic - high melting points (strong attraction in the lattice), mostly soluble in water, conduct when molten or dissolved (mobile ions); covalent - low melting points (weak forces between molecules), mostly insoluble in water, do not conduct (no free ions or electrons) - 7.",
 "Friction: force that opposes relative motion between surfaces in contact - 2. Static (before motion), limiting (maximum static, just before sliding), dynamic/kinetic (during sliding, less than limiting) - 3. Activity: block on a surface pulled with a Newton balance, reading at the moment of sliding; add weights on the block, repeat; limiting friction increases with normal reaction - 4. Advantages: walking, braking, writing, holding objects (any 2) - 2; disadvantages: wear, heat, energy loss (any 2) - 2; reducing: lubrication, ball bearings, polishing, streamlining (any 2) - 2.",
 "Ohm's law: at constant temperature the current through a conductor is directly proportional to the potential difference across it - 2. Experiment: circuit with battery, rheostat, ammeter in series, voltmeter across the resistor; vary the rheostat, record V and I; graph of V against I is a straight line through the origin, gradient = R - 6. Series: R = 4 + 6 = 10 ohm, I = 12 / 10 = 1.2 A - 3. Parallel: 1/R = 1/4 + 1/6 = 5/12, R = 2.4 ohm, I = 12 / 2.4 = 5 A - 4.",
 "Punnett square Tt x Tt: TT, Tt, Tt, tt - 4. Genotype ratio 1 TT : 2 Tt : 1 tt; phenotype 3 tall : 1 dwarf - 3. Dominant: expressed in the heterozygote; recessive: expressed only when homozygous; homozygous: two identical alleles; heterozygous: two different alleles - 4. Law of segregation: the two alleles of a gene separate during gamete formation so each gamete carries only one - 4.",
]

def term_paper(path, apath):
    S = styles()
    fw = A4[0] - 30*mm
    tspec = {"book": "Grade 10 Science", "chapter": "Third Term Test",
             "strands": "Covers the whole syllabus: Chapters 1 to 20"}
    doc = _doc(path, tspec)
    st = _title(tspec, S, "Paper I: 40 MCQs, 1 hour &nbsp;&bull;&nbsp; Paper II: Structured and Essay, 2 hours &nbsp;&bull;&nbsp; Total 100 marks")
    st.append(banner("PAPER I: MULTIPLE CHOICE (40 x 1 = 40 marks)  -  Time: 1 hour", S))
    st.append(Spacer(1, 3))
    st.append(Paragraph("Answer all questions. For each question choose the most appropriate answer (A, B, C or D) and mark it on the answer sheet.", S['instr']))
    for i, m in enumerate(paper1, 1):
        cells = [Paragraph("<b>%s.</b> %s" % (LETTERS[j], fmt(o)), S['opt']) for j, o in enumerate(m['opts'])]
        rows = [cells[k:k+2] for k in range(0, 4, 2)]
        data = [[Paragraph("<b>%d.</b> %s" % (i, fmt(m['q'])), S['q']), '']] + rows
        t = Table(data, colWidths=[fw/2-2, fw/2-2])
        t.setStyle(TableStyle([('SPAN', (0,0), (1,0)), ('TOPPADDING', (0,0), (-1,-1), 0),
                               ('BOTTOMPADDING', (0,0), (-1,-1), 1), ('LEFTPADDING', (0,0), (-1,-1), 0),
                               ('VALIGN', (0,0), (-1,-1), 'TOP'), ('TOPPADDING', (0,0), (-1,0), 4)]))
        st.append(t)
    st.append(PageBreak())
    st.append(banner("PAPER II  -  Time: 2 hours  -  60 marks", S))
    st.append(Spacer(1, 3))
    st.append(Paragraph("Part A: answer ALL four structured questions (10 marks each). Part B: answer any THREE of the five essay questions (15 marks each, scaled to 20 in total). Write answers in the space provided or on the answer sheets.", S['instr']))
    st.append(Spacer(1, 4))
    st.append(Paragraph("<b>PART A - STRUCTURED QUESTIONS (4 x 10 = 40 marks)</b>", S['sech']))
    for n, (title, parts) in enumerate(PART_A, 1):
        blk = [Paragraph("<b>%d. %s</b>" % (n, esc(title)), S['q'])]
        for text, marks, subs in parts:
            mk = " &nbsp;<i>(%d marks)</i>" % marks if marks else ""
            blk.append(Paragraph(fmt(text) + mk, S['ow']))
            for s_ in subs:
                blk.append(Paragraph(fmt(s_), S['opt']))
            if not subs and marks:
                blk.append(Spacer(1, 12 * min(marks, 3)))
        st.append(KeepTogether(blk))
        st.append(Spacer(1, 8))
    st.append(PageBreak())
    st.append(Paragraph("<b>PART B - ESSAY QUESTIONS (answer any three: 3 x 15 = 45, scaled to 20 marks)</b>", S['sech']))
    st.append(Paragraph("Each question carries 15 marks. Draw labelled diagrams where appropriate.", S['instr']))
    for n, e in enumerate(PART_B, 5):
        st.append(Paragraph("<b>%d.</b> %s &nbsp;<i>(15 marks)</i>" % (n, fmt(e)), S['ow']))
        st.append(Spacer(1, 6))
    doc.build(st)
    # answers
    adoc = _doc(apath, tspec)
    a = _title(tspec, S, "Marking Scheme", show_name_line=False)
    a.append(banner("PAPER I - MCQ ANSWERS", S))
    a.append(Spacer(1, 5))
    cells = [Paragraph("<b>%d.</b> %s" % (i, LETTERS[m['ans']]), S['ans']) for i, m in enumerate(paper1, 1)]
    rows = [cells[k:k+8] for k in range(0, 40, 8)]
    at = Table(rows, colWidths=[fw/8]*8)
    at.setStyle(TableStyle([('GRID', (0,0), (-1,-1), 0.4, colors.HexColor('#d0d0d0')), ('TOPPADDING', (0,0), (-1,-1), 3),
                            ('BOTTOMPADDING', (0,0), (-1,-1), 3), ('LEFTPADDING', (0,0), (-1,-1), 5)]))
    a.append(at)
    a.append(Spacer(1, 10))
    a.append(banner("PAPER II - PART A", S))
    a.append(Spacer(1, 4))
    for n, (title, lines) in enumerate(zip([p[0] for p in PART_A], MARK_A), 1):
        a.append(Paragraph("<b>%d. %s</b> (10 marks)" % (n, esc(title)), S['q']))
        for l in lines:
            a.append(Paragraph(fmt(l), S['ans']))
        a.append(Spacer(1, 4))
    a.append(Spacer(1, 6))
    a.append(banner("PAPER II - PART B (marking points)", S))
    a.append(Spacer(1, 4))
    for n, l in enumerate(MARK_B, 5):
        a.append(Paragraph("<b>%d.</b> %s" % (n, fmt(l)), S['ans']))
        a.append(Spacer(1, 4))
    a.append(Spacer(1, 6))
    a.append(Paragraph("<b>Total:</b> Paper I 40 + Part A 40 + Part B (best three, 45 scaled to 20) = 100 marks. Grades: A 75+, B 65-74, C 50-64, S 35-49, W below 35.", S['ans']))
    adoc.build(a)
    print("WROTE", path, "|", len(paper1), "MCQs")

if __name__ == "__main__":
    p = os.path.join(OUT, "G10-Sci - Third Term Test.pdf")
    term_paper(p, p.replace('.pdf', ' - MARKING SCHEME.pdf'))
