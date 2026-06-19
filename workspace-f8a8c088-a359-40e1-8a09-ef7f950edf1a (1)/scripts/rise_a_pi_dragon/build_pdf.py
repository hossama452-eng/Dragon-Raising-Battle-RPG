"""
RISE A PI DRAGON — Game Design Document
Main ReportLab renderer / build script.

Generates the body PDF (TOC + 7 parts × 49 chapters), then merges with the
pre-rendered cosmic cover (cover.pdf).
"""
import os
import sys
import hashlib

# Skill imports (font fallback utility)
PDF_SKILL_DIR = "/home/z/my-project/skills/pdf"
_scripts = os.path.join(PDF_SKILL_DIR, "scripts")
if _scripts not in sys.path:
    sys.path.insert(0, _scripts)

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm, cm, inch
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle,
    KeepTogether, Image, Flowable, HRFlowable, ListFlowable, ListItem
)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.pdfgen import canvas as canvas_mod

# Custom page size matching the cover PDF exactly (avoids sub-pixel mismatch in QA)
# Cover renders at 794x1123px = 595.92 x 842.88 pt via Playwright
PAGE_SIZE = (595.92, 842.88)

# ────────────────────────────────────────────────────────────────────
# 1. FONT REGISTRATION
# ────────────────────────────────────────────────────────────────────
FONT_DIR = '/usr/share/fonts'

# Primary serif fonts (English document)
pdfmetrics.registerFont(TTFont('NotoSerifSC', f'{FONT_DIR}/truetype/noto-serif-sc/NotoSerifSC-Regular.ttf'))
pdfmetrics.registerFont(TTFont('NotoSerifSC-Bold', f'{FONT_DIR}/truetype/noto-serif-sc/NotoSerifSC-Bold.ttf'))
pdfmetrics.registerFont(TTFont('SarasaMonoSC', f'{FONT_DIR}/truetype/chinese/SarasaMonoSC-Regular.ttf'))
pdfmetrics.registerFont(TTFont('FreeSerif', f'{FONT_DIR}/truetype/freefont/FreeSerif.ttf'))
pdfmetrics.registerFont(TTFont('FreeSerif-Bold', f'{FONT_DIR}/truetype/freefont/FreeSerifBold.ttf'))
pdfmetrics.registerFont(TTFont('FreeSerif-Italic', f'{FONT_DIR}/truetype/freefont/FreeSerifItalic.ttf'))
pdfmetrics.registerFont(TTFont('FreeSerif-BoldItalic', f'{FONT_DIR}/truetype/freefont/FreeSerifBoldItalic.ttf'))
pdfmetrics.registerFont(TTFont('DejaVuSans', f'{FONT_DIR}/truetype/dejavu/DejaVuSansMono.ttf'))

registerFontFamily('NotoSerifSC', normal='NotoSerifSC', bold='NotoSerifSC-Bold')
registerFontFamily('FreeSerif', normal='FreeSerif', bold='FreeSerif-Bold',
                   italic='FreeSerif-Italic', boldItalic='FreeSerif-BoldItalic')
registerFontFamily('DejaVuSans', normal='DejaVuSans', bold='DejaVuSans')

# Font fallback for any stray non-Latin chars
try:
    from pdf import install_font_fallback
    install_font_fallback()
except Exception:
    pass

# ────────────────────────────────────────────────────────────────────
# 2. PALETTE — Cosmic Dark Mythic AAA (cascade-generated, gold-accented)
# ────────────────────────────────────────────────────────────────────
# Background tiers (cream body, deep cosmic accents)
PAGE_BG       = colors.HexColor('#FAFAF7')   # warm parchment body
SECTION_BG    = colors.HexColor('#F2EFE6')   # subtle warm section bg

CARD_BG       = colors.HexColor('#F5F0E1')   # warm cream card
TABLE_STRIPE  = colors.HexColor('#F8F4EA')   # subtle stripe

HEADER_FILL   = colors.HexColor('#2D1B4E')   # deep cosmic violet (table headers, dividers)
COVER_BLOCK   = colors.HexColor('#1A0B2E')   # darkest cosmic violet (part dividers)

BORDER        = colors.HexColor('#C9B68A')   # warm gold-tan border
ICON          = colors.HexColor('#8B5CF6')   # luminous violet icon

ACCENT        = colors.HexColor('#FBBF24')   # royal gold — primary accent
ACCENT_2      = colors.HexColor('#8B5CF6')   # violet — secondary accent
ACCENT_3      = colors.HexColor('#DC2626')   # ember red — danger/fire

TEXT_PRIMARY  = colors.HexColor('#1A0B2E')   # deep cosmic violet text
TEXT_BODY     = colors.HexColor('#2A2438')   # softer violet-black for body
TEXT_MUTED    = colors.HexColor('#6E5F8A')   # dusty violet-grey for meta

# Table palette
TABLE_HEADER_COLOR = HEADER_FILL
TABLE_HEADER_TEXT  = colors.HexColor('#FBBF24')  # gold text on violet header
TABLE_ROW_EVEN     = colors.white
TABLE_ROW_ODD      = TABLE_STRIPE

# Callout palette
CALLOUT_BG      = colors.HexColor('#F8F4EA')
CALLOUT_BORDER  = ACCENT
EXEC_BG         = colors.HexColor('#2D1B4E')   # dark exec summary card
EXEC_TEXT       = colors.HexColor('#F5F1E8')
EXEC_ACCENT     = ACCENT
CODE_BG         = colors.HexColor('#1A0B2E')
CODE_TEXT       = colors.HexColor('#E3C66F')

# ────────────────────────────────────────────────────────────────────
# 3. STYLES
# ────────────────────────────────────────────────────────────────────
BODY_FONT = 'FreeSerif'
BOLD_FONT = 'FreeSerif-Bold'
ITAL_FONT = 'FreeSerif-Italic'
MONO_FONT = 'DejaVuSans'

STY_PART_KICKER = ParagraphStyle(
    name='PartKicker', fontName=BOLD_FONT, fontSize=9, leading=12,
    textColor=ACCENT, alignment=TA_LEFT, spaceBefore=0, spaceAfter=6,
    letterSpacing=3,
)
STY_PART_TITLE = ParagraphStyle(
    name='PartTitle', fontName=BOLD_FONT, fontSize=28, leading=34,
    textColor=TEXT_PRIMARY, alignment=TA_LEFT, spaceBefore=4, spaceAfter=8,
)
STY_PART_SUBTITLE = ParagraphStyle(
    name='PartSubtitle', fontName=ITAL_FONT, fontSize=13, leading=18,
    textColor=TEXT_MUTED, alignment=TA_LEFT, spaceBefore=0, spaceAfter=14,
)

STY_H1 = ParagraphStyle(
    name='H1', fontName=BOLD_FONT, fontSize=20, leading=26,
    textColor=TEXT_PRIMARY, alignment=TA_LEFT,
    spaceBefore=16, spaceAfter=8, keepWithNext=1,
)
STY_H1_NUM = ParagraphStyle(
    name='H1Num', fontName=BOLD_FONT, fontSize=9, leading=11,
    textColor=ACCENT, alignment=TA_LEFT, spaceBefore=4, spaceAfter=2,
)
STY_H2 = ParagraphStyle(
    name='H2', fontName=BOLD_FONT, fontSize=14, leading=18,
    textColor=HEADER_FILL, alignment=TA_LEFT,
    spaceBefore=12, spaceAfter=6, keepWithNext=1,
)
STY_H3 = ParagraphStyle(
    name='H3', fontName=BOLD_FONT, fontSize=11, leading=15,
    textColor=TEXT_PRIMARY, alignment=TA_LEFT,
    spaceBefore=8, spaceAfter=4, keepWithNext=1,
)

STY_BODY = ParagraphStyle(
    name='Body', fontName=BODY_FONT, fontSize=10.5, leading=16,
    textColor=TEXT_BODY, alignment=TA_JUSTIFY,
    spaceBefore=0, spaceAfter=6, firstLineIndent=0,
)
STY_BODY_LEAD = ParagraphStyle(
    name='BodyLead', fontName=ITAL_FONT, fontSize=11.5, leading=17,
    textColor=TEXT_PRIMARY, alignment=TA_LEFT,
    spaceBefore=0, spaceAfter=8,
)
STY_BULLET = ParagraphStyle(
    name='Bullet', fontName=BODY_FONT, fontSize=10.5, leading=15,
    textColor=TEXT_BODY, alignment=TA_LEFT,
    spaceBefore=0, spaceAfter=3, leftIndent=14, bulletIndent=2,
)
STY_CALLOUT_TITLE = ParagraphStyle(
    name='CalloutTitle', fontName=BOLD_FONT, fontSize=10, leading=14,
    textColor=ACCENT, alignment=TA_LEFT,
    spaceBefore=0, spaceAfter=4,
)
STY_CALLOUT_BODY = ParagraphStyle(
    name='CalloutBody', fontName=BODY_FONT, fontSize=10, leading=15,
    textColor=TEXT_BODY, alignment=TA_LEFT,
    spaceBefore=0, spaceAfter=0,
)
STY_EXEC_KICKER = ParagraphStyle(
    name='ExecKicker', fontName=BOLD_FONT, fontSize=8, leading=10,
    textColor=ACCENT, alignment=TA_LEFT,
    spaceBefore=0, spaceAfter=4,
)
STY_EXEC_TITLE = ParagraphStyle(
    name='ExecTitle', fontName=BOLD_FONT, fontSize=18, leading=22,
    textColor=EXEC_TEXT, alignment=TA_LEFT,
    spaceBefore=0, spaceAfter=8,
)
STY_EXEC_BODY = ParagraphStyle(
    name='ExecBody', fontName=BODY_FONT, fontSize=10, leading=15,
    textColor=EXEC_TEXT, alignment=TA_LEFT,
    spaceBefore=0, spaceAfter=6,
)
STY_EXEC_TAKEAWAY = ParagraphStyle(
    name='ExecTakeaway', fontName=BODY_FONT, fontSize=9.5, leading=14,
    textColor=EXEC_TEXT, alignment=TA_LEFT,
    spaceBefore=0, spaceAfter=2, leftIndent=10, bulletIndent=0,
)
STY_CODE = ParagraphStyle(
    name='Code', fontName=MONO_FONT, fontSize=8.5, leading=11,
    textColor=CODE_TEXT, alignment=TA_LEFT,
    spaceBefore=0, spaceAfter=0, leftIndent=8, rightIndent=8,
)
STY_TABLE_CELL = ParagraphStyle(
    name='TableCell', fontName=BODY_FONT, fontSize=9, leading=12,
    textColor=TEXT_BODY, alignment=TA_LEFT,
)
STY_TABLE_CELL_BOLD = ParagraphStyle(
    name='TableCellBold', fontName=BOLD_FONT, fontSize=9, leading=12,
    textColor=TEXT_PRIMARY, alignment=TA_LEFT,
)
STY_TABLE_HEADER = ParagraphStyle(
    name='TableHeader', fontName=BOLD_FONT, fontSize=9.5, leading=12,
    textColor=TABLE_HEADER_TEXT, alignment=TA_LEFT,
)
STY_CAPTION = ParagraphStyle(
    name='Caption', fontName=ITAL_FONT, fontSize=8.5, leading=11,
    textColor=TEXT_MUTED, alignment=TA_CENTER,
    spaceBefore=2, spaceAfter=8,
)

# TOC styles
STY_TOC_TITLE = ParagraphStyle(
    name='TOCTitle', fontName=BOLD_FONT, fontSize=24, leading=30,
    textColor=TEXT_PRIMARY, alignment=TA_LEFT, spaceBefore=0, spaceAfter=20,
)
STY_TOC_L0 = ParagraphStyle(
    name='TOCL0', fontName=BOLD_FONT, fontSize=11, leading=16,
    textColor=ACCENT, leftIndent=0, spaceBefore=8, spaceAfter=2,
)
STY_TOC_L1 = ParagraphStyle(
    name='TOCL1', fontName=BODY_FONT, fontSize=10, leading=14,
    textColor=TEXT_BODY, leftIndent=20, spaceBefore=0, spaceAfter=0,
)

# ────────────────────────────────────────────────────────────────────
# 4. CUSTOM FLOWABLES
# ────────────────────────────────────────────────────────────────────
class GoldRule(Flowable):
    """A horizontal gold gradient rule with optional thickness."""
    def __init__(self, width, thickness=1.2, color=ACCENT):
        Flowable.__init__(self)
        self.width = width
        self.thickness = thickness
        self.color = color
        self.height = thickness + 4

    def draw(self):
        c = self.canv
        c.setStrokeColor(self.color)
        c.setLineWidth(self.thickness)
        c.line(0, 2, self.width, 2)


class PartDivider(Flowable):
    """Full-width dark violet band used as a part divider page header."""
    def __init__(self, width, height=80, kicker='', title=''):
        Flowable.__init__(self)
        self.width = width
        self.height = height
        self.kicker = kicker
        self.title = title

    def draw(self):
        c = self.canv
        # Dark violet band
        c.setFillColor(COVER_BLOCK)
        c.rect(0, 0, self.width, self.height, fill=1, stroke=0)
        # Gold left bar
        c.setFillColor(ACCENT)
        c.rect(0, 0, 4, self.height, fill=1, stroke=0)
        # Kicker
        c.setFillColor(ACCENT)
        c.setFont(BOLD_FONT, 9)
        c.drawString(20, self.height - 22, self.kicker.upper())
        # Title
        c.setFillColor(colors.HexColor('#F5F1E8'))
        c.setFont(BOLD_FONT, 22)
        c.drawString(20, 22, self.title)


# ────────────────────────────────────────────────────────────────────
# 5. TOC DOCUMENT TEMPLATE
# ────────────────────────────────────────────────────────────────────
class TocDocTemplate(SimpleDocTemplate):
    def afterFlowable(self, flowable):
        if hasattr(flowable, 'bookmark_name'):
            level = getattr(flowable, 'bookmark_level', 0)
            text = getattr(flowable, 'bookmark_text', '')
            key = getattr(flowable, 'bookmark_key', '')
            self.notify('TOCEntry', (level, text, self.page, key))


def make_heading(text, style, level=0):
    """Create a heading paragraph with bookmark for TOC."""
    key = f'h_{hashlib.md5(text.encode()).hexdigest()[:10]}'
    p = Paragraph(f'<a name="{key}"/>{text}', style)
    p.bookmark_name = key
    p.bookmark_level = level
    p.bookmark_text = text
    p.bookmark_key = key
    return p


# ────────────────────────────────────────────────────────────────────
# 6. CONTENT BLOCK RENDERERS
# ────────────────────────────────────────────────────────────────────
CONTENT_WIDTH = PAGE_SIZE[0] - 50*mm  # ~160mm content width

def render_blocks(blocks):
    """Convert a list of content block tuples into ReportLab Flowables."""
    flow = []
    for b in blocks:
        kind = b[0]
        if kind == 'h1':
            _, num, title = b
            flow.append(Spacer(1, 6))
            flow.append(Paragraph(num, STY_H1_NUM))
            flow.append(make_heading(title, STY_H1, level=1))
            flow.append(GoldRule(CONTENT_WIDTH, thickness=1))
            flow.append(Spacer(1, 4))
        elif kind == 'h2':
            _, title = b
            flow.append(make_heading(title, STY_H2, level=2))
        elif kind == 'h3':
            _, title = b
            flow.append(Paragraph(title, STY_H3))
        elif kind == 'p':
            _, text = b
            flow.append(Paragraph(text, STY_BODY))
        elif kind == 'lead':
            _, text = b
            flow.append(Paragraph(text, STY_BODY_LEAD))
        elif kind == 'bullets':
            _, items = b
            lst = []
            for it in items:
                lst.append(ListItem(Paragraph(it, STY_BULLET),
                                    leftIndent=14, value='•'))
            flow.append(ListFlowable(lst, bulletType='bullet',
                                     bulletColor=ACCENT,
                                     leftIndent=14, bulletFontSize=10,
                                     spaceBefore=2, spaceAfter=6))
        elif kind == 'callout':
            _, title, body = b
            flow.append(Spacer(1, 4))
            inner = [
                [Paragraph(title, STY_CALLOUT_TITLE)],
                [Paragraph(body, STY_CALLOUT_BODY)],
            ]
            t = Table(inner, colWidths=[CONTENT_WIDTH - 10])
            t.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), CALLOUT_BG),
                ('LEFTPADDING', (0,0), (-1,-1), 10),
                ('RIGHTPADDING', (0,0), (-1,-1), 10),
                ('TOPPADDING', (0,0), (-1,-1), 6),
                ('BOTTOMPADDING', (0,0), (-1,-1), 6),
                ('LINEBEFORE', (0,0), (0,-1), 2.5, ACCENT),
                ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ]))
            flow.append(KeepTogether(t))
            flow.append(Spacer(1, 6))
        elif kind == 'table':
            _, headers, rows, col_widths_pct = b
            col_widths = [w * CONTENT_WIDTH for w in col_widths_pct]
            # Wrap header cells
            header_cells = [Paragraph(h, STY_TABLE_HEADER) for h in headers]
            # Wrap body cells (each row is list of cell strings or (text, bold) tuples)
            body_rows = []
            for row in rows:
                wrapped = []
                for cell in row:
                    if isinstance(cell, tuple):
                        text, is_bold = cell
                        sty = STY_TABLE_CELL_BOLD if is_bold else STY_TABLE_CELL
                        wrapped.append(Paragraph(text, sty))
                    else:
                        wrapped.append(Paragraph(cell, STY_TABLE_CELL))
                body_rows.append(wrapped)
            data = [header_cells] + body_rows
            t = Table(data, colWidths=col_widths, repeatRows=1)
            t.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,0), TABLE_HEADER_COLOR),
                ('TEXTCOLOR', (0,0), (-1,0), TABLE_HEADER_TEXT),
                ('FONT', (0,0), (-1,0), BOLD_FONT, 9.5),
                ('ALIGN', (0,0), (-1,0), 'LEFT'),
                ('VALIGN', (0,0), (-1,-1), 'TOP'),
                ('LEFTPADDING', (0,0), (-1,-1), 6),
                ('RIGHTPADDING', (0,0), (-1,-1), 6),
                ('TOPPADDING', (0,0), (-1,-1), 5),
                ('BOTTOMPADDING', (0,0), (-1,-1), 5),
                ('ROWBACKGROUNDS', (0,1), (-1,-1), [TABLE_ROW_EVEN, TABLE_ROW_ODD]),
                ('LINEBELOW', (0,0), (-1,0), 0.5, ACCENT),
                ('LINEBELOW', (0,-1), (-1,-1), 0.5, BORDER),
            ]))
            flow.append(KeepTogether(t))
            flow.append(Spacer(1, 8))
        elif kind == 'exec_summary':
            _, part_label, title, summary_text, takeaways = b
            flow.append(Spacer(1, 4))
            kicker_p = Paragraph(part_label.upper(), STY_EXEC_KICKER)
            title_p = Paragraph(title, STY_EXEC_TITLE)
            body_p = Paragraph(summary_text, STY_EXEC_BODY)
            ta_items = []
            for ta in takeaways:
                ta_items.append(ListItem(Paragraph(ta, STY_EXEC_TAKEAWAY),
                                         leftIndent=12, value='◆'))
            ta_list = ListFlowable(ta_items, bulletType='bullet',
                                   bulletColor=ACCENT,
                                   leftIndent=12, bulletFontSize=8,
                                   spaceBefore=4, spaceAfter=2)
            inner = [[kicker_p], [title_p], [body_p], [ta_list]]
            t = Table(inner, colWidths=[CONTENT_WIDTH - 12])
            t.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), EXEC_BG),
                ('LEFTPADDING', (0,0), (-1,-1), 14),
                ('RIGHTPADDING', (0,0), (-1,-1), 14),
                ('TOPPADDING', (0,0), (0,0), 14),
                ('TOPPADDING', (0,1), (-1,-1), 2),
                ('BOTTOMPADDING', (0,-1), (-1,-1), 14),
                ('LINEBEFORE', (0,0), (0,-1), 3, ACCENT),
                ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ]))
            flow.append(KeepTogether(t))
            flow.append(Spacer(1, 12))
        elif kind == 'code':
            _, lang, code = b
            # Use a single-cell table with dark background
            code_lines = code.strip().split('\n')
            code_paras = [Paragraph(line.replace(' ', '&nbsp;').replace('<', '&lt;').replace('>', '&gt;') or '&nbsp;', STY_CODE) for line in code_lines]
            inner = [[p] for p in code_paras]
            t = Table(inner, colWidths=[CONTENT_WIDTH - 16])
            t.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), CODE_BG),
                ('LEFTPADDING', (0,0), (-1,-1), 10),
                ('RIGHTPADDING', (0,0), (-1,-1), 10),
                ('TOPPADDING', (0,0), (-1,0), 8),
                ('BOTTOMPADDING', (0,-1), (-1,-1), 8),
                ('TOPPADDING', (0,1), (-1,-1), 0),
                ('BOTTOMPADDING', (0,0), (-1,-2), 0),
                ('LINEBEFORE', (0,0), (0,-1), 2.5, ACCENT),
                ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ]))
            flow.append(Spacer(1, 4))
            flow.append(KeepTogether(t))
            flow.append(Spacer(1, 8))
        elif kind == 'spacer':
            _, h = b
            flow.append(Spacer(1, h))
        elif kind == 'caption':
            _, text = b
            flow.append(Paragraph(text, STY_CAPTION))
        elif kind == 'pagebreak':
            flow.append(PageBreak())
        elif kind == 'part_divider':
            _, kicker, title = b
            flow.append(Spacer(1, 12))
            flow.append(PartDivider(CONTENT_WIDTH, height=80, kicker=kicker, title=title))
            flow.append(Spacer(1, 14))
    return flow


# ────────────────────────────────────────────────────────────────────
# 7. PAGE TEMPLATE — header / footer / page numbers
# ────────────────────────────────────────────────────────────────────
def page_decorations(canvas, doc):
    canvas.saveState()
    page = canvas.getPageNumber()
    # Top hairline (skip on page 1 = TOC start)
    if page > 1:
        canvas.setStrokeColor(BORDER)
        canvas.setLineWidth(0.5)
        canvas.line(25*mm, PAGE_SIZE[1] - 18*mm, PAGE_SIZE[0] - 25*mm, PAGE_SIZE[1] - 18*mm)
        # Top-left running title
        canvas.setFillColor(TEXT_MUTED)
        canvas.setFont(BODY_FONT, 8)
        canvas.drawString(25*mm, PAGE_SIZE[1] - 14*mm, 'RISE A PI DRAGON  ·  GAME DESIGN DOCUMENT')
        # Top-right part indicator (filled per-page would require state; keep generic)
        canvas.setFont(BOLD_FONT, 8)
        canvas.setFillColor(ACCENT)
        canvas.drawRightString(PAGE_SIZE[0] - 25*mm, PAGE_SIZE[1] - 14*mm, 'v1.0 · 2026')
    # Bottom: page number + footer
    canvas.setFillColor(TEXT_MUTED)
    canvas.setFont(BODY_FONT, 8)
    canvas.drawString(25*mm, 14*mm, 'STUDIO NULL  ·  CONFIDENTIAL')
    # Page number with gold accent — single string to prevent line-wrap issues
    canvas.setFont(BOLD_FONT, 9)
    canvas.setFillColor(ACCENT)
    canvas.drawRightString(PAGE_SIZE[0] - 25*mm, 14*mm, f'PAGE {page:02d}')
    # Bottom hairline
    canvas.setStrokeColor(BORDER)
    canvas.setLineWidth(0.3)
    canvas.line(25*mm, 18*mm, PAGE_SIZE[0] - 25*mm, 18*mm)
    canvas.restoreState()


# ────────────────────────────────────────────────────────────────────
# 8. CONTENT MODULE IMPORTS
# ────────────────────────────────────────────────────────────────────
from content_part1 import PART_1_BLOCKS
from content_part2 import PART_2_BLOCKS
from content_part3 import PART_3_BLOCKS
from content_part4 import PART_4_BLOCKS
from content_part5 import PART_5_BLOCKS
from content_part6 import PART_6_BLOCKS
from content_part7 import PART_7_BLOCKS

ALL_PARTS = [
    ('PART I', 'Vision & Foundations', PART_1_BLOCKS),
    ('PART II', 'Core Gameplay Systems', PART_2_BLOCKS),
    ('PART III', 'Combat, World & Progression', PART_3_BLOCKS),
    ('PART IV', 'Economy & Web3 Architecture', PART_4_BLOCKS),
    ('PART V', 'Technical Implementation', PART_5_BLOCKS),
    ('PART VI', 'UI/UX, Audio & Production Assets', PART_6_BLOCKS),
    ('PART VII', 'Business, Live Ops & Roadmap', PART_7_BLOCKS),
]


# ────────────────────────────────────────────────────────────────────
# 9. BUILD STORY
# ────────────────────────────────────────────────────────────────────
def build_story():
    story = []

    # === TOC ===
    story.append(Paragraph('TABLE OF CONTENTS', STY_TOC_TITLE))
    story.append(GoldRule(CONTENT_WIDTH, thickness=2))
    story.append(Spacer(1, 14))

    toc = TableOfContents()
    toc.levelStyles = [STY_TOC_L0, STY_TOC_L1]
    story.append(toc)
    story.append(PageBreak())

    # === 7 PARTS ===
    for idx, (part_label, part_title, blocks) in enumerate(ALL_PARTS):
        if idx > 0:
            # Light spacer between parts (no forced page break — flows naturally per skill rules)
            story.append(Spacer(1, 18))
            story.append(GoldRule(CONTENT_WIDTH, thickness=0.8))
            story.append(Spacer(1, 18))

        # Part divider
        story.append(PartDivider(CONTENT_WIDTH, height=70, kicker=part_label, title=part_title))
        story.append(Spacer(1, 14))

        # Render all chapter blocks for this part
        story.extend(render_blocks(blocks))

    return story


# ────────────────────────────────────────────────────────────────────
# 10. BUILD & MERGE
# ────────────────────────────────────────────────────────────────────
def build_body_pdf(output_path):
    doc = TocDocTemplate(
        output_path,
        pagesize=PAGE_SIZE,
        leftMargin=25*mm, rightMargin=25*mm,
        topMargin=22*mm, bottomMargin=22*mm,
        title='RISE A PI DRAGON — Game Design Document',
        author='Studio Null',
        subject='AAA Web3 Dragon Raising & Battle RPG — Complete GDD',
        creator='Studio Null GDD Pipeline',
    )
    story = build_story()
    doc.multiBuild(story, onFirstPage=page_decorations, onLaterPages=page_decorations)
    print(f'✅ Body PDF generated: {output_path}')


def merge_with_cover(body_pdf, cover_pdf, final_pdf):
    """Merge cover.pdf + body.pdf into final deliverable."""
    from pypdf import PdfReader, PdfWriter
    writer = PdfWriter()
    # Cover
    cover = PdfReader(cover_pdf)
    for page in cover.pages:
        writer.add_page(page)
    # Body
    body = PdfReader(body_pdf)
    for page in body.pages:
        writer.add_page(page)
    # Metadata
    writer.add_metadata({
        '/Title': 'RISE A PI DRAGON — Game Design Document',
        '/Author': 'Studio Null',
        '/Subject': 'AAA Web3 Dragon Raising & Battle RPG',
        '/Creator': 'Studio Null GDD Pipeline v1.0',
    })
    with open(final_pdf, 'wb') as f:
        writer.write(f)
    print(f'✅ Final merged PDF: {final_pdf}')


if __name__ == '__main__':
    base_dir = os.path.dirname(os.path.abspath(__file__))
    body_pdf = os.path.join(base_dir, 'body.pdf')
    cover_pdf = os.path.join(base_dir, 'cover.pdf')
    final_pdf = '/home/z/my-project/download/RISE_A_PI_DRAGON_GDD.pdf'

    build_body_pdf(body_pdf)
    merge_with_cover(body_pdf, cover_pdf, final_pdf)
    # Report sizes
    import os.path
    print(f'   Cover: {os.path.getsize(cover_pdf)/1024:.1f} KB')
    print(f'   Body:  {os.path.getsize(body_pdf)/1024:.1f} KB')
    print(f'   Final: {os.path.getsize(final_pdf)/1024:.1f} KB')
