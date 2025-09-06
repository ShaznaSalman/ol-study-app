# -*- coding: utf-8 -*-
"""Grade 10 ICT: third-term test in O/L format built from past papers, plus a 10-per-chapter quick quiz.
Outputs: paper, marking scheme, worked answers; quiz, answer key, worked answers."""
import sys, os, json, re, random, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_paper import styles, banner, esc, _doc, _title, LETTERS, sized_image

def fmt(t):
    t = esc(t)
    t = re.sub(r'_\{([^}]*)\}', r'<sub></sub>', t)
    t = re.sub(r'\^\{([^}]*)\}', r'<super></super>', t)
    return t
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
import ict_term_data as D
from ict_quiz_bank_why import WHY

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
HERE = os.path.dirname(os.path.abspath(__file__))
S = styles()
FW = A4[0] - 30*mm
small = ParagraphStyle('small', parent=S['ans'], fontSize=8.6, leading=10.5)
tiny = ParagraphStyle('tiny', parent=S['ans'], fontSize=7.4, leading=8.8)
why = ParagraphStyle('why', parent=S['ans'], leftIndent=14, textColor='#333333', fontSize=9.2, leading=12.2, spaceAfter=3)
src = ParagraphStyle('src', parent=S['ans'], fontSize=7.8, textColor='#666666', leading=10)
CH = {1: "Information and Communication Technology", 2: "Fundamentals of a Computer System", 3: "Data Representation Methods",
      4: "Logic Gates with Boolean Functions", 5: "Operating Systems", 6: "Word Processing", 7: "Electronic Spreadsheet",
      8: "Electronic Presentations", 9: "Database"}

def data_table(t):
    title, header, rows = t
    ncol = len(header)
    st_ = tiny if ncol > 8 else small
    cells = [[Paragraph("<b>%s</b>" % esc(h), st_) for h in header]] + [[Paragraph(esc(c), st_) for c in r] for r in rows]
    lens = [max(max((len(w) for w in str(r[j]).split()), default=1) for r in [header] + rows) for j in range(ncol)]
    cpw = 4.3 if ncol > 8 else 5.2
    widths = [max(16 if ncol > 8 else 26, cpw * L + 8) for L in lens]
    scale = min(1.0, FW / sum(widths))
    tb = Table(cells, colWidths=[w * scale for w in widths], hAlign='LEFT')
    tb.setStyle(TableStyle([('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#888888')), ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#eeeeee')),
                            ('TOPPADDING', (0, 0), (-1, -1), 1.5), ('BOTTOMPADDING', (0, 0), (-1, -1), 1.5), ('LEFTPADDING', (0, 0), (-1, -1), 3)]))
    return [Paragraph("<i>%s</i>" % esc(title), small), tb, Spacer(1, 4)]

def mcq_flow(i, m, show_src=False):
    st = []
    tabs = ([m['table']] if m.get('table') else []) + (m.get('tables') or [])
    if tabs or (m.get('fig') and os.path.exists(m['fig'])):
        span = m.get('span', 1)
        cap = "For question %d:" % i if span == 1 else "For questions %d to %d:" % (i, i + span - 1)
        st.append(Paragraph("<b>%s</b>" % cap, small))
    for t in tabs:
        st += data_table(t)
    if m.get('fig') and os.path.exists(m['fig']):
        im = sized_image(m['fig'], m.get('figw', 50)); im.hAlign = 'LEFT'; st.append(im)
    head = "<b>%d.</b> %s" % (i, fmt(m['q']))
    if show_src and m.get('src'): head += " &nbsp;<font size=7.5 color='#666666'>[%s]</font>" % esc(m['src'])
    cells = [Paragraph("<b>(%d)</b> %s" % (j + 1, fmt(o)), S['opt']) for j, o in enumerate(m['opts'])]
    rows = [cells[k:k + 2] for k in range(0, 4, 2)]
    tb = Table([[Paragraph(head, S['q']), '']] + rows, colWidths=[FW / 2 - 2, FW / 2 - 2])
    tb.setStyle(TableStyle([('SPAN', (0, 0), (1, 0)), ('TOPPADDING', (0, 0), (-1, -1), 0), ('BOTTOMPADDING', (0, 0), (-1, -1), 1),
                            ('LEFTPADDING', (0, 0), (-1, -1), 0), ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('TOPPADDING', (0, 0), (-1, 0), 4)]))
    st.append(tb)
    return [KeepTogether(st)]

def shuffle(mcqs, seed):
    rng = random.Random(seed); out = []
    for q in mcqs:
        idx = list(range(4)); rng.shuffle(idx)
        out.append(dict(q, opts=[q['opts'][i] for i in idx], ans=idx.index(q['ans'])))
    return out

# ---------- selections ----------
PAPER1 = D.PAPER1  # keep the official option order and keys (real paper)
bank = json.load(open(os.path.join(HERE, 'ict_quiz_bank_pick.json'), encoding='utf-8'))
quiz = []
for ch in range(1, 10):
    real = [q for q in D.QUIZ_REAL if q['ch'] == ch]
    fill = [dict(src="Chapter bank", ch=ch, q=stem, opts=opts, ans=a, why=WHY[qid]) for qid, stem, opts, a in bank[str(ch)]]
    items = (real + fill)[:10]
    assert len(items) == 10, ch
    quiz += items
quiz = shuffle(quiz, 7)   # spread answer letters; tables stay attached to their question
for i, q in enumerate(quiz):
    if i % 10 == 0: q['group'] = "Chapter %d: %s" % (q['ch'], CH[q['ch']])
    # tables are only needed once per group of linked questions; keep on the first question that carries them
def dedupe(seq, key):
    first = {}
    for q in seq:
        v = q.get(key)
        if not v: continue
        k = id(v)
        if k in first:
            first[k]['span'] = first[k].get('span', 1) + 1; q[key] = None
        else:
            first[k] = q; q.setdefault('span', 1)
dedupe(PAPER1, 'tables'); dedupe(PAPER1, 'table'); dedupe(quiz, 'tables'); dedupe(quiz, 'table')

# ---------- paper II renderers ----------
def part_flow(label, text, subs, marks, fig=None, tables=None):
    blk = []
    mk = " &nbsp;<i>(%d marks)</i>" % marks if marks else ""
    blk.append(Paragraph(("<b>%s</b> " % label if label else "") + fmt(text) + mk, S['ow']))
    for s_ in subs: blk.append(Paragraph(fmt(s_), S['opt']))
    if fig and os.path.exists(fig):
        im = sized_image(fig, 62); im.hAlign = 'LEFT'; blk.append(im)
    for t in (tables or []): blk += data_table(t)
    return blk

def paper(path):
    spec = {"book": "Grade 10 Information & Communication Technology", "chapter": "Third Term Test",
            "strands": "Built from G.C.E. (O/L) past papers 2019, 2020 and 2021: Grade 10 syllabus questions only"}
    doc = _doc(path, spec)
    st = _title(spec, S, "Paper I: 40 MCQs, 1 hour &nbsp;&bull;&nbsp; Paper II: Q1 compulsory + any four of Q2-Q7, 2 hours &nbsp;&bull;&nbsp; Total 100 marks")
    st.append(banner("PAPER I  -  40 x 1 = 40 marks  -  Time: 1 hour", S)); st.append(Spacer(1, 3))
    st.append(Paragraph("Answer all questions. In each question pick one of the alternatives (1), (2), (3), (4) which is correct or most appropriate and mark it on the answer sheet. Questions are from the O/L papers of 2019, 2020 and 2021 (year and number shown in brackets).", S['instr']))
    for i, m in enumerate(PAPER1, 1): st += mcq_flow(i, m, show_src=True)
    st.append(PageBreak())
    st.append(banner("PAPER II  -  Time: 2 hours  -  60 marks", S)); st.append(Spacer(1, 3))
    st.append(Paragraph("Answer five questions only, including the first question and four others. The first question carries 20 marks and each of the other questions carries 10 marks.", S['instr']))
    st.append(Spacer(1, 4)); st.append(Paragraph("<b>1.</b> (Compulsory, 10 x 2 = 20 marks)", S['sech']))
    for n, p in enumerate(D.Q1):
        srcp, text, subs, marks, _, _ = p[:6]; fig = p[6] if len(p) > 6 else None; tab = p[7] if len(p) > 7 else None
        blk = part_flow("(%s)" % "i ii iii iv v vi vii viii ix x".split()[n], text, subs, marks, fig, [tab] if tab else None)
        blk.append(Paragraph("[%s]" % esc(srcp), src)); st.append(KeepTogether(blk)); st.append(Spacer(1, 5))
    for n, (title, srcq, parts) in enumerate(D.PAPER2_OPTIONAL, 2):
        st.append(PageBreak() if n in (2, 4, 6) else Spacer(1, 10))
        st.append(Paragraph("<b>%d. %s</b> (10 marks) &nbsp;<font size=7.5 color='#666666'>[%s]</font>" % (n, esc(title), esc(srcq)), S['sech']))
        for p in parts:
            label, text, subs, marks = p[:4]; fig = p[6] if len(p) > 6 else None; tabs = p[7] if len(p) > 7 else None
            st.append(KeepTogether(part_flow(label, text, subs, marks, fig, tabs))); st.append(Spacer(1, 3))
    doc.build(st); print("WROTE", path)

def mcq_key_table(mcqs, per=8):
    cells = [Paragraph("<b>%d.</b> (%d)" % (i, m['ans'] + 1), S['ans']) for i, m in enumerate(mcqs, 1)]
    rows = [cells[k:k + per] for k in range(0, len(cells), per)]
    while len(rows[-1]) < per: rows[-1].append(Paragraph('', S['ans']))
    t = Table(rows, colWidths=[FW / per] * per)
    t.setStyle(TableStyle([('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#d0d0d0')), ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3), ('LEFTPADDING', (0, 0), (-1, -1), 5)]))
    return t

def marking(path):
    spec = {"book": "Grade 10 Information & Communication Technology", "chapter": "Third Term Test", "strands": "Marking Scheme (official O/L keys and marking points)"}
    doc = _doc(path, spec); a = _title(spec, S, "Marking Scheme", show_name_line=False)
    a.append(banner("PAPER I - MCQ ANSWERS", S)); a.append(Spacer(1, 5)); a.append(mcq_key_table(PAPER1)); a.append(Spacer(1, 10))
    a.append(banner("PAPER II", S)); a.append(Spacer(1, 4))
    a.append(Paragraph("<b>1.</b> (20 marks)", S['q']))
    for n, p in enumerate(D.Q1):
        a.append(Paragraph("<b>(%s)</b> %s" % ("i ii iii iv v vi vii viii ix x".split()[n], fmt(" ".join(p[4]))), S['ans']))
    for n, (title, srcq, parts) in enumerate(D.PAPER2_OPTIONAL, 2):
        a.append(Spacer(1, 6)); a.append(Paragraph("<b>%d. %s</b> (10 marks)" % (n, esc(title)), S['q']))
        for p in parts:
            if p[3]: a.append(Paragraph("<b>%s</b> %s" % (p[0], fmt(" ".join(p[4]))), S['ans']))
    a.append(Spacer(1, 8)); a.append(Paragraph("<b>Total:</b> Paper I 40 + Paper II 60 (Q1 20 + best four of Q2-Q7 at 10 each) = 100. Grades: A 75+, B 65-74, C 50-64, S 35-49, W below 35.", S['ans']))
    doc.build(a); print("WROTE", path)

def worked(path):
    spec = {"book": "Grade 10 Information & Communication Technology", "chapter": "Third Term Test", "strands": "Worked Answer Sheet: Paper I and Paper II"}
    doc = _doc(path, spec); st = _title(spec, S, "Every answer with its reasoning and working", show_name_line=False)
    st.append(banner("PAPER I - MULTIPLE CHOICE (40)", S)); st.append(Spacer(1, 4))
    for i, m in enumerate(PAPER1, 1):
        st.append(KeepTogether([Paragraph("<b>%d.</b> %s <font size=7.5 color='#666666'>[%s]</font>" % (i, fmt(m['q']), esc(m['src'])), S['q']),
                                Paragraph("<b>Answer: (%d)</b> %s" % (m['ans'] + 1, fmt(m['opts'][m['ans']])), S['ans']), Paragraph(fmt(m['why']), why)]))
    st.append(PageBreak()); st.append(banner("PAPER II - QUESTION 1 (compulsory)", S)); st.append(Spacer(1, 4))
    for n, p in enumerate(D.Q1):
        blk = [Paragraph("<b>(%s)</b> %s" % ("i ii iii iv v vi vii viii ix x".split()[n], fmt(p[1][:160] + ("..." if len(p[1]) > 160 else ""))), S['ans'])]
        for l in p[5]: blk.append(Paragraph(fmt(l), why))
        st.append(KeepTogether(blk))
    for n, (title, srcq, parts) in enumerate(D.PAPER2_OPTIONAL, 2):
        st.append(Spacer(1, 8)); st.append(banner("PAPER II - QUESTION %d: %s" % (n, title), S)); st.append(Spacer(1, 4))
        for p in parts:
            if not p[3]: continue
            blk = [Paragraph("<b>%s</b> (%d marks)" % (p[0], p[3]), S['ans'])]
            for l in p[5]: blk.append(Paragraph(fmt(l), why))
            fig = p[6] if len(p) > 6 else None
            if fig and os.path.exists(fig) and n == 5:
                im = sized_image(fig, 62); im.hAlign = 'LEFT'; blk.append(im)
            st.append(KeepTogether(blk))
    doc.build(st); print("WROTE", path)

def quiz_paper(path):
    spec = {"book": "Grade 10 Information & Communication Technology", "chapter": "Quick Quiz: 10 Key Questions from Every Chapter",
            "strands": "Chapters 1 to 9; 22 questions from O/L papers 2019-2021 plus chapter-bank questions"}
    doc = _doc(path, spec); st = _title(spec, S, "90 multiple-choice questions, 10 per chapter")
    st.append(banner("MULTIPLE CHOICE QUESTIONS (90)", S)); st.append(Spacer(1, 3))
    st.append(Paragraph("Choose the correct or most appropriate answer (1), (2), (3) or (4). Questions taken from O/L papers show the year in brackets.", S['instr']))
    for i, m in enumerate(quiz, 1):
        if m.get('group'): st.append(Paragraph(esc(m['group']), S['group']))
        st += mcq_flow(i, m, show_src=m['src'] != "Chapter bank")
    doc.build(st); print("WROTE", path)

def quiz_key(path):
    spec = {"book": "Grade 10 Information & Communication Technology", "chapter": "Quick Quiz: 10 Key Questions from Every Chapter", "strands": "Answer Key"}
    doc = _doc(path, spec); a = _title(spec, S, "Answer Key", show_name_line=False)
    a.append(banner("ANSWERS", S)); a.append(Spacer(1, 5)); a.append(mcq_key_table(quiz, 10)); doc.build(a); print("WROTE", path)

def quiz_worked(path):
    spec = {"book": "Grade 10 Information & Communication Technology", "chapter": "Quick Quiz: 10 Key Questions from Every Chapter", "strands": "Worked Answer Sheet"}
    doc = _doc(path, spec); st = _title(spec, S, "Every answer with its reasoning", show_name_line=False)
    st.append(banner("ANSWERS WITH EXPLANATIONS (90)", S)); st.append(Spacer(1, 4))
    for i, m in enumerate(quiz, 1):
        if m.get('group'): st.append(Paragraph(esc(m['group']), S['group']))
        st.append(KeepTogether([Paragraph("<b>%d.</b> %s" % (i, fmt(m['q'])), S['q']),
                                Paragraph("<b>Answer: (%d)</b> %s" % (m['ans'] + 1, fmt(m['opts'][m['ans']])), S['ans']), Paragraph(fmt(m['why']), why)]))
    doc.build(st); print("WROTE", path)

if __name__ == "__main__":
    t = os.path.join(OUT, "1 - Third Term Test"); q = os.path.join(OUT, "2 - Quick Quiz (10 per chapter)")
    os.makedirs(t, exist_ok=True); os.makedirs(q, exist_ok=True)
    paper(os.path.join(t, "G10-ICT - Third Term Test (O-L past paper questions).pdf"))
    marking(os.path.join(t, "G10-ICT - Third Term Test - MARKING SCHEME.pdf"))
    worked(os.path.join(t, "G10-ICT - Third Term Test - WORKED ANSWERS.pdf"))
    quiz_paper(os.path.join(q, "G10-ICT - Quick Quiz - 10 Questions per Chapter.pdf"))
    quiz_key(os.path.join(q, "G10-ICT - Quick Quiz - 10 Questions per Chapter - ANSWERS.pdf"))
    quiz_worked(os.path.join(q, "G10-ICT - Quick Quiz - 10 Questions per Chapter - WORKED ANSWERS.pdf"))
    print("paper1 letters", sorted(collections.Counter(m['ans'] + 1 for m in PAPER1).items()))
    print("quiz letters", sorted(collections.Counter(m['ans'] + 1 for m in quiz).items()))
