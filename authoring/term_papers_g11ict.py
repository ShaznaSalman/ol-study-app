# -*- coding: utf-8 -*-
"""Grade 11 ICT third-term test from O/L past papers 2019-2021: paper, marking scheme, worked answers.
Uses the same layout helpers as the Grade 10 ICT term paper."""
import sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
sys.argv = sys.argv[:1]
from term_papers_g10ict import (mcq_flow, mcq_key_table, part_flow, data_table, S, why, src, fmt, esc, banner,
                                _doc, _title, sized_image, Paragraph, Spacer, PageBreak, KeepTogether)
import g11ict_term_data as D

BOOK = "Grade 11 Information & Communication Technology"
ROMAN = "i ii iii iv v vi vii viii ix x".split()
LESSON = {1: "Programming", 2: "Information systems", 3: "Internet and e-mail", 4: "Multimedia", 5: "Web design", 6: "ICT and society"}
PAPER1 = D.PAPER1
assert len(PAPER1) == 40 and len(D.Q1) == 10
assert sum(p[3] for p in D.Q1) == 20
for t, s_, parts in D.PAPER2_OPTIONAL:
    assert sum(p[3] for p in parts) == 10, t
for m in PAPER1:
    assert len(m['opts']) == 4 and 0 <= m['ans'] < 4
    if m.get('fig'): assert os.path.exists(m['fig']), m['fig']

FIGW = {'p1_flow2019': 125, 'p2_posture': 48, 'p3_audacity': 125, 'p3_gimp': 80, 'p4_fig1': 150, 'p4_fig2': 165, 'p6_flow': 140, 'p7_flow': 150}

def part_flow2(label, text, subs, marks, fig=None, tables=None):
    blk = part_flow(label, text, subs, marks, None, tables)
    if fig and os.path.exists(fig):
        im = sized_image(fig, FIGW.get(os.path.basename(fig)[:-4], 90)); im.hAlign = 'LEFT'
        blk.append(im)
    return blk

def paper(path):
    spec = {"book": BOOK, "chapter": "Third Term Test",
            "strands": "Built from G.C.E. (O/L) past papers 2019, 2020 and 2021(2022): Grade 11 syllabus questions only"}
    doc = _doc(path, spec)
    st = _title(spec, S, "Paper I: 40 MCQs, 1 hour &nbsp;&bull;&nbsp; Paper II: Q1 compulsory + any four of Q2-Q7, 2 hours &nbsp;&bull;&nbsp; Total 100 marks")
    st.append(banner("PAPER I  -  40 x 1 = 40 marks  -  Time: 1 hour", S)); st.append(Spacer(1, 3))
    st.append(Paragraph("Answer all questions. In each question pick one of the alternatives (1), (2), (3), (4) which is correct or most appropriate and mark it on the answer sheet. Questions are from the O/L papers of 2019, 2020 and 2021(2022) (year and number shown in brackets).", S['instr']))
    for i, m in enumerate(PAPER1, 1): st += mcq_flow(i, m, show_src=True)
    st.append(PageBreak())
    st.append(banner("PAPER II  -  Time: 2 hours  -  60 marks", S)); st.append(Spacer(1, 3))
    st.append(Paragraph("Answer five questions only, including the first question and four others. The first question carries 20 marks and each of the other questions carries 10 marks.", S['instr']))
    st.append(Spacer(1, 4)); st.append(Paragraph("<b>1.</b> (Compulsory, 10 x 2 = 20 marks)", S['sech']))
    for n, p in enumerate(D.Q1):
        srcp, text, subs, marks = p[:4]; fig = p[6] if len(p) > 6 else None; tab = p[7] if len(p) > 7 else None
        blk = part_flow2("(%s)" % ROMAN[n], text, subs, marks, fig, [tab] if tab else None)
        blk.append(Paragraph("[%s]" % esc(srcp), src)); st.append(KeepTogether(blk)); st.append(Spacer(1, 5))
    for n, (title, srcq, parts) in enumerate(D.PAPER2_OPTIONAL, 2):
        st.append(PageBreak() if n in (2, 4, 5, 6) else Spacer(1, 10))
        st.append(Paragraph("<b>%d. %s</b> (10 marks) &nbsp;<font size=7.5 color='#666666'>[%s]</font>" % (n, esc(title), esc(srcq)), S['sech']))
        for p in parts:
            label, text, subs, marks = p[:4]; fig = p[6] if len(p) > 6 else None; tabs = p[7] if len(p) > 7 else None
            st.append(KeepTogether(part_flow2(label, text, subs, marks, fig, tabs))); st.append(Spacer(1, 3))
    doc.build(st); print("WROTE", path)

def marking(path):
    spec = {"book": BOOK, "chapter": "Third Term Test", "strands": "Marking Scheme (official O/L keys and marking points)"}
    doc = _doc(path, spec); a = _title(spec, S, "Marking Scheme", show_name_line=False)
    a.append(banner("PAPER I - MCQ ANSWERS", S)); a.append(Spacer(1, 5)); a.append(mcq_key_table(PAPER1)); a.append(Spacer(1, 10))
    a.append(banner("PAPER II", S)); a.append(Spacer(1, 4))
    a.append(Paragraph("<b>1.</b> (20 marks)", S['q']))
    for n, p in enumerate(D.Q1):
        a.append(Paragraph("<b>(%s)</b> %s" % (ROMAN[n], fmt(" ".join(p[4]))), S['ans']))
    for n, (title, srcq, parts) in enumerate(D.PAPER2_OPTIONAL, 2):
        a.append(Spacer(1, 6)); a.append(Paragraph("<b>%d. %s</b> (10 marks)" % (n, esc(title)), S['q']))
        for p in parts:
            if p[3]: a.append(Paragraph("<b>%s</b> %s" % (p[0], fmt(" ".join(p[4]))), S['ans']))
    a.append(Spacer(1, 8)); a.append(Paragraph("<b>Total:</b> Paper I 40 + Paper II 60 (Q1 20 + best four of Q2-Q7 at 10 each) = 100. Grades: A 75+, B 65-74, C 50-64, S 35-49, W below 35.", S['ans']))
    doc.build(a); print("WROTE", path)

def worked(path):
    spec = {"book": BOOK, "chapter": "Third Term Test", "strands": "Worked Answer Sheet: Paper I and Paper II"}
    doc = _doc(path, spec); st = _title(spec, S, "Every answer with its reasoning and working", show_name_line=False)
    st.append(banner("PAPER I - MULTIPLE CHOICE (40)", S)); st.append(Spacer(1, 4))
    for i, m in enumerate(PAPER1, 1):
        st.append(KeepTogether([Paragraph("<b>%d.</b> %s <font size=7.5 color='#666666'>[%s; Lesson %d: %s]</font>" % (i, fmt(m['q']), esc(m['src']), m['ch'], LESSON[m['ch']]), S['q']),
                                Paragraph("<b>Answer: (%d)</b> %s" % (m['ans'] + 1, fmt(m['opts'][m['ans']])), S['ans']), Paragraph(fmt(m['why']), why)]))
    st.append(PageBreak()); st.append(banner("PAPER II - QUESTION 1 (compulsory)", S)); st.append(Spacer(1, 4))
    for n, p in enumerate(D.Q1):
        blk = [Paragraph("<b>(%s)</b> %s" % (ROMAN[n], fmt(p[1][:170] + ("..." if len(p[1]) > 170 else ""))), S['ans'])]
        for l in p[5]: blk.append(Paragraph(fmt(l), why))
        st.append(KeepTogether(blk))
    for n, (title, srcq, parts) in enumerate(D.PAPER2_OPTIONAL, 2):
        st.append(Spacer(1, 8)); st.append(banner("PAPER II - QUESTION %d: %s" % (n, title), S)); st.append(Spacer(1, 4))
        for p in parts:
            if not p[3]: continue
            blk = [Paragraph("<b>%s</b> (%d marks)" % (p[0], p[3]), S['ans'])]
            for l in p[5]: blk.append(Paragraph(fmt(l), why))
            st.append(KeepTogether(blk))
    doc.build(st); print("WROTE", path)

if __name__ == "__main__":
    t = os.path.join(OUT, "1 - Third Term Test"); os.makedirs(t, exist_ok=True)
    paper(os.path.join(t, "G11-ICT - Third Term Test (O-L past paper questions).pdf"))
    marking(os.path.join(t, "G11-ICT - Third Term Test - MARKING SCHEME.pdf"))
    worked(os.path.join(t, "G11-ICT - Third Term Test - WORKED ANSWERS.pdf"))
    print("paper1 letters", sorted(collections.Counter(m['ans'] + 1 for m in PAPER1).items()))
    print("lessons", sorted(collections.Counter(m['ch'] for m in PAPER1).items()))
