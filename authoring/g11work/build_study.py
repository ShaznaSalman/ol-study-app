# -*- coding: utf-8 -*-
"""Builders for the Activities/Practicals doc and the Short Notes doc.
Reuses fmt/esc from build_paper and the black-text house style.
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from build_paper import esc, fmt, _doc, _title, styles as paper_styles, sized_image
from reportlab.lib.utils import ImageReader
from reportlab.platypus import Image
from reportlab.pdfbase.pdfmetrics import stringWidth

def _frac(num, den, fs=9.3):
    from reportlab.lib.colors import black as _bk
    w = max(stringWidth(num, 'Helvetica', fs), stringWidth(den, 'Helvetica', fs))
    cst = ParagraphStyle('fc', fontName='Helvetica', fontSize=fs, alignment=1, leading=fs+1.5, textColor=_bk)
    t = Table([[Paragraph(fmt(num), cst)], [Paragraph(fmt(den), cst)]], colWidths=[w+6])
    t.setStyle(TableStyle([('LINEABOVE', (0,1), (0,1), 0.8, _bk),
                           ('TOPPADDING', (0,0), (-1,-1), 0.5), ('BOTTOMPADDING', (0,0), (-1,-1), 0.5),
                           ('LEFTPADDING', (0,0), (-1,-1), 2), ('RIGHTPADDING', (0,0), (-1,-1), 2),
                           ('VALIGN', (0,0), (-1,-1), 'MIDDLE')]))
    return t, w+10

def _eq_row(eq, fs=9.3):
    from reportlab.lib.colors import black as _bk
    tst = ParagraphStyle('eqt', fontName='Helvetica', fontSize=fs, leading=fs+2, textColor=_bk)
    cells = []; widths = []
    lhs = (eq.get('lhs', '') + " = ") if eq.get('lhs') else ""
    lw = stringWidth(lhs.replace('_{','').replace('}',''), 'Helvetica-Bold', fs) + 4
    cells.append(Paragraph("<b>%s</b>" % fmt(lhs), tst)); widths.append(lw)
    if 'num' in eq:
        fr, fw = _frac(eq['num'], eq['den'], fs); cells.append(fr); widths.append(fw)
    else:
        rhs = fmt(eq.get('rhs', '')); cells.append(Paragraph("<b>%s</b>" % rhs, tst))
        widths.append(stringWidth(eq.get('rhs', ''), 'Helvetica-Bold', fs) + 6)
    if eq.get('trail'):
        cells.append(Paragraph("&nbsp;" + fmt(eq['trail']), tst))
        widths.append(stringWidth(' '+eq['trail'], 'Helvetica', fs) + 6)
    t = Table([cells], colWidths=widths)
    t.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'MIDDLE'), ('LEFTPADDING', (0,0), (-1,-1), 0),
                           ('RIGHTPADDING', (0,0), (-1,-1), 1), ('TOPPADDING', (0,0), (-1,-1), 2.5),
                           ('BOTTOMPADDING', (0,0), (-1,-1), 2.5)]))
    return t
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (Paragraph, Spacer, Table, TableStyle, KeepTogether,
                                Frame, PageTemplate, NextPageTemplate, BaseDocTemplate)
from reportlab.lib.pagesizes import A4
from reportlab.graphics.shapes import Drawing, Rect, String, Polygon, Line
from reportlab.lib.colors import HexColor
from apparatus import get_setup

ACCENTS = ['#0e6b6b', '#2f4b8f', '#7a3b8f', '#1f7a3d', '#b5651d',
           '#0e6b6b', '#2f4b8f', '#7a3b8f', '#1f7a3d']

def _tube(color):
    d = Drawing(18, 34)
    d.add(Rect(5, 1, 8, 30, rx=4, ry=4, fillColor=colors.white, strokeColor=HexColor('#555555'), strokeWidth=1))
    d.add(Rect(5.7, 1.6, 6.6, 15, fillColor=HexColor(color), strokeColor=None))
    d.add(Rect(3.5, 30, 11, 2.4, fillColor=HexColor('#555555'), strokeColor=None))
    return d

def _strip(steps):
    sw, sh, gap = 36, 20, 24
    n = len(steps)
    w = n*sw + (n-1)*gap
    d = Drawing(w, sh + 16)
    x = 0
    for i, (label, col) in enumerate(steps):
        d.add(Rect(x, 15, sw, sh, fillColor=HexColor(col), strokeColor=HexColor('#888888'), strokeWidth=0.6))
        d.add(String(x + sw/2, 4, label, fontSize=6.2, textAnchor='middle', fillColor=colors.black))
        if i < n-1:
            cy = 15 + sh/2
            ax = x + sw + gap/2
            d.add(Line(x+sw+3, cy, ax+3, cy, strokeColor=HexColor('#555555'), strokeWidth=1))
            d.add(Polygon([ax+3, cy+4, ax+3, cy-4, ax+10, cy], fillColor=HexColor('#555555'), strokeColor=None))
        x += sw + gap
    return d

def _st():
    ss = getSampleStyleSheet(); B = colors.black
    o = {}
    o['h'] = ParagraphStyle('h', parent=ss['Normal'], fontName='Helvetica-Bold', fontSize=10.5,
                            textColor=B, spaceBefore=7, spaceAfter=2, leading=13)
    o['f'] = ParagraphStyle('f', parent=ss['Normal'], fontName='Helvetica', fontSize=9.3,
                            textColor=B, leading=12.6, spaceAfter=1.5, leftIndent=4)
    o['steps'] = ParagraphStyle('steps', parent=ss['Normal'], fontName='Helvetica', fontSize=9.3,
                                textColor=B, leading=12.8, spaceAfter=1.5, leftIndent=12)
    o['nh'] = ParagraphStyle('nh', parent=ss['Normal'], fontName='Helvetica-Bold', fontSize=11,
                             textColor=B, spaceBefore=7, spaceAfter=2, leading=14)
    o['np'] = ParagraphStyle('np', parent=ss['Normal'], fontName='Helvetica', fontSize=9.6,
                             textColor=B, leading=13, leftIndent=12, spaceAfter=1.5)
    return o

def _rule(color='#000000', w=0.8):
    t = Table([['']], colWidths=[180*mm], rowHeights=[2])
    t.setStyle(TableStyle([('LINEBELOW', (0,0), (-1,-1), w, colors.HexColor(color))]))
    return t

def build_activities(meta, activities, out):
    S = _st()
    doc = _doc(out, meta)
    story = _title(meta, __import__('build_paper').styles(), "Practical Activities, Experiments &amp; Tests", show_name_line=False)
    for a in activities:
        block = [Paragraph(esc(a['title']), S['h']), _rule('#777777', 0.6)]
        block.append(Paragraph("<b>Aim:</b> %s" % fmt(a['aim']), S['f']))
        block.append(Paragraph("<b>You need:</b> %s" % fmt(", ".join(a['materials'])), S['f']))
        steps = "<br/>".join("%d. %s" % (i, fmt(s)) for i, s in enumerate(a['steps'], 1))
        block.append(Paragraph("<b>Method:</b>", S['f']))
        block.append(Paragraph(steps, S['steps']))
        block.append(Paragraph("<b>Observation:</b> %s" % fmt(a['observation']), S['f']))
        block.append(Paragraph("<b>Conclusion:</b> %s" % fmt(a['conclusion']), S['f']))
        story.append(KeepTogether(block))
    doc.build(story)
    print("WROTE", out, "(%d activities)" % len(activities))

def build_activities_rich(meta, activities, out):
    ss = getSampleStyleSheet(); B = colors.black
    body = ParagraphStyle('body', parent=ss['Normal'], fontName='Helvetica', fontSize=9.8,
                          textColor=B, leading=14.5, spaceAfter=3)
    steps = ParagraphStyle('steps2', parent=ss['Normal'], fontName='Helvetica', fontSize=9.8,
                           textColor=B, leading=15.5, leftIndent=16, spaceAfter=3)
    doc = _doc(out, meta)
    story = _title(meta, paper_styles(), "Practical Activities, Experiments &amp; Tests", show_name_line=False)
    story.append(Spacer(1, 4))
    fullw = A4[0] - 30*mm
    for idx, a in enumerate(activities):
        acc = a.get('accent', ACCENTS[idx % len(ACCENTS)])
        res = a.get('result')
        icon_col = res[-1][1] if res else acc
        title = ParagraphStyle('t', parent=ss['Normal'], fontName='Helvetica-Bold', fontSize=12,
                               textColor=HexColor(acc), leading=15)
        inner = []
        head = Table([[_tube(icon_col), Paragraph(esc(a['title']), title)]], colWidths=[22, fullw-70])
        head.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'MIDDLE'), ('LEFTPADDING', (0,0), (-1,-1), 0),
                                  ('BOTTOMPADDING', (0,0), (-1,-1), 4)]))
        inner.append(head)
        def lbl(name, color):
            return "<font color='%s'><b>%s</b></font> " % (color, name)
        inner.append(Paragraph(lbl("Aim:", acc) + fmt(a['aim']), body))
        inner.append(Paragraph(lbl("You need:", acc) + fmt(", ".join(a['materials'])), body))
        inner.append(Paragraph(lbl("Method:", acc), body))
        inner.append(Paragraph("<br/>".join("%d. &nbsp;%s" % (i, fmt(s)) for i, s in enumerate(a['steps'], 1)), steps))
        inner.append(Paragraph(lbl("Observation:", '#b5651d') + fmt(a['observation']), body))
        if res:
            st_tbl = Table([[_strip(res)]], colWidths=[fullw-60])
            st_tbl.setStyle(TableStyle([('LEFTPADDING', (0,0), (-1,-1), 16), ('TOPPADDING', (0,0), (-1,-1), 2),
                                        ('BOTTOMPADDING', (0,0), (-1,-1), 4)]))
            inner.append(st_tbl)
        inner.append(Paragraph(lbl("Conclusion:", '#1f7a3d') + fmt(a['conclusion']), body))
        setup = get_setup(a['setup'], icon_col) if a.get('setup') else None
        if setup is not None:
            setcap = Paragraph("<font color='%s'><b>Setup</b></font>" % acc,
                               ParagraphStyle('sc', fontName='Helvetica-Bold', fontSize=8.5,
                                              alignment=1, textColor=HexColor(acc), spaceAfter=2))
            setup.hAlign = 'CENTER'
            right = [setcap, setup]
            card = Table([[inner, right]], colWidths=[fullw-190, 190])
            card.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), HexColor('#f6f7fa')),
                                      ('LINEBEFORE', (0,0), (0,0), 3.5, HexColor(acc)),
                                      ('BOX', (0,0), (-1,-1), 0.5, HexColor('#e2e4ea')),
                                      ('VALIGN', (0,0), (0,0), 'TOP'), ('VALIGN', (1,0), (1,0), 'MIDDLE'),
                                      ('LEFTPADDING', (0,0), (0,0), 12), ('RIGHTPADDING', (0,0), (-1,-1), 8),
                                      ('LEFTPADDING', (1,0), (1,0), 6),
                                      ('TOPPADDING', (0,0), (-1,-1), 9), ('BOTTOMPADDING', (0,0), (-1,-1), 9)]))
        else:
            card = Table([[inner]], colWidths=[fullw])
            card.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), HexColor('#f6f7fa')),
                                      ('LINEBEFORE', (0,0), (-1,-1), 3.5, HexColor(acc)),
                                      ('BOX', (0,0), (-1,-1), 0.5, HexColor('#e2e4ea')),
                                      ('LEFTPADDING', (0,0), (-1,-1), 12), ('RIGHTPADDING', (0,0), (-1,-1), 10),
                                      ('TOPPADDING', (0,0), (-1,-1), 9), ('BOTTOMPADDING', (0,0), (-1,-1), 9)]))
        story.append(KeepTogether(card))
        story.append(Spacer(1, 10))
    doc.build(story)
    print("WROTE", out, "(rich, %d activities)" % len(activities))

NOTE_ACCENTS = ['#0e6b6b', '#2f4b8f', '#7a3b8f', '#1f7a3d', '#b5651d',
                '#0b3d5c', '#a23b72', '#2f6b2f']

def notefmt(s):
    """fmt() plus note markup: [[x]] -> bold+highlight, **x** -> bold."""
    t = fmt(s)
    t = re.sub(r'\[\[(.+?)\]\]', r'<b><font backColor="#ffe98a">\1</font></b>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    return t

def build_notes_twocol(meta, intro, sections, out):
    PW, PH = A4
    lm = rm = 15*mm; tm = 14*mm; bm = 16*mm; gap = 7*mm
    colw = (PW - lm - rm - gap) / 2.0
    headerH = 74
    B = colors.black

    def foot(canvas, doc):
        canvas.saveState(); canvas.setFont('Helvetica', 7.5); canvas.setFillColor(B)
        canvas.drawString(lm, 8*mm, meta.get('book', ''))
        canvas.drawRightString(PW-rm, 8*mm, 'Page %d' % doc.page)
        canvas.setStrokeColor(HexColor('#cccccc')); canvas.line(lm, 11*mm, PW-rm, 11*mm)
        canvas.restoreState()

    def head1(canvas, doc):
        foot(canvas, doc)
        cx = PW/2.0; cy = PH - tm - 4
        canvas.setFillColor(B)
        canvas.setFont('Helvetica-Bold', 15); canvas.drawCentredString(cx, cy-6, meta.get('book', ''))
        canvas.setFont('Helvetica-Bold', 12.5); canvas.drawCentredString(cx, cy-22, meta.get('chapter', ''))
        if meta.get('strands'):
            canvas.setFont('Helvetica-Oblique', 9.5); canvas.drawCentredString(cx, cy-35, meta['strands'])
        canvas.setFont('Helvetica', 9); canvas.drawCentredString(cx, cy-47, 'Short Notes & Revision Summary')
        canvas.setStrokeColor(HexColor('#1f7a3d')); canvas.setLineWidth(1.4)
        canvas.line(lm, cy-54, PW-rm, cy-54)

    topY1 = PH - tm - headerH
    f = dict(leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    fL1 = Frame(lm, bm, colw, topY1-bm, id='L1', **f)
    fR1 = Frame(lm+colw+gap, bm, colw, topY1-bm, id='R1', **f)
    topY = PH - tm
    fL = Frame(lm, bm, colw, topY-bm, id='L', **f)
    fR = Frame(lm+colw+gap, bm, colw, topY-bm, id='R', **f)
    doc = BaseDocTemplate(out, pagesize=A4, leftMargin=lm, rightMargin=rm, topMargin=tm, bottomMargin=bm,
                          title=meta.get('chapter', 'Short Notes'), author='O/L Classes')
    doc.addPageTemplates([PageTemplate(id='first', frames=[fL1, fR1], onPage=head1),
                          PageTemplate(id='later', frames=[fL, fR], onPage=foot)])

    ss = getSampleStyleSheet()
    np = ParagraphStyle('np', parent=ss['Normal'], fontName='Helvetica', fontSize=9.7,
                        textColor=B, leading=13, spaceAfter=2, leftIndent=10, firstLineIndent=-10)
    introst = ParagraphStyle('intro', parent=ss['Normal'], fontName='Helvetica-Oblique', fontSize=9.7,
                             textColor=B, leading=13, spaceAfter=3)

    story = [NextPageTemplate('later')]
    if intro:
        story.append(Paragraph(notefmt(intro), introst))
        story.append(Spacer(1, 5))

    for i, sec in enumerate(sections):
        acc = NOTE_ACCENTS[i % len(NOTE_ACCENTS)]
        hstyle = ParagraphStyle('h%d' % i, parent=ss['Normal'], fontName='Helvetica-Bold', fontSize=11.5,
                                textColor=HexColor(acc), leading=14, spaceBefore=3, spaceAfter=2.5)
        inner = [Paragraph(esc(sec['heading']), hstyle)]
        rule = Table([['']], colWidths=[colw], rowHeights=[2])
        rule.setStyle(TableStyle([('LINEBELOW', (0,0), (-1,-1), 0.6, HexColor(acc))]))
        inner.append(rule)
        for p in sec.get('points', []):
            inner.append(Paragraph("<font color='%s'>&bull;</font>&nbsp; %s" % (acc, notefmt(p)), np))
        for eq in sec.get('equations', []):
            inner.append(_eq_row(eq))
        if sec.get('images'):
            capst = ParagraphStyle('cap%d' % i, parent=ss['Normal'], fontName='Helvetica', fontSize=8.2,
                                   textColor=B, alignment=1, leading=10, spaceAfter=3)
            imgs = [im for im in sec['images'] if os.path.exists(im[0])]
            if len(imgs) == 1:
                # single diagram: render as large as the column allows
                path, cap = imgs[0][0], imgs[0][1]
                ir = ImageReader(path); iw, ih = ir.getSize(); ar = iw/float(ih)
                w = colw if ar > 1.25 else colw*0.62     # wide charts full width; square/tall smaller
                im = Image(path, width=w, height=w*ih/iw); im.hAlign = 'CENTER'
                inner.append(im)
                inner.append(Paragraph(esc(cap), capst))
            else:
                cellw = (colw - 8) / 2.0
                cells = []
                for entry in imgs:
                    path, cap = entry[0], entry[1]
                    ir = ImageReader(path); iw, ih = ir.getSize()
                    im = Image(path, width=cellw, height=cellw*ih/iw)
                    cells.append([im, Paragraph(esc(cap), capst)])
                rows = []
                for k in range(0, len(cells), 2):
                    row = cells[k:k+2]
                    while len(row) < 2:
                        row.append('')
                    rows.append(row)
                if rows:
                    gt = Table(rows, colWidths=[cellw+4, cellw+4])
                    gt.setStyle(TableStyle([('TOPPADDING', (0,0), (-1,-1), 3), ('BOTTOMPADDING', (0,0), (-1,-1), 2),
                                            ('LEFTPADDING', (0,0), (-1,-1), 0), ('VALIGN', (0,0), (-1,-1), 'TOP')]))
                    inner.append(gt)
        story.append(KeepTogether(inner))
        story.append(Spacer(1, 6))
    doc.build(story)
    print("WROTE", out, "(two-column, %d sections)" % len(sections))

def build_notes(meta, intro, sections, out):
    S = _st()
    doc = _doc(out, meta)
    story = _title(meta, __import__('build_paper').styles(), "Short Notes &amp; Revision Summary", show_name_line=False)
    if intro:
        story.append(Paragraph(fmt(intro), S['np']))
    for sec in sections:
        block = [Paragraph(esc(sec['heading']), S['nh']), _rule('#777777', 0.6)]
        for p in sec['points']:
            block.append(Paragraph("&bull;&nbsp; %s" % fmt(p), S['np']))
        story.append(KeepTogether(block) if len(block) < 9 else block[0])
        if len(block) >= 9:
            for fl in block[1:]:
                story.append(fl)
    doc.build(story)
    print("WROTE", out, "(%d sections)" % len(sections))
