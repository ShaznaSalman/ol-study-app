# -*- coding: utf-8 -*-
"""Build the Grade 11 ICT quick quiz (10 per lesson), answer key and worked answers."""
import sys, os, random, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
sys.argv = sys.argv[:1]
from term_papers_g10ict import mcq_flow, mcq_key_table, S, why, banner, esc, fmt, _doc, _title, Paragraph, Spacer, KeepTogether
from g11ict_quiz_data import CHAPTERS

quiz = []
for ch in sorted(CHAPTERS):
    title, qs = CHAPTERS[ch]
    assert len(qs) == 10, (ch, len(qs))
    for i, q in enumerate(qs):
        q = dict(q, ch=ch, src="")
        if i == 0: q['group'] = "Lesson %d: %s" % (ch, title)
        quiz.append(q)
rng = random.Random(11)
for q in quiz:
    idx = list(range(4)); rng.shuffle(idx)
    q['opts'] = [q['opts'][i] for i in idx]; q['ans'] = idx.index(q['ans'])
for q in quiz:
    assert len(set(o.lower() for o in q['opts'])) == 4 and 0 <= q['ans'] < 4

BOOK = "Grade 11 Information & Communication Technology"
CHAP = "Quick Quiz: 10 Key Questions from Every Lesson"

def paper(path):
    spec = {"book": BOOK, "chapter": CHAP, "strands": "Lessons 1 to 6: Programming; Information Systems; Internet and e-mail; Multimedia; Web design; ICT and Society"}
    doc = _doc(path, spec); st = _title(spec, S, "60 multiple-choice questions, 10 per lesson, covering every section of the lesson")
    st.append(banner("MULTIPLE CHOICE QUESTIONS (60)", S)); st.append(Spacer(1, 3))
    st.append(Paragraph("Choose the correct or most appropriate answer (1), (2), (3) or (4).", S['instr']))
    for i, m in enumerate(quiz, 1):
        if m.get('group'): st.append(Paragraph(esc(m['group']), S['group']))
        st += mcq_flow(i, m)
    doc.build(st); print("WROTE", path)

def key(path):
    spec = {"book": BOOK, "chapter": CHAP, "strands": "Answer Key"}
    doc = _doc(path, spec); a = _title(spec, S, "Answer Key", show_name_line=False)
    a.append(banner("ANSWERS", S)); a.append(Spacer(1, 5)); a.append(mcq_key_table(quiz, 10)); doc.build(a); print("WROTE", path)

def worked(path):
    spec = {"book": BOOK, "chapter": CHAP, "strands": "Worked Answer Sheet"}
    doc = _doc(path, spec); st = _title(spec, S, "Every answer with its reasoning", show_name_line=False)
    st.append(banner("ANSWERS WITH EXPLANATIONS (60)", S)); st.append(Spacer(1, 4))
    for i, m in enumerate(quiz, 1):
        if m.get('group'): st.append(Paragraph(esc(m['group']), S['group']))
        st.append(KeepTogether([Paragraph("<b>%d.</b> %s" % (i, fmt(m['q'])), S['q']),
                                Paragraph("<b>Answer: (%d)</b> %s" % (m['ans'] + 1, fmt(m['opts'][m['ans']])), S['ans']), Paragraph(fmt(m['why']), why)]))
    doc.build(st); print("WROTE", path)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    paper(os.path.join(OUT, "G11-ICT - Quick Quiz - 10 Questions per Lesson.pdf"))
    key(os.path.join(OUT, "G11-ICT - Quick Quiz - 10 Questions per Lesson - ANSWERS.pdf"))
    worked(os.path.join(OUT, "G11-ICT - Quick Quiz - 10 Questions per Lesson - WORKED ANSWERS.pdf"))
    print("letters", sorted(collections.Counter(m['ans'] + 1 for m in quiz).items()))
