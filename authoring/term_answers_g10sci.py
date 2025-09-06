# -*- coding: utf-8 -*-
"""Worked answer sheets for the Grade 10 Science third-term paper and the quick quiz."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv = sys.argv[:1] + sys.argv[1:2]
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
import term_papers_g10sci as T
from term_answers_data import TERM_WHY, QUIZ_WHY, PART_A_FULL, PART_B_FULL
from build_paper import styles, banner, esc, fmt, _doc, _title, LETTERS
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, Spacer, PageBreak, KeepTogether

S = styles()
why = ParagraphStyle('why', parent=S['ans'], leftIndent=14, textColor='#333333', fontSize=9.2, leading=12.2, spaceAfter=3)

def mcq_block(i, m, reason):
    return KeepTogether([
        Paragraph("<b>%d.</b> %s" % (i, fmt(m['q'])), S['q']),
        Paragraph("<b>Answer: %s.</b> %s" % (LETTERS[m['ans']], fmt(m['opts'][m['ans']])), S['ans']),
        Paragraph(fmt(reason), why)])

def term_answers(path):
    assert len(TERM_WHY) == 40 and len(T.paper1) == 40
    spec = {"book": "Grade 10 Science", "chapter": "Third Term Test",
            "strands": "Worked Answer Sheet: Paper I and Paper II"}
    doc = _doc(path, spec)
    st = _title(spec, S, "Every answer with its reasoning and working", show_name_line=False)
    st.append(banner("PAPER I - MULTIPLE CHOICE (40)", S)); st.append(Spacer(1, 4))
    for i, (m, r) in enumerate(zip(T.paper1, TERM_WHY), 1):
        st.append(mcq_block(i, m, r))
    st.append(PageBreak())
    st.append(banner("PAPER II - PART A: STRUCTURED QUESTIONS", S)); st.append(Spacer(1, 4))
    for n, (title, parts) in enumerate(PART_A_FULL, 1):
        blk = [Paragraph("<b>%d. %s</b> (10 marks)" % (n, esc(title)), S['q'])]
        for label, lines in parts:
            blk.append(Paragraph("<b>%s</b>" % label, S['ans']))
            for l in lines:
                blk.append(Paragraph(fmt(l), why))
        st.append(KeepTogether(blk)); st.append(Spacer(1, 6))
    st.append(PageBreak())
    st.append(banner("PAPER II - PART B: MODEL ESSAY ANSWERS (15 marks each)", S)); st.append(Spacer(1, 4))
    for n, (title, paras) in enumerate(PART_B_FULL, 5):
        st.append(Paragraph("<b>%d. %s</b>" % (n, esc(title)), S['q']))
        for p in paras:
            st.append(Paragraph(fmt(p), why))
        st.append(Spacer(1, 6))
    doc.build(st)
    print("WROTE", path)

def quiz_answers(path):
    assert len(QUIZ_WHY) == 200 and len(T.quiz) == 200
    spec = {"book": "Grade 10 Science", "chapter": "Quick Quiz: 10 Key Questions from Every Chapter",
            "strands": "Worked Answer Sheet"}
    doc = _doc(path, spec)
    st = _title(spec, S, "Every answer with its reasoning and working", show_name_line=False)
    st.append(banner("ANSWERS WITH EXPLANATIONS (200)", S)); st.append(Spacer(1, 4))
    for i, (m, r) in enumerate(zip(T.quiz, QUIZ_WHY), 1):
        if m.get('group'):
            st.append(Paragraph(esc(m['group']), S['group']))
        st.append(mcq_block(i, m, r))
    doc.build(st)
    print("WROTE", path)

if __name__ == "__main__":
    term_answers(os.path.join(OUT, "G10-Sci - Third Term Test - WORKED ANSWERS.pdf"))
    quiz_answers(os.path.join(OUT, "G10-Sci - Quick Quiz - 10 Questions per Chapter - WORKED ANSWERS.pdf"))
