# -*- coding: utf-8 -*-
"""Grade 11 Science: third-term test (paper, marking scheme, worked answers) and quick quiz
(10 per chapter: paper, answer key, worked answers). Same layout as the Grade 10 Science set."""
import sys, os, random, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_paper import build, styles, banner, esc, fmt, _doc, _title, LETTERS
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
import g11sci_term_data as D
from g11sci_quiz_data import CHAPTERS

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
S = styles()
FW = A4[0] - 30 * mm
why = ParagraphStyle('why', parent=S['ans'], leftIndent=14, textColor='#333333', fontSize=9.2, leading=12.2, spaceAfter=3)
BOOK = "Grade 11 Science"

def shuffled(items, seed):
    rng = random.Random(seed); out = []
    for it in items:
        idx = list(range(4)); rng.shuffle(idx)
        out.append(dict(it, opts=[it['opts'][i] for i in idx], ans=idx.index(it['ans'])))
    return out

paper1 = shuffled([dict(q=q, opts=o, ans=a, why=w) for q, o, a, w in D.PAPER1], 1111)
quiz = []
for ch in sorted(CHAPTERS):
    title, qs = CHAPTERS[ch]
    assert len(qs) == 10, ch
    for i, q in enumerate(qs):
        q = dict(q)
        if i == 0: q['group'] = "Chapter %d: %s" % (ch, title)
        quiz.append(q)
quiz = shuffled(quiz, 2027)
for m in paper1 + quiz:
    assert len(m['opts']) == 4 and len({o.lower() for o in m['opts']}) == 4, m['q']
assert len(paper1) == 40 and len(quiz) == 150
assert len({m['q'].lower() for m in quiz}) == 150

def mcq_block(i, m):
    return KeepTogether([Paragraph("<b>%d.</b> %s" % (i, fmt(m['q'])), S['q']),
                         Paragraph("<b>Answer: %s.</b> %s" % (LETTERS[m['ans']], fmt(m['opts'][m['ans']])), S['ans']),
                         Paragraph(fmt(m['why']), why)])

# ---------------- third-term test ----------------
TSPEC = {"book": BOOK, "chapter": "Third Term Test", "strands": "Covers the whole Grade 11 syllabus: Chapters 1 to 15"}

def term_paper(path):
    doc = _doc(path, TSPEC)
    st = _title(TSPEC, S, "Paper I: 40 MCQs, 1 hour &nbsp;&bull;&nbsp; Paper II: Structured and Essay, 2 hours &nbsp;&bull;&nbsp; Total 100 marks")
    st.append(banner("PAPER I: MULTIPLE CHOICE (40 x 1 = 40 marks)  -  Time: 1 hour", S)); st.append(Spacer(1, 3))
    st.append(Paragraph("Answer all questions. For each question choose the most appropriate answer (A, B, C or D) and mark it on the answer sheet.", S['instr']))
    for i, m in enumerate(paper1, 1):
        cells = [Paragraph("<b>%s.</b> %s" % (LETTERS[j], fmt(o)), S['opt']) for j, o in enumerate(m['opts'])]
        t = Table([[Paragraph("<b>%d.</b> %s" % (i, fmt(m['q'])), S['q']), '']] + [cells[0:2], cells[2:4]], colWidths=[FW / 2 - 2, FW / 2 - 2])
        t.setStyle(TableStyle([('SPAN', (0, 0), (1, 0)), ('TOPPADDING', (0, 0), (-1, -1), 0), ('BOTTOMPADDING', (0, 0), (-1, -1), 1),
                               ('LEFTPADDING', (0, 0), (-1, -1), 0), ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('TOPPADDING', (0, 0), (-1, 0), 4)]))
        st.append(KeepTogether(t))
    st.append(PageBreak())
    st.append(banner("PAPER II  -  Time: 2 hours  -  60 marks", S)); st.append(Spacer(1, 3))
    st.append(Paragraph("Part A: answer ALL four structured questions (10 marks each). Part B: answer any THREE of the five essay questions (15 marks each, scaled to 20 in total).", S['instr']))
    st.append(Spacer(1, 4)); st.append(Paragraph("<b>PART A - STRUCTURED QUESTIONS (4 x 10 = 40 marks)</b>", S['sech']))
    for n, (title, parts) in enumerate(D.PART_A, 1):
        blk = [Paragraph("<b>%d. %s</b>" % (n, esc(title)), S['q'])]
        for text, marks, subs in parts:
            blk.append(Paragraph(fmt(text) + (" &nbsp;<i>(%d marks)</i>" % marks if marks else ""), S['ow']))
            for s_ in subs: blk.append(Paragraph(fmt(s_), S['opt']))
            if not subs and marks: blk.append(Spacer(1, 12 * min(marks, 3)))
        st.append(KeepTogether(blk)); st.append(Spacer(1, 8))
    st.append(PageBreak())
    st.append(Paragraph("<b>PART B - ESSAY QUESTIONS (answer any three: 3 x 15 = 45, scaled to 20 marks)</b>", S['sech']))
    st.append(Paragraph("Each question carries 15 marks. Draw labelled diagrams where appropriate.", S['instr']))
    for n, e in enumerate(D.PART_B, 5):
        st.append(Paragraph("<b>%d.</b> %s &nbsp;<i>(15 marks)</i>" % (n, fmt(e)), S['ow'])); st.append(Spacer(1, 6))
    doc.build(st); print("WROTE", path)

def marking(path):
    doc = _doc(path, TSPEC); a = _title(TSPEC, S, "Marking Scheme", show_name_line=False)
    a.append(banner("PAPER I - MCQ ANSWERS", S)); a.append(Spacer(1, 5))
    cells = [Paragraph("<b>%d.</b> %s" % (i, LETTERS[m['ans']]), S['ans']) for i, m in enumerate(paper1, 1)]
    at = Table([cells[k:k + 8] for k in range(0, 40, 8)], colWidths=[FW / 8] * 8)
    at.setStyle(TableStyle([('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#d0d0d0')), ('TOPPADDING', (0, 0), (-1, -1), 3),
                            ('BOTTOMPADDING', (0, 0), (-1, -1), 3), ('LEFTPADDING', (0, 0), (-1, -1), 5)]))
    a.append(at); a.append(Spacer(1, 10))
    a.append(banner("PAPER II - PART A", S)); a.append(Spacer(1, 4))
    for n, ((title, _), lines) in enumerate(zip(D.PART_A, D.MARK_A), 1):
        a.append(Paragraph("<b>%d. %s</b> (10 marks)" % (n, esc(title)), S['q']))
        for l in lines: a.append(Paragraph(fmt(l), S['ans']))
        a.append(Spacer(1, 4))
    a.append(Spacer(1, 6)); a.append(banner("PAPER II - PART B (marking points)", S)); a.append(Spacer(1, 4))
    for n, l in enumerate(D.MARK_B, 5):
        a.append(Paragraph("<b>%d.</b> %s" % (n, fmt(l)), S['ans'])); a.append(Spacer(1, 4))
    a.append(Spacer(1, 6))
    a.append(Paragraph("<b>Total:</b> Paper I 40 + Part A 40 + Part B (best three, 45 scaled to 20) = 100 marks. Grades: A 75+, B 65-74, C 50-64, S 35-49, W below 35.", S['ans']))
    doc.build(a); print("WROTE", path)

def term_worked(path):
    spec = dict(TSPEC, strands="Worked Answer Sheet: Paper I and Paper II")
    doc = _doc(path, spec); st = _title(spec, S, "Every answer with its reasoning and working", show_name_line=False)
    st.append(banner("PAPER I - MULTIPLE CHOICE (40)", S)); st.append(Spacer(1, 4))
    for i, m in enumerate(paper1, 1): st.append(mcq_block(i, m))
    st.append(PageBreak()); st.append(banner("PAPER II - PART A: STRUCTURED QUESTIONS", S)); st.append(Spacer(1, 4))
    for n, (title, parts) in enumerate(D.PART_A_FULL, 1):
        st.append(Paragraph("<b>%d. %s</b> (10 marks)" % (n, esc(title)), S['q']))
        for label, lines in parts:
            blk = [Paragraph("<b>%s</b>" % label, S['ans'])] + [Paragraph(fmt(l), why) for l in lines]
            st.append(KeepTogether(blk))
        st.append(Spacer(1, 6))
    st.append(PageBreak()); st.append(banner("PAPER II - PART B: MODEL ESSAY ANSWERS (15 marks each)", S)); st.append(Spacer(1, 4))
    for n, (title, paras) in enumerate(D.PART_B_FULL, 5):
        st.append(Paragraph("<b>%d. %s</b>" % (n, esc(title)), S['q']))
        for p in paras: st.append(Paragraph(fmt(p), why))
        st.append(Spacer(1, 6))
    doc.build(st); print("WROTE", path)

# ---------------- quick quiz ----------------
QSPEC = {"book": BOOK, "chapter": "Quick Quiz: 10 Key Questions from Every Chapter",
         "strands": "Chapters 1 to 15 (Part I and Part II)",
         "note": "150 multiple-choice questions, 10 per chapter, covering the most important ideas of each lesson.",
         "subtitle": "Quick Quiz Paper &nbsp;&bull;&nbsp; 15 chapters &times; 10 MCQs",
         "mcqs": quiz, "oneword": [], "experiments": [], "diagrams": []}

def quiz_worked(path):
    spec = {"book": BOOK, "chapter": QSPEC['chapter'], "strands": "Worked Answer Sheet"}
    doc = _doc(path, spec); st = _title(spec, S, "Every answer with its reasoning and working", show_name_line=False)
    st.append(banner("ANSWERS WITH EXPLANATIONS (150)", S)); st.append(Spacer(1, 4))
    for i, m in enumerate(quiz, 1):
        if m.get('group'): st.append(Paragraph(esc(m['group']), S['group']))
        st.append(mcq_block(i, m))
    doc.build(st); print("WROTE", path)

if __name__ == "__main__":
    t = os.path.join(OUT, "1 - Third Term Test"); q = os.path.join(OUT, "2 - Quick Quiz (10 per chapter)")
    os.makedirs(t, exist_ok=True); os.makedirs(q, exist_ok=True)
    term_paper(os.path.join(t, "G11-Sci - Third Term Test.pdf"))
    marking(os.path.join(t, "G11-Sci - Third Term Test - MARKING SCHEME.pdf"))
    term_worked(os.path.join(t, "G11-Sci - Third Term Test - WORKED ANSWERS.pdf"))
    qp = os.path.join(q, "G11-Sci - Quick Quiz - 10 Questions per Chapter.pdf")
    build(QSPEC, qp, qp.replace('.pdf', ' - ANSWERS.pdf'))
    quiz_worked(qp.replace('.pdf', ' - WORKED ANSWERS.pdf'))
    print("paper1 letters", sorted(collections.Counter(LETTERS[m['ans']] for m in paper1).items()))
    print("quiz letters", sorted(collections.Counter(LETTERS[m['ans']] for m in quiz).items()))
