#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reusable question-paper PDF builder (ReportLab Platypus).

build(spec, questions_path, answers_path=None)
  * questions_path : the question paper (Sections A-D), no answer key
  * answers_path   : if given, the answer key is written to this SEPARATE pdf;
                     if None, the answer key is appended to the question paper.

Formula markup inside any text:  H2O -> H<sub>2</sub>O (auto),  _{x} / ^{2-} explicit.
"""
import sys, json, re, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.utils import ImageReader
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, KeepTogether, Image)

LETTERS = ['A', 'B', 'C', 'D', 'E', 'F']
_SUB = re.compile(r'(?<=[A-Za-z\)\]])(\d+)')
BLANK = "#c9c9c9"   # colour of fill-in lines (not text)

def esc(s):
    return (str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))

def fmt(s):
    s = esc(s)
    s = re.sub(r'_\{([^}]*)\}', r'<sub>\1</sub>', s)
    s = re.sub(r'\^\{([^}]*)\}', r'<super>\1</super>', s)
    if not os.environ.get('OL_NOSUB'):
        s = _SUB.sub(r'<sub>\1</sub>', s)
    return s

def styles():
    ss = getSampleStyleSheet()
    B = colors.black
    o = {}
    o['book'] = ParagraphStyle('book', parent=ss['Normal'], fontName='Helvetica-Bold', fontSize=15,
                               alignment=TA_CENTER, textColor=B, spaceAfter=2, leading=18)
    o['chap'] = ParagraphStyle('chap', parent=ss['Normal'], fontName='Helvetica-Bold', fontSize=12.5,
                               alignment=TA_CENTER, textColor=B, spaceAfter=2, leading=16)
    o['sub'] = ParagraphStyle('sub', parent=ss['Normal'], fontName='Helvetica-Oblique', fontSize=9.5,
                              alignment=TA_CENTER, textColor=B, spaceAfter=2, leading=12)
    o['meta'] = ParagraphStyle('meta', parent=ss['Normal'], fontName='Helvetica', fontSize=9,
                               alignment=TA_CENTER, textColor=B, spaceAfter=2, leading=11)
    o['sech'] = ParagraphStyle('sech', parent=ss['Normal'], fontName='Helvetica-Bold', fontSize=11.5,
                               textColor=B, leading=15)
    o['instr'] = ParagraphStyle('instr', parent=ss['Normal'], fontName='Helvetica-Oblique', fontSize=9,
                                textColor=B, spaceAfter=4, leading=12)
    o['q'] = ParagraphStyle('q', parent=ss['Normal'], fontName='Helvetica', fontSize=10, leading=13.5,
                            spaceBefore=4, spaceAfter=1, textColor=B)
    o['opt'] = ParagraphStyle('opt', parent=ss['Normal'], fontName='Helvetica', fontSize=9.5, leading=12.5,
                              leftIndent=14, textColor=B)
    o['ow'] = ParagraphStyle('ow', parent=ss['Normal'], fontName='Helvetica', fontSize=10, leading=14,
                             spaceBefore=2, spaceAfter=2, textColor=B)
    o['ans'] = ParagraphStyle('ans', parent=ss['Normal'], fontName='Helvetica', fontSize=9.5, leading=13, textColor=B)
    o['group'] = ParagraphStyle('group', parent=ss['Normal'], fontName='Helvetica-BoldOblique', fontSize=9.5,
                                textColor=B, spaceBefore=6, spaceAfter=1, leading=12)
    o['cap'] = ParagraphStyle('cap', parent=ss['Normal'], fontName='Helvetica-Bold', fontSize=9,
                              alignment=TA_CENTER, textColor=B, spaceBefore=2, spaceAfter=3, leading=11)
    return o

def banner(text, S):
    t = Table([[Paragraph(esc(text), S['sech'])]], colWidths=[180*mm])
    t.setStyle(TableStyle([('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), 0),
                           ('TOPPADDING', (0,0), (-1,-1), 2), ('BOTTOMPADDING', (0,0), (-1,-1), 4),
                           ('LINEBELOW', (0,0), (-1,-1), 1.2, colors.black)]))
    return t

def sized_image(path, width_mm):
    ir = ImageReader(path)
    iw, ih = ir.getSize()
    w = width_mm*mm
    return Image(path, width=w, height=w*ih/iw)

def _page_fn(spec):
    def hf(canvas, d):
        canvas.saveState()
        canvas.setFont('Helvetica', 7.5)
        canvas.setFillColor(colors.black)
        canvas.drawString(15*mm, 8*mm, spec.get('book', ''))
        canvas.drawRightString(A4[0]-15*mm, 8*mm, "Page %d" % d.page)
        canvas.setStrokeColor(colors.HexColor('#cccccc'))
        canvas.line(15*mm, 11*mm, A4[0]-15*mm, 11*mm)
        canvas.restoreState()
    return hf

def _doc(path, spec):
    doc = BaseDocTemplate(path, pagesize=A4, leftMargin=15*mm, rightMargin=15*mm,
                          topMargin=14*mm, bottomMargin=16*mm,
                          title=spec.get('chapter', 'Question Paper'), author='O/L Classes')
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id='main')
    doc.addPageTemplates([PageTemplate(id='main', frames=[frame], onPage=_page_fn(spec))])
    return doc

def _title(spec, S, subtitle, show_name_line=True):
    out = [Paragraph(esc(spec.get('book', '')), S['book']),
           Paragraph(esc(spec.get('chapter', '')), S['chap'])]
    if spec.get('strands'):
        out.append(Paragraph(esc(spec['strands']), S['sub']))
    out.append(Paragraph(subtitle, S['meta']))
    if show_name_line:
        out.append(Spacer(1, 3))
        out.append(Paragraph("Name: ______________________________   Class: ____________   Date: ____________", S['meta']))
    if spec.get('note'):
        out.append(Paragraph(esc(spec['note']), S['meta']))
    out.append(Spacer(1, 8))
    return out

def _questions(spec, S):
    fw = (A4[0] - 30*mm)
    st = []
    # A
    mcqs = spec.get('mcqs', [])
    st.append(banner("SECTION A — MULTIPLE CHOICE QUESTIONS (%d)" % len(mcqs), S))
    st.append(Spacer(1, 3))
    st.append(Paragraph("Choose the most appropriate answer (A, B, C or D).", S['instr']))
    for i, m in enumerate(mcqs, 1):
        if m.get('group'):
            st.append(Paragraph(esc(m['group']), S['group']))
        cells = [Paragraph("<b>%s.</b> %s" % (LETTERS[j], fmt(o)), S['opt']) for j, o in enumerate(m['opts'])]
        opt_rows = []
        for k in range(0, len(cells), 2):
            pair = cells[k:k+2]
            if len(pair) == 1:
                pair.append(Paragraph('', S['opt']))
            opt_rows.append(pair)
        data = [[Paragraph("<b>%d.</b> %s" % (i, fmt(m['q'])), S['q']), '']] + opt_rows
        ot = Table(data, colWidths=[fw/2.0-2, fw/2.0-2])
        ot.setStyle(TableStyle([('SPAN', (0,0), (1,0)), ('TOPPADDING', (0,0), (-1,-1), 0),
                                ('BOTTOMPADDING', (0,0), (-1,-1), 1), ('LEFTPADDING', (0,0), (-1,-1), 0),
                                ('VALIGN', (0,0), (-1,-1), 'TOP'), ('TOPPADDING', (0,0), (-1,0), 4)]))
        st.append(ot)
    # B
    ow = spec.get('oneword', [])
    st.append(PageBreak())
    st.append(banner("SECTION B — ONE-WORD / ONE-LINE ANSWER QUESTIONS (%d)" % len(ow), S))
    st.append(Spacer(1, 3))
    st.append(Paragraph("Write a single word or short phrase on the line.", S['instr']))
    for i, w in enumerate(ow, 1):
        if w.get('group'):
            st.append(Paragraph(esc(w['group']), S['group']))
        st.append(Paragraph("<b>%d.</b> %s &nbsp;<font color='%s'>__________________________</font>" % (i, fmt(w['q']), BLANK), S['ow']))
    # C
    exp = spec.get('experiments', [])
    if exp:
        st.append(PageBreak())
        st.append(banner("SECTION C — %s (%d)" % (spec.get('exp_title', 'EXPERIMENTS, ACTIVITIES & TESTS'), len(exp)), S))
        st.append(Spacer(1, 3))
        st.append(Paragraph(fmt(spec.get('exp_instr', 'Questions on the activities, tests and experiments described in the chapter.')), S['instr']))
        for i, e in enumerate(exp, 1):
            if e.get('group'):
                st.append(Paragraph(esc(e['group']), S['group']))
            st.append(Paragraph("<b>%d.</b> %s &nbsp;<font color='%s'>______________________</font>" % (i, fmt(e['q']), BLANK), S['ow']))
    # D
    dia = spec.get('diagrams', [])
    if dia:
        st.append(PageBreak())
        total = sum(len(d['qs']) for d in dia)
        st.append(banner("SECTION D — DIAGRAM / FIGURE-BASED QUESTIONS (%d)" % total, S))
        st.append(Spacer(1, 3))
        st.append(Paragraph("Study each figure (taken from the textbook) and answer the questions below it.", S['instr']))
        qn = 1
        for d in dia:
            fig = []
            if os.path.exists(d['img']):
                fig.append(sized_image(d['img'], d.get('width_mm', 90)))
            if d.get('caption'):
                fig.append(Paragraph(esc(d['caption']), S['cap']))
            fq = d['qs'][0]
            fig.append(Paragraph("<b>%d.</b> %s &nbsp;<font color='%s'>____________________</font>" % (qn, fmt(fq['q']), BLANK), S['ow']))
            qn += 1
            st.append(KeepTogether(fig))
            for qq in d['qs'][1:]:
                st.append(Paragraph("<b>%d.</b> %s &nbsp;<font color='%s'>____________________</font>" % (qn, fmt(qq['q']), BLANK), S['ow']))
                qn += 1
            st.append(Spacer(1, 4))
    return st

def _answers(spec, S, standalone):
    fw = (A4[0] - 30*mm)
    st = []
    st.append(banner("ANSWER KEY", S))
    st.append(Spacer(1, 5))
    mcqs = spec.get('mcqs', [])
    st.append(Paragraph("<b>Section A — MCQ Answers</b>", S['q']))
    cells = [Paragraph("<b>%d.</b> %s" % (i, LETTERS[m['ans']]), S['ans']) for i, m in enumerate(mcqs, 1)]
    pc = 6
    rows = []
    for k in range(0, len(cells), pc):
        row = cells[k:k+pc]
        while len(row) < pc:
            row.append(Paragraph('', S['ans']))
        rows.append(row)
    if rows:
        at = Table(rows, colWidths=[fw/pc]*pc)
        at.setStyle(TableStyle([('GRID', (0,0), (-1,-1), 0.4, colors.HexColor('#d0d0d0')),
                                ('TOPPADDING', (0,0), (-1,-1), 3), ('BOTTOMPADDING', (0,0), (-1,-1), 3),
                                ('LEFTPADDING', (0,0), (-1,-1), 5)]))
        st.append(at)
    ow = spec.get('oneword', [])
    st.append(Spacer(1, 8))
    st.append(Paragraph("<b>Section B — One-Word / One-Line Answers</b>", S['q']))
    for i, w in enumerate(ow, 1):
        st.append(Paragraph("<b>%d.</b> %s" % (i, fmt(w['a'])), S['ans']))
    exp = spec.get('experiments', [])
    if exp:
        st.append(Spacer(1, 8))
        st.append(Paragraph("<b>Section C — %s Answers</b>" % spec.get('exp_title_short', 'Experiments / Activities'), S['q']))
        for i, e in enumerate(exp, 1):
            st.append(Paragraph("<b>%d.</b> %s" % (i, fmt(e['a'])), S['ans']))
    dia = spec.get('diagrams', [])
    dq = [(qq['q'], qq['a']) for d in dia for qq in d['qs']]
    if dq:
        st.append(Spacer(1, 8))
        st.append(Paragraph("<b>Section D — Diagram Question Answers</b>", S['q']))
        for i, (q, a) in enumerate(dq, 1):
            st.append(Paragraph("<b>%d.</b> %s" % (i, fmt(a)), S['ans']))
    return st

def build(spec, questions_path, answers_path=None):
    S = styles()
    # ---- question paper ----
    qdoc = _doc(questions_path, spec)
    story = _title(spec, S, spec.get("subtitle", "Chapter Question Paper &nbsp;&bull;&nbsp; MCQ &bull; One-Word &bull; Experiments &bull; Diagrams"))
    story += _questions(spec, S)
    if not answers_path:
        story.append(PageBreak())
        story += _answers(spec, S, standalone=False)
    qdoc.build(story)
    msg = "WROTE %s | A:%d B:%d C:%d D:%d" % (questions_path, len(spec.get('mcqs', [])),
          len(spec.get('oneword', [])), len(spec.get('experiments', [])),
          sum(len(d['qs']) for d in spec.get('diagrams', [])))
    # ---- separate answer pdf ----
    if answers_path:
        adoc = _doc(answers_path, spec)
        astory = _title(spec, S, "Answer Key", show_name_line=False)
        astory += _answers(spec, S, standalone=True)
        adoc.build(astory)
        msg += "\nWROTE %s (answers)" % answers_path
    print(msg)

if __name__ == '__main__':
    spec = json.load(open(sys.argv[1], encoding='utf-8'))
    build(spec, sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
