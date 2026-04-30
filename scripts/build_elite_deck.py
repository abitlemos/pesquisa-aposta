"""
Elite deck builder — McKinsey/financial-elite aesthetic
applied to the Pesquisa-Aposta Farm dossier.

Design principles (from elite-powerpoint-designer skill):
- One main idea per slide; titles summarize the takeaway (McKinsey narrative)
- Generous whitespace; absolute positioning instead of placeholder layouts
- Restrained palette: black, near-black, charcoal, single accent
- Typography hierarchy capped at 4 sizes; max 2 font families
- Big number for the gap; main-point slide for closing line
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from copy import deepcopy

TEMPLATE = "template-azzas.pptx"
OUTPUT = "Pesquisa-Aposta_Farm_Deck.pptx"

# ---------------------------------------------------------------------------
# Design system — financial-elite, adapted to Azzas template (Arial, restrained)
# ---------------------------------------------------------------------------
INK = RGBColor(0x11, 0x14, 0x18)       # near-black, body
INK_SOFT = RGBColor(0x4A, 0x4F, 0x57)  # secondary
RULE = RGBColor(0xC8, 0xCC, 0xD2)      # hairline rule
BG = RGBColor(0xFF, 0xFF, 0xFF)
ACCENT = RGBColor(0xC9, 0xA2, 0x4B)    # restrained gold (financial-elite)
ACCENT_DARK = RGBColor(0x8C, 0x6F, 0x2E)
GREY_BG = RGBColor(0xF5, 0xF3, 0xEF)   # warm off-white for big-number slides

FONT = "Arial"
FONT_BOLD = "Arial"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
M_LEFT = Inches(0.7)
M_RIGHT = Inches(0.7)
M_TOP = Inches(0.55)
CONTENT_W = SLIDE_W - M_LEFT - M_RIGHT


# ---------------------------------------------------------------------------
# Primitive helpers
# ---------------------------------------------------------------------------
def strip_existing_slides(prs):
    sldIdLst = prs.slides._sldIdLst
    rId_attr = qn("r:id")
    for sldId in list(sldIdLst):
        rId = sldId.get(rId_attr)
        prs.part.drop_rel(rId)
        sldIdLst.remove(sldId)


def get_blank_layout(prs):
    for layout in prs.slide_layouts:
        if layout.name in ("1_Blank", "Blank"):
            return layout
    return prs.slide_layouts[-1]


def add_blank_slide(prs):
    slide = prs.slides.add_slide(get_blank_layout(prs))
    # Remove any inherited placeholders so we control the canvas
    for ph in list(slide.placeholders):
        sp = ph._element
        sp.getparent().remove(sp)
    return slide


def add_text(slide, left, top, width, height, text, *, font=FONT,
             size=14, bold=False, color=INK, align="left",
             anchor="top", line_spacing=1.2, letter_spacing=0):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    tf.word_wrap = True
    if anchor == "middle":
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    elif anchor == "bottom":
        tf.vertical_anchor = MSO_ANCHOR.BOTTOM

    lines = text.split("\n") if isinstance(text, str) else list(text)
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.line_spacing = line_spacing
        if align == "center":
            p.alignment = PP_ALIGN.CENTER
        elif align == "right":
            p.alignment = PP_ALIGN.RIGHT
        else:
            p.alignment = PP_ALIGN.LEFT
        for run in p.runs:
            run.font.name = font
            run.font.size = Pt(size)
            run.font.bold = bold
            run.font.color.rgb = color
            if letter_spacing:
                # python-pptx doesn't expose tracking, set via XML
                rPr = run._r.get_or_add_rPr()
                rPr.set("spc", str(letter_spacing))
    return tb


def add_rule(slide, left, top, width, *, color=RULE, weight=0.75):
    line = slide.shapes.add_connector(1, left, top, left + width, top)
    line.line.color.rgb = color
    line.line.width = Pt(weight)
    return line


def add_filled_rect(slide, left, top, width, height, *, fill=GREY_BG, line=None):
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line
        shp.line.width = Pt(0.5)
    shp.shadow.inherit = False
    return shp


def add_chrome(slide, idx, total, *, eyebrow="PESQUISA-APOSTA · FARM",
               page_label=None):
    """Top eyebrow + bottom rule + page number. Skip if idx is None (cover)."""
    if eyebrow:
        add_text(
            slide, M_LEFT, Inches(0.32), CONTENT_W, Inches(0.22),
            eyebrow, size=9, color=INK_SOFT, bold=True, letter_spacing=200,
        )
    # bottom rule
    add_rule(slide, M_LEFT, Inches(7.05), CONTENT_W, color=RULE)
    if page_label is None:
        page_label = f"{idx:02d} / {total:02d}"
    add_text(
        slide, M_LEFT, Inches(7.12), CONTENT_W / 2, Inches(0.25),
        "Síntese executiva — abril 2026",
        size=9, color=INK_SOFT,
    )
    add_text(
        slide, M_LEFT + CONTENT_W / 2, Inches(7.12), CONTENT_W / 2, Inches(0.25),
        page_label, size=9, color=INK_SOFT, align="right",
    )


def add_eyebrow_label(slide, top, label):
    add_text(
        slide, M_LEFT, top, CONTENT_W, Inches(0.22),
        label, size=9, color=ACCENT_DARK, bold=True, letter_spacing=240,
    )


# ---------------------------------------------------------------------------
# Slide constructors
# ---------------------------------------------------------------------------
def slide_cover(prs):
    slide = add_blank_slide(prs)
    # Left rail accent
    add_filled_rect(slide, 0, 0, Inches(0.18), SLIDE_H, fill=ACCENT)
    # Eyebrow
    add_text(
        slide, M_LEFT + Inches(0.1), Inches(0.9), CONTENT_W, Inches(0.3),
        "DOSSIÊ DE PESQUISA · ABRIL 2026",
        size=11, color=INK_SOFT, bold=True, letter_spacing=300,
    )
    # Title block
    add_text(
        slide, M_LEFT + Inches(0.1), Inches(1.7), CONTENT_W - Inches(0.1), Inches(2.6),
        "Pesquisa-Aposta",
        size=72, color=INK, bold=True, line_spacing=1.05,
    )
    add_text(
        slide, M_LEFT + Inches(0.1), Inches(2.85), CONTENT_W - Inches(0.1), Inches(2.0),
        "IA aplicada ao buying de moda DTC premium",
        size=34, color=INK_SOFT, line_spacing=1.15,
    )
    add_rule(
        slide, M_LEFT + Inches(0.1), Inches(4.25),
        Inches(2.0), color=ACCENT, weight=2.0,
    )
    add_text(
        slide, M_LEFT + Inches(0.1), Inches(4.45), CONTENT_W - Inches(0.1), Inches(1.0),
        "Síntese de seis frentes de pesquisa\ne plano de implementação em quatro fases",
        size=20, color=INK, line_spacing=1.35,
    )
    # Footer
    add_text(
        slide, M_LEFT + Inches(0.1), Inches(7.0), CONTENT_W, Inches(0.3),
        "Síntese executiva  ·  v1.0", size=10, color=INK_SOFT,
    )
    return slide


def title_block(slide, title, deck_subtitle=None):
    """Standard McKinsey-style narrative title (action sentence)."""
    add_text(
        slide, M_LEFT, Inches(0.85), CONTENT_W, Inches(1.4),
        title, size=28, color=INK, bold=True, line_spacing=1.18,
    )
    add_rule(slide, M_LEFT, Inches(2.2), Inches(1.5), color=ACCENT, weight=2.0)
    if deck_subtitle:
        add_text(
            slide, M_LEFT, Inches(2.35), CONTENT_W, Inches(0.4),
            deck_subtitle, size=14, color=INK_SOFT,
        )


def slide_executive_summary(prs, idx, total):
    slide = add_blank_slide(prs)
    add_chrome(slide, idx, total)
    title_block(
        slide,
        "Buying em DTC premium é cold start absoluto com canibalização cross-SKU "
        "— e três corpos de literatura tratam o problema separadamente.",
    )
    # Three-column takeaway
    col_w = (CONTENT_W - Inches(0.6)) / 3
    top = Inches(2.95)
    items = [
        ("01",
         "Diagnóstico",
         "Nenhum paper público integra OR de canibalização, ML multimodal e CRM em um único sistema."),
        ("02",
         "Arquitetura",
         "Componentes individualmente validados em literatura peer-reviewed; integração end-to-end é inédita."),
        ("03",
         "Posição",
         "Farm reúne dataset raro (700 prints/ano, BR + EUA, CRM, sell-through) — concorrente é o erro atual de buying."),
    ]
    for i, (num, head, body) in enumerate(items):
        x = M_LEFT + i * (col_w + Inches(0.3))
        add_text(slide, x, top, col_w, Inches(0.4),
                 num, size=12, color=ACCENT_DARK, bold=True, letter_spacing=200)
        add_text(slide, x, top + Inches(0.45), col_w, Inches(0.5),
                 head, size=20, color=INK, bold=True)
        add_text(slide, x, top + Inches(1.05), col_w, Inches(2.6),
                 body, size=14, color=INK, line_spacing=1.4)
    return slide


def slide_section_divider(prs, idx, total, eyebrow, title):
    slide = add_blank_slide(prs)
    # Soft warm panel
    add_filled_rect(slide, 0, 0, SLIDE_W, SLIDE_H, fill=GREY_BG)
    add_filled_rect(slide, 0, 0, Inches(0.18), SLIDE_H, fill=ACCENT)
    add_chrome(slide, idx, total)
    add_text(
        slide, M_LEFT + Inches(0.1), Inches(2.5), CONTENT_W, Inches(0.4),
        eyebrow, size=11, color=ACCENT_DARK, bold=True, letter_spacing=300,
    )
    add_text(
        slide, M_LEFT + Inches(0.1), Inches(3.0), CONTENT_W, Inches(2.5),
        title, size=44, color=INK, bold=True, line_spacing=1.1,
    )
    return slide


def slide_three_corpus(prs, idx, total):
    slide = add_blank_slide(prs)
    add_chrome(slide, idx, total)
    title_block(
        slide,
        "O problema é tratado por três corpos de literatura que não conversam — "
        "cada um cobre uma face e ignora as outras duas.",
    )
    # Table-style three columns
    col_w = (CONTENT_W - Inches(0.6)) / 3
    top = Inches(3.05)
    items = [
        ("OR / Choice models",
         "Frente 1",
         "Trata canibalização e substituição assimétrica.",
         "Ignora sinal visual pré-launch."),
        ("ML/DL multimodal",
         "Frentes 1 e 3",
         "Estima por similaridade visual + atributo + tendência.",
         "Assume SKUs como independentes."),
        ("CRM / customer analytics",
         "Frentes 4 e 5",
         "Segmenta demanda por cohort de cliente.",
         "Não desce a SKU individual."),
    ]
    for i, (head, source, treats, ignores) in enumerate(items):
        x = M_LEFT + i * (col_w + Inches(0.3))
        # column accent rule
        add_rule(slide, x, top, col_w, color=ACCENT, weight=1.5)
        add_text(slide, x, top + Inches(0.15), col_w, Inches(0.4),
                 head, size=18, color=INK, bold=True)
        add_text(slide, x, top + Inches(0.7), col_w, Inches(0.3),
                 source, size=10, color=INK_SOFT, letter_spacing=200, bold=True)
        add_text(slide, x, top + Inches(1.15), col_w, Inches(0.3),
                 "TRATA BEM", size=9, color=ACCENT_DARK, bold=True, letter_spacing=200)
        add_text(slide, x, top + Inches(1.4), col_w, Inches(1.0),
                 treats, size=14, color=INK, line_spacing=1.4)
        add_text(slide, x, top + Inches(2.5), col_w, Inches(0.3),
                 "IGNORA", size=9, color=INK_SOFT, bold=True, letter_spacing=200)
        add_text(slide, x, top + Inches(2.75), col_w, Inches(1.0),
                 ignores, size=14, color=INK_SOFT, line_spacing=1.4)
    return slide


def slide_big_zero(prs, idx, total):
    slide = add_blank_slide(prs)
    add_filled_rect(slide, 0, 0, SLIDE_W, SLIDE_H, fill=GREY_BG)
    add_chrome(slide, idx, total)
    add_eyebrow_label(slide, Inches(0.85), "O TAMANHO DO GAP")
    # Big number
    add_text(
        slide, M_LEFT, Inches(1.5), CONTENT_W, Inches(4.5),
        "0", size=360, color=INK, bold=True,
        align="center", anchor="middle", line_spacing=1.0,
    )
    add_rule(slide, M_LEFT + CONTENT_W / 2 - Inches(1.0),
             Inches(5.6), Inches(2.0), color=ACCENT, weight=2.0)
    add_text(
        slide, M_LEFT, Inches(5.8), CONTENT_W, Inches(1.0),
        "papers públicos integram OR de canibalização, ML multimodal e CRM\n"
        "em um único sistema de buying para moda DTC premium.",
        size=18, color=INK, align="center", line_spacing=1.5,
    )
    return slide


def slide_two_column_insight(prs, idx, total, title, left_block, right_block):
    """Generic 2-column insight slide.
    left_block, right_block: dict with keys: label, head, body (list of bullets)
    """
    slide = add_blank_slide(prs)
    add_chrome(slide, idx, total)
    title_block(slide, title)
    col_w = (CONTENT_W - Inches(0.5)) / 2
    top = Inches(3.0)
    for i, blk in enumerate([left_block, right_block]):
        x = M_LEFT + i * (col_w + Inches(0.5))
        add_text(slide, x, top, col_w, Inches(0.3),
                 blk["label"], size=10, color=ACCENT_DARK, bold=True, letter_spacing=240)
        add_text(slide, x, top + Inches(0.4), col_w, Inches(0.7),
                 blk["head"], size=18, color=INK, bold=True, line_spacing=1.25)
        # Bullets
        bullet_top = top + Inches(1.4)
        for j, b in enumerate(blk["body"]):
            y = bullet_top + Inches(j * 0.65)
            # bullet dot
            dot = slide.shapes.add_shape(
                MSO_SHAPE.OVAL, x, y + Inches(0.13), Inches(0.08), Inches(0.08))
            dot.fill.solid(); dot.fill.fore_color.rgb = ACCENT
            dot.line.fill.background()
            add_text(slide, x + Inches(0.2), y, col_w - Inches(0.2), Inches(0.6),
                     b, size=13, color=INK, line_spacing=1.4)
    return slide


def slide_evidence_metrics(prs, idx, total):
    slide = add_blank_slide(prs)
    add_chrome(slide, idx, total)
    title_block(
        slide,
        "Sinal visual é necessário, mas não suficiente — fine-tune fashion-específico "
        "e Google Trends formam o backbone defensável.",
    )
    # 3 metric cards
    card_w = (CONTENT_W - Inches(0.6)) / 3
    top = Inches(3.0)
    metrics = [
        ("+8 p.p.", "F1 zero-shot",
         "FashionCLIP 2.0 (Nature 2022) vs. CLIP genérico — backbone do cold start por similaridade."),
        ("−1,5 p.p.", "WAPE pré-launch",
         "GTM-Transformer com Google Trends 52 sem.; −17% no erro de inventário inicial (US$ 12 M)."),
        ("−28%", "erro vs. ARIMA",
         "DNNAR (Frente 4) confirma o sinal de Google Trends por método independente."),
    ]
    for i, (num, label, body) in enumerate(metrics):
        x = M_LEFT + i * (card_w + Inches(0.3))
        add_filled_rect(slide, x, top, card_w, Inches(3.5),
                        fill=GREY_BG)
        add_text(slide, x + Inches(0.3), top + Inches(0.35), card_w - Inches(0.6),
                 Inches(1.2), num, size=44, color=INK, bold=True, line_spacing=1.0)
        add_text(slide, x + Inches(0.3), top + Inches(1.55), card_w - Inches(0.6),
                 Inches(0.4), label, size=12, color=ACCENT_DARK, bold=True, letter_spacing=200)
        add_rule(slide, x + Inches(0.3), top + Inches(2.05),
                 card_w - Inches(0.6), color=RULE)
        add_text(slide, x + Inches(0.3), top + Inches(2.2), card_w - Inches(0.6),
                 Inches(1.2), body, size=12, color=INK, line_spacing=1.45)
    add_text(
        slide, M_LEFT, Inches(6.6), CONTENT_W, Inches(0.4),
        "Implicação: fine-tune de FashionCLIP sobre catálogo Farm é pré-requisito; "
        "CLIP cru não captura o que distingue prints autorais.",
        size=12, color=INK_SOFT,
    )
    return slide


def slide_cannibalization(prs, idx, total):
    return slide_two_column_insight(
        prs, idx, total,
        "Canibalização é o buraco negro do ML — todo modelo público trata SKUs "
        "como independentes; só o OR resolve, mas sem sinal visual.",
        {
            "label": "ML / DL MULTIMODAL",
            "head": "Tratam SKUs como independentes",
            "body": [
                "GTM-Transformer, Zalando Transformer, ASEN, DAtRNet, FashionCLIP",
                "Zalando documenta a limitação em case com 1,6 M artigos",
                "Único ML com substitute edges é Amazon GNN (+25% cold-start) — vendor-only, sem peer review",
            ],
        },
        {
            "label": "OPERATIONS RESEARCH",
            "head": "Resolvem canibalização — sem sinal visual",
            "body": [
                "Locational Choice Model (Fisher & Vaidyanathan, Mgmt Sci 2014)",
                "Nested Logit + LP (Gallego & Topaloglu, Mgmt Sci 2014)",
                "DAC — agrupamento por coeficientes de demanda (Cohen et al., OR 2022)",
            ],
        },
    )


def slide_customer_signal(prs, idx, total):
    slide = add_blank_slide(prs)
    add_chrome(slide, idx, total)
    title_block(
        slide,
        "O CRM da Farm já carrega sinais acionáveis antes de qualquer venda — "
        "mas a literatura não conecta CRM a profundidade por SKU.",
    )
    # Left — what we have
    col_w = (CONTENT_W - Inches(0.5)) / 2
    top = Inches(3.0)
    add_text(slide, M_LEFT, top, col_w, Inches(0.3),
             "DISPONÍVEL DENTRO DE CASA", size=10, color=ACCENT_DARK,
             bold=True, letter_spacing=240)
    add_text(slide, M_LEFT, top + Inches(0.4), col_w, Inches(0.6),
             "Quatro sinais pré-venda já registrados", size=18, color=INK, bold=True)
    bullets = [
        "RFM + Markov chain → projeção de receita por cohort 6 / 12 meses (DiVA Halmstad, 5,77 M transações)",
        "Fashion innovativeness inferível de comportamento (compra na 1ª semana, share trend vs. básico)",
        "Google Trends BR + EUA por categoria e cor — comparação inédita entre os dois mercados",
        "Wishlists e favoritos pré-launch — sinal direto de demanda específica",
    ]
    for i, b in enumerate(bullets):
        y = top + Inches(1.3 + i * 0.75)
        dot = slide.shapes.add_shape(
            MSO_SHAPE.OVAL, M_LEFT, y + Inches(0.13), Inches(0.08), Inches(0.08))
        dot.fill.solid(); dot.fill.fore_color.rgb = ACCENT
        dot.line.fill.background()
        add_text(slide, M_LEFT + Inches(0.2), y, col_w - Inches(0.2), Inches(0.7),
                 b, size=13, color=INK, line_spacing=1.4)
    # Right — the gap
    rx = M_LEFT + col_w + Inches(0.5)
    add_filled_rect(slide, rx, top, col_w, Inches(3.6), fill=GREY_BG)
    add_text(slide, rx + Inches(0.3), top + Inches(0.3), col_w - Inches(0.6),
             Inches(0.3), "GAP DA LITERATURA", size=10, color=ACCENT_DARK,
             bold=True, letter_spacing=240)
    add_text(slide, rx + Inches(0.3), top + Inches(0.7), col_w - Inches(0.6),
             Inches(2.5),
             "Nenhum paper conecta segmentação CRM a profundidade de buying por SKU.",
             size=22, color=INK, bold=True, line_spacing=1.25)
    add_text(slide, rx + Inches(0.3), top + Inches(2.6), col_w - Inches(0.6),
             Inches(1.0),
             "Revisão sistemática 2026 da JTAER confirma: o CRM prediz tamanho de cohort, "
             "não quanto desse cohort comprará qual vestido específico.",
             size=12, color=INK_SOFT, line_spacing=1.5)
    return slide


def slide_llm_persona(prs, idx, total):
    return slide_two_column_insight(
        prs, idx, total,
        "Personas LLM apagam exatamente o cliente que importa para a Farm — "
        "úteis para triagem, perigosas para previsão.",
        {
            "label": "EVIDÊNCIA POSITIVA",
            "head": "Funcionam para distribuição populacional",
            "body": [
                "SSR (Maier et al.): KS = 0,88 vs. distribuições humanas, com persona derivada de CRM real",
                "Calibragem em nível populacional, não individual",
                "Uso seguro: triagem de volume e direção qualitativa",
            ],
        },
        {
            "label": "RISCO ESTRUTURAL",
            "head": "Das Man apaga early adopters",
            "body": [
                "Li et al.: LLMs convergem para o ‘cliente médio’",
                "Esses são exatamente os fashion innovators de maior CLV (Morisada, β > 0)",
                "PAARS: magnitude de A/B em LLM pode ser 10–30× inflada — nunca usar para predição numérica",
            ],
        },
    )


def slide_pipeline(prs, idx, total):
    slide = add_blank_slide(prs)
    add_chrome(slide, idx, total)
    title_block(
        slide,
        "Pipeline alvo combina seis blocos com literatura peer-reviewed — "
        "a integração end-to-end é o que ninguém publicou.",
    )
    # Build a horizontal flow of 4 stages with branches
    stage_labels = [
        ("Representação",
         "Fine-tune FashionCLIP\nsobre catálogo Farm",
         "Embedding 512-d\nfarm-específico"),
        ("Sinal pré-launch",
         "Google Trends BR + EUA\nSSA + NNAR (DNNAR)",
         "Demanda estimada\npor SKU (cold start)"),
        ("Cliente + canibalização",
         "RFM + Markov no CRM\nLocational Choice / DAC",
         "Cross-elasticidade\nintra-grupo visual"),
        ("Decisão",
         "Otimizador LP\nde profundidade",
         "Validação:\nsell-through 30 / 60 d"),
    ]
    n = len(stage_labels)
    gap = Inches(0.2)
    box_w = (CONTENT_W - gap * (n - 1)) / n
    top = Inches(3.0)
    box_h = Inches(3.4)
    for i, (label, inputs, outputs) in enumerate(stage_labels):
        x = M_LEFT + i * (box_w + gap)
        add_filled_rect(slide, x, top, box_w, box_h, fill=GREY_BG)
        # stage number
        add_text(slide, x + Inches(0.2), top + Inches(0.2), box_w - Inches(0.4),
                 Inches(0.3), f"FASE {i+1}", size=9, color=ACCENT_DARK,
                 bold=True, letter_spacing=200)
        add_text(slide, x + Inches(0.2), top + Inches(0.55), box_w - Inches(0.4),
                 Inches(0.5), label, size=15, color=INK, bold=True, line_spacing=1.2)
        add_rule(slide, x + Inches(0.2), top + Inches(1.15),
                 box_w - Inches(0.4), color=ACCENT, weight=1.0)
        add_text(slide, x + Inches(0.2), top + Inches(1.3), box_w - Inches(0.4),
                 Inches(0.95), inputs, size=11, color=INK, line_spacing=1.4)
        add_text(slide, x + Inches(0.2), top + Inches(2.45), box_w - Inches(0.4),
                 Inches(0.3), "ENTREGA", size=8, color=INK_SOFT,
                 bold=True, letter_spacing=200)
        add_text(slide, x + Inches(0.2), top + Inches(2.7), box_w - Inches(0.4),
                 Inches(0.7), outputs, size=11, color=INK, bold=True, line_spacing=1.35)
    add_text(
        slide, M_LEFT, Inches(6.6), CONTENT_W, Inches(0.4),
        "Cada bloco tem evidência peer-reviewed. A novidade é a costura.",
        size=12, color=INK_SOFT, align="center",
    )
    return slide


def slide_roadmap(prs, idx, total):
    slide = add_blank_slide(prs)
    add_chrome(slide, idx, total)
    title_block(
        slide,
        "Quatro fases entregam valor incremental — cada uma com critério de saída "
        "antes da próxima.",
    )
    top = Inches(3.0)
    row_h = Inches(0.78)
    rows = [
        ("Fase 0", "Dados e representação",
         "Audit do arquivo + fine-tune FashionCLIP + audit CRM",
         "Embedding 512-d e RFV calculável para 100% da base ativa"),
        ("Fase 1", "Sinal pré-launch",
         "DNNAR para Google Trends + GTM-T minimal",
         "Redução mensurável de erro vs. baseline em 1 drop completo"),
        ("Fase 2", "Cliente e canibalização",
         "RFM + Markov + agrupamento DAC-style em coleções passadas",
         "Cross-elasticidade quantificada para top 10 grupos visuais"),
        ("Fase 3", "Integração e otimizador",
         "Locational Choice + LP de profundidade por SKU",
         "Comparação cega vs. comprador, validada por sell-through 60 d"),
        ("Fase 4", "Validação e pioneirismo",
         "LLM persona vs. sell-through, visual complexity, cross-cultural BR/EUA",
         "1 paper submetido por sub-projeto até 12 meses após Fase 3"),
    ]
    # Header
    add_text(slide, M_LEFT, top, Inches(1.0), Inches(0.3),
             "FASE", size=9, color=INK_SOFT, bold=True, letter_spacing=240)
    add_text(slide, M_LEFT + Inches(1.0), top, Inches(2.6), Inches(0.3),
             "FOCO", size=9, color=INK_SOFT, bold=True, letter_spacing=240)
    add_text(slide, M_LEFT + Inches(3.6), top, Inches(4.4), Inches(0.3),
             "ENTREGÁVEIS", size=9, color=INK_SOFT, bold=True, letter_spacing=240)
    add_text(slide, M_LEFT + Inches(8.0), top, CONTENT_W - Inches(8.0), Inches(0.3),
             "CRITÉRIO DE SAÍDA", size=9, color=INK_SOFT, bold=True, letter_spacing=240)
    add_rule(slide, M_LEFT, top + Inches(0.32), CONTENT_W, color=RULE)

    for i, (phase, focus, deliv, exit_crit) in enumerate(rows):
        y = top + Inches(0.45) + i * row_h
        add_text(slide, M_LEFT, y, Inches(1.0), Inches(0.4),
                 phase, size=14, color=ACCENT_DARK, bold=True)
        add_text(slide, M_LEFT + Inches(1.0), y, Inches(2.6), Inches(0.6),
                 focus, size=13, color=INK, bold=True, line_spacing=1.3)
        add_text(slide, M_LEFT + Inches(3.6), y, Inches(4.4), Inches(0.7),
                 deliv, size=11, color=INK, line_spacing=1.4)
        add_text(slide, M_LEFT + Inches(8.0), y, CONTENT_W - Inches(8.0), Inches(0.7),
                 exit_crit, size=11, color=INK_SOFT, line_spacing=1.4)
        add_rule(slide, M_LEFT, y + Inches(0.7), CONTENT_W, color=RULE, weight=0.5)
    return slide


def slide_dataset(prs, idx, total):
    slide = add_blank_slide(prs)
    add_filled_rect(slide, 0, 0, SLIDE_W, SLIDE_H, fill=GREY_BG)
    add_chrome(slide, idx, total)
    add_eyebrow_label(slide, Inches(0.85), "POSIÇÃO DA FARM")
    add_text(
        slide, M_LEFT, Inches(1.3), CONTENT_W, Inches(2.0),
        "Nenhum dataset público combina os quatro elementos\nque a Farm já tem em casa.",
        size=32, color=INK, bold=True, line_spacing=1.2,
    )
    # Four pillars
    col_w = (CONTENT_W - Inches(0.9)) / 4
    top = Inches(4.4)
    pillars = [
        ("700", "prints autorais por ano"),
        ("BR + EUA", "DTC simultâneo nos dois mercados"),
        ("CRM", "histórico de compra por cohort"),
        ("Sell-through", "por drop sazonal"),
    ]
    for i, (k, v) in enumerate(pillars):
        x = M_LEFT + i * (col_w + Inches(0.3))
        add_rule(slide, x, top, col_w, color=ACCENT, weight=2.0)
        add_text(slide, x, top + Inches(0.18), col_w, Inches(0.9),
                 k, size=28, color=INK, bold=True, line_spacing=1.1)
        add_text(slide, x, top + Inches(1.15), col_w, Inches(1.2),
                 v, size=14, color=INK_SOFT, line_spacing=1.4)
    return slide


def slide_publishable(prs, idx, total):
    slide = add_blank_slide(prs)
    add_chrome(slide, idx, total)
    title_block(
        slide,
        "Cinco gaps publicáveis saem como subproduto de resolver o problema interno.",
    )
    top = Inches(3.0)
    row_h = Inches(0.7)
    rows = [
        ("01", "Cold start + canibalização em modelo único",
         "Toda a literatura força escolha entre um e outro."),
        ("02", "CRM segmentation → SKU-level buying depth",
         "Confirmado por revisão sistemática 2026 da JTAER."),
        ("03", "LLM personas para early adopters de moda",
         "High-CLV = fashion innovators = menos representados; estrutural, não escala."),
        ("04", "Print visual → sell-through causal",
         "Nenhum paper quantifica complexidade visual de estampa vs. demanda."),
        ("05", "Benchmark público de DTC premium sazonal com ML",
         "Espaço vazio — Aritzia, Stitch Fix, Zalando não cobrem o caso Farm."),
    ]
    for i, (num, head, body) in enumerate(rows):
        y = top + i * row_h
        add_text(slide, M_LEFT, y, Inches(0.7), Inches(0.6),
                 num, size=18, color=ACCENT_DARK, bold=True)
        add_text(slide, M_LEFT + Inches(0.7), y, Inches(5.5), Inches(0.6),
                 head, size=14, color=INK, bold=True, line_spacing=1.3)
        add_text(slide, M_LEFT + Inches(6.3), y, CONTENT_W - Inches(6.3),
                 Inches(0.6), body, size=12, color=INK_SOFT, line_spacing=1.45)
        add_rule(slide, M_LEFT, y + Inches(0.62), CONTENT_W, color=RULE, weight=0.5)
    return slide


def slide_main_point(prs, idx, total):
    slide = add_blank_slide(prs)
    add_filled_rect(slide, 0, 0, SLIDE_W, SLIDE_H, fill=INK)
    add_filled_rect(slide, 0, 0, Inches(0.18), SLIDE_H, fill=ACCENT)
    # Eyebrow on dark
    add_text(
        slide, M_LEFT + Inches(0.1), Inches(2.1), CONTENT_W, Inches(0.4),
        "FECHAMENTO", size=11, color=ACCENT, bold=True, letter_spacing=300,
    )
    add_text(
        slide, M_LEFT + Inches(0.1), Inches(2.7), CONTENT_W - Inches(0.1), Inches(3.5),
        "Farm não tem benchmark externo.\nO concorrente é o erro atual de buying.\nO caminho técnico está mapeado.",
        size=44, color=BG, bold=True, line_spacing=1.2,
    )
    add_rule(slide, M_LEFT + Inches(0.1), Inches(6.0),
             Inches(2.0), color=ACCENT, weight=2.0)
    add_text(
        slide, M_LEFT + Inches(0.1), Inches(7.05), CONTENT_W, Inches(0.3),
        f"{idx:02d} / {total:02d}", size=10, color=ACCENT, align="right",
    )
    return slide


def slide_next_steps(prs, idx, total):
    slide = add_blank_slide(prs)
    add_chrome(slide, idx, total)
    title_block(
        slide,
        "Três decisões para sair desta sala.",
    )
    top = Inches(3.0)
    items = [
        ("Escopo do MVP",
         "Aprovar Fase 0 + Fase 1 — entregam valor em ~1 ciclo de coleção."),
        ("Baselines",
         "Acordar erro de buying por comprador, markdown rate e sell-through por categoria como métricas de comparação."),
        ("Ownership",
         "Definir quem audita arquivo de prints e CRM — gargalo número um."),
    ]
    col_w = (CONTENT_W - Inches(0.6)) / 3
    for i, (head, body) in enumerate(items):
        x = M_LEFT + i * (col_w + Inches(0.3))
        add_text(slide, x, top, Inches(0.6), Inches(0.5),
                 f"{i+1:02d}", size=36, color=ACCENT_DARK, bold=True, line_spacing=1.0)
        add_text(slide, x, top + Inches(0.85), col_w, Inches(0.6),
                 head, size=20, color=INK, bold=True)
        add_rule(slide, x, top + Inches(1.5), Inches(1.0), color=ACCENT, weight=1.5)
        add_text(slide, x, top + Inches(1.7), col_w, Inches(2.5),
                 body, size=14, color=INK, line_spacing=1.5)
    add_text(
        slide, M_LEFT, Inches(6.4), CONTENT_W, Inches(0.5),
        "Detalhe técnico em sintese/sintese_cruzada.md  ·  sintese/frente1.md … frente6.md",
        size=11, color=INK_SOFT,
    )
    return slide


# ---------------------------------------------------------------------------
# Build
# ---------------------------------------------------------------------------
def main():
    prs = Presentation(TEMPLATE)
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    strip_existing_slides(prs)

    builders = [
        slide_cover,
        slide_executive_summary,
        lambda p, i, t: slide_section_divider(
            p, i, t, "PARTE I", "Diagnóstico"),
        slide_three_corpus,
        slide_big_zero,
        slide_evidence_metrics,
        slide_cannibalization,
        slide_customer_signal,
        slide_llm_persona,
        lambda p, i, t: slide_section_divider(
            p, i, t, "PARTE II", "Arquitetura proposta"),
        slide_pipeline,
        slide_roadmap,
        lambda p, i, t: slide_section_divider(
            p, i, t, "PARTE III", "Posição estratégica"),
        slide_dataset,
        slide_publishable,
        slide_main_point,
        slide_next_steps,
    ]
    total = len(builders)
    for idx, builder in enumerate(builders, start=1):
        # Cover gets idx 1 but we don't show chrome; pass idx anyway
        if builder is slide_cover:
            builder(prs)
        else:
            builder(prs, idx, total)

    prs.save(OUTPUT)
    print(f"Saved {OUTPUT} with {len(prs.slides)} slides")


if __name__ == "__main__":
    main()
