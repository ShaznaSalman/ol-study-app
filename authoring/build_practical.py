# -*- coding: utf-8 -*-
"""Practical-exercises PDF for ICT chapters: worked examples + practice sets + answer key."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.colors import HexColor, black, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, KeepTogether)

ACCENT = HexColor('#0e6b6b')
MUT = HexColor('#555555')

def _esc(s):
    return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')

def build_practical(meta, intro, sections, out):
    """sections: list of dicts with keys:
       heading, method(list of str, optional), worked(list of (problem, [steps...], answer)),
       practice(list of (problem, answer))
    """
    doc = BaseDocTemplate(out, pagesize=A4,
                          leftMargin=16*mm, rightMargin=16*mm, topMargin=14*mm, bottomMargin=14*mm)
    fw, fh = doc.width, doc.height
    frame = Frame(doc.leftMargin, doc.bottomMargin, fw, fh, id='n')
    def footer(c, d):
        c.saveState(); c.setFont('Helvetica', 7.5); c.setFillColor(MUT)
        c.drawString(doc.leftMargin, 9*mm, meta['book'])
        c.drawRightString(doc.leftMargin+fw, 9*mm, 'Page %d' % d.page)
        c.restoreState()
    doc.addPageTemplates([PageTemplate(id='all', frames=[frame], onPage=footer)])

    H1 = ParagraphStyle('H1', fontName='Helvetica-Bold', fontSize=16, leading=19, alignment=1, textColor=black)
    H2 = ParagraphStyle('H2', fontName='Helvetica-Bold', fontSize=11, leading=13, alignment=1, textColor=black)
    SUB = ParagraphStyle('SUB', fontName='Helvetica-Oblique', fontSize=9, leading=12, alignment=1, textColor=MUT)
    SEC = ParagraphStyle('SEC', fontName='Helvetica-Bold', fontSize=11.5, leading=14, textColor=ACCENT, spaceBefore=8, spaceAfter=3)
    BODY = ParagraphStyle('BODY', fontName='Helvetica', fontSize=9.6, leading=13, textColor=black)
    METH = ParagraphStyle('METH', fontName='Helvetica', fontSize=9.4, leading=12.5, textColor=HexColor('#1f4e79'), leftIndent=8)
    WP = ParagraphStyle('WP', fontName='Helvetica-Bold', fontSize=9.6, leading=12.5, textColor=black)
    WS = ParagraphStyle('WS', fontName='Helvetica', fontSize=9.3, leading=12, textColor=HexColor('#333333'), leftIndent=12)
    WA = ParagraphStyle('WA', fontName='Helvetica-Bold', fontSize=9.4, leading=12, textColor=HexColor('#1f7a3d'), leftIndent=12)
    PP = ParagraphStyle('PP', fontName='Helvetica', fontSize=9.6, leading=13.5, textColor=black)
    AK = ParagraphStyle('AK', fontName='Helvetica', fontSize=9.2, leading=12.5, textColor=black)

    story = []
    story.append(Paragraph(_esc(meta['book']), H1))
    story.append(Paragraph(_esc(meta['chapter']), H2))
    story.append(Paragraph('Practical Exercises &amp; Worked Examples', SUB))
    story.append(Spacer(1, 4))
    story.append(Table([['']], colWidths=[fw], style=TableStyle([('LINEBELOW',(0,0),(-1,-1),1.1,ACCENT)])))
    story.append(Spacer(1, 6))
    if intro:
        story.append(Paragraph(_esc(intro), BODY)); story.append(Spacer(1, 4))

    answer_key = []
    pnum = 0
    for sec in sections:
        blk = [Paragraph(_esc(sec['heading']), SEC)]
        for m in sec.get('method', []):
            blk.append(Paragraph('• ' + _esc(m), METH))
        for (prob, steps, ans) in sec.get('worked', []):
            blk.append(Spacer(1,2))
            blk.append(Paragraph('Worked example: ' + _esc(prob), WP))
            for s in steps:
                blk.append(Paragraph(_esc(s), WS))
            blk.append(Paragraph('Answer: ' + _esc(ans), WA))
        story.append(KeepTogether(blk))
        # practice
        prac = sec.get('practice', [])
        if prac:
            story.append(Spacer(1,2))
            story.append(Paragraph('<b>Practice:</b>', BODY))
            for (prob, ans) in prac:
                pnum += 1
                story.append(Paragraph('%d. %s' % (pnum, _esc(prob)), PP))
                answer_key.append('%d. %s' % (pnum, _esc(ans)))
    # answer key
    story.append(Spacer(1, 8))
    story.append(Table([['']], colWidths=[fw], style=TableStyle([('LINEBELOW',(0,0),(-1,-1),0.8,MUT)])))
    story.append(Paragraph('Answer Key', SEC))
    # two-column answer key via table
    half = (len(answer_key)+1)//2
    col1 = answer_key[:half]; col2 = answer_key[half:]
    rows = []
    for i in range(half):
        a = Paragraph(col1[i], AK) if i < len(col1) else Paragraph('', AK)
        b = Paragraph(col2[i], AK) if i < len(col2) else Paragraph('', AK)
        rows.append([a, b])
    if rows:
        t = Table(rows, colWidths=[fw/2-4, fw/2-4])
        t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),1),('BOTTOMPADDING',(0,0),(-1,-1),1)]))
        story.append(t)
    doc.build(story)
    print('WROTE', out, '(practical,', pnum, 'practice problems)')
