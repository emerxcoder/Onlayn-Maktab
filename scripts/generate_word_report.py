#!/usr/bin/env python3
"""
Online Maktab loyihasi bo‘yicha to‘liq, rasmiy va chiroyli bezatilgan
Word hisobotini (Online_Maktab_Hisobot.docx) yaratish skripti.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from backend.database import db_cursor

SCREENSHOT_DIR = BASE_DIR / "docs" / "screenshots"
OUTPUT_DOCX = BASE_DIR / "Online_Maktab_Hisobot.docx"

COLOR_PRIMARY = RGBColor(0x1E, 0x3A, 0x8A)    # #1E3A8A to‘q ko‘k
COLOR_SECONDARY = RGBColor(0x1D, 0x4E, 0xD8)  # #1D4ED8 ko‘k
COLOR_TEXT = RGBColor(0x1E, 0x29, 0x3B)       # #1E293B asosiy matn
COLOR_MUTED = RGBColor(0x47, 0x55, 0x69)      # #475569 kulrang izoh
HEX_HEADER = "1E3A8A"
HEX_STRIPE = "F1F5F9"
HEX_WHITE = "FFFFFF"
HEX_BORDER = "CBD5E1"
HEX_CALLOUT_BG = "EFF6FF"
HEX_CODE_BG = "F8FAFC"


def set_cell_shading(cell: Any, fill_hex: str) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)


def set_cell_margins(cell: Any, top: int = 90, bottom: int = 90, left: int = 130, right: int = 130) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_table_borders(table: Any, color: str = HEX_BORDER) -> None:
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="6" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="8" w:space="0" w:color="{HEX_HEADER}"/>'
        f'<w:left w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f"</w:tblBorders>"
    )
    tblPr.append(borders)


def add_page_number_to_run(run: Any) -> None:
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls("w"))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def add_h1(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.keep_with_next = True
    # Pastki nozik ko‘k chiziq
    pPr = p._p.get_or_add_pPr()
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="10" w:space="4" w:color="{HEX_HEADER}"/></w:pBdr>'
    )
    pPr.append(pBdr)
    run = p.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(16)
    run.font.bold = True
    run.font.color.rgb = COLOR_PRIMARY


def add_h2(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(13)
    run.font.bold = True
    run.font.color.rgb = COLOR_SECONDARY


def add_body(doc: Document, text: str, bold_prefix: str = "", keep_with_next: bool = False) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.keep_with_next = keep_with_next
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if bold_prefix:
        r0 = p.add_run(bold_prefix)
        r0.font.name = "Calibri"
        r0.font.size = Pt(11.5)
        r0.font.bold = True
        r0.font.color.rgb = COLOR_TEXT
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(11.5)
    r.font.color.rgb = COLOR_TEXT


def add_bullet(doc: Document, bold_prefix: str, text: str) -> None:
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r0 = p.add_run(bold_prefix)
        r0.font.name = "Calibri"
        r0.font.size = Pt(11.5)
        r0.font.bold = True
        r0.font.color.rgb = COLOR_TEXT
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(11.5)
    r.font.color.rgb = COLOR_TEXT


def add_code_block(doc: Document, code_text: str) -> None:
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Cm(16.8)
    set_cell_shading(cell, HEX_CODE_BG)
    set_cell_margins(cell, top=110, bottom=110, left=160, right=160)
    set_table_borders(tbl, color="CBD5E1")
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.08
    run = p.add_run(code_text.strip("\n"))
    run.font.name = "Courier New"
    run.font.size = Pt(9.2)
    run.font.color.rgb = COLOR_TEXT
    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(4)


def add_callout(doc: Document, title: str, text: str) -> None:
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Cm(16.8)
    set_cell_shading(cell, HEX_CALLOUT_BG)
    set_cell_margins(cell, top=110, bottom=110, left=180, right=160)
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{HEX_HEADER}"/>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="BFDBFE"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="BFDBFE"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="BFDBFE"/>'
        f"</w:tcBorders>"
    )
    tcPr.append(borders)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    rt = p.add_run(title + "\n")
    rt.font.name = "Calibri"
    rt.font.size = Pt(11.5)
    rt.font.bold = True
    rt.font.color.rgb = COLOR_PRIMARY
    rb = p.add_run(text)
    rb.font.name = "Calibri"
    rb.font.size = Pt(11)
    rb.font.color.rgb = COLOR_TEXT
    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(4)


def add_styled_table(
    doc: Document,
    headers: list[str],
    rows: list[list[str]],
    col_widths_cm: list[float] | None = None,
    bold_last_row: bool = False,
    font_size: float = 10.0,
) -> None:
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl)

    # Sarlavha qatori
    hdr_row = tbl.rows[0]
    trPr = hdr_row._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
    trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

    for idx, text in enumerate(headers):
        cell = hdr_row.cells[idx]
        if col_widths_cm:
            cell.width = Cm(col_widths_cm[idx])
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_shading(cell, HEX_HEADER)
        set_cell_margins(cell, top=95, bottom=95, left=105, right=105)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.08
        r = p.add_run(text)
        r.font.name = "Calibri"
        r.font.size = Pt(font_size)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    # Ma’lumot qatorlari
    for r_idx, row_vals in enumerate(rows):
        row = tbl.rows[r_idx + 1]
        r_trPr = row._tr.get_or_add_trPr()
        r_trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        is_last = bold_last_row and (r_idx == len(rows) - 1)
        bg = "DBEAFE" if is_last else (HEX_STRIPE if r_idx % 2 == 1 else HEX_WHITE)
        for c_idx, val in enumerate(row_vals):
            cell = row.cells[c_idx]
            if col_widths_cm:
                cell.width = Cm(col_widths_cm[c_idx])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_shading(cell, bg)
            set_cell_margins(cell, top=75, bottom=75, left=100, right=100)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.08
            r = p.add_run(str(val))
            r.font.name = "Calibri"
            r.font.size = Pt(font_size)
            r.font.bold = is_last or (c_idx == 0 and len(headers) <= 4)
            r.font.color.rgb = COLOR_PRIMARY if is_last else COLOR_TEXT

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(4)


def add_screenshot_block(doc: Document, step_title: str, desc: str, filename: str, fig_num: int, caption: str) -> None:
    img_path = SCREENSHOT_DIR / filename
    if not img_path.exists():
        raise FileNotFoundError(f"Skrinshot topilmadi: {img_path}")

    add_h2(doc, step_title)
    add_body(doc, desc, keep_with_next=True)

    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(3)
    p_img.paragraph_format.keep_with_next = True
    run_img = p_img.add_run()
    run_img.add_picture(str(img_path), width=Cm(15.5))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(0)
    p_cap.paragraph_format.space_after = Pt(12)
    p_cap.paragraph_format.line_spacing = 1.1
    r_cap = p_cap.add_run(f"{fig_num}-rasm. {caption}")
    r_cap.font.name = "Calibri"
    r_cap.font.size = Pt(10)
    r_cap.font.italic = True
    r_cap.font.color.rgb = COLOR_MUTED


def fetch_active_subjects_stats() -> tuple[list[list[str]], dict[str, int]]:
    rows: list[list[str]] = []
    totals = {"chapters": 0, "lessons": 0, "midterms": 0, "finals": 0, "questions": 0}
    with db_cursor() as cur:
        cur.execute(
            """
            SELECT s.id, s.grade_number, s.name, s.pdf_source,
                   (SELECT COUNT(*) FROM chapters c WHERE c.subject_id = s.id) AS ch_cnt,
                   (SELECT COUNT(*) FROM lessons l WHERE l.subject_id = s.id) AS ls_cnt,
                   (SELECT COUNT(*) FROM tests t WHERE t.subject_id = s.id AND t.test_type = 'midterm') AS mid_cnt,
                   (SELECT COUNT(*) FROM tests t WHERE t.subject_id = s.id AND t.test_type = 'final') AS fin_cnt,
                   (SELECT COUNT(*) FROM questions q JOIN tests t ON t.id = q.test_id WHERE t.subject_id = s.id) AS q_cnt
            FROM subjects s
            WHERE s.status = 'active'
            ORDER BY s.grade_number, s.order_index, s.id
            """
        )
        for idx, r in enumerate(cur.fetchall(), start=1):
            ch_c = int(r["ch_cnt"])
            ls_c = int(r["ls_cnt"])
            mid_c = int(r["mid_cnt"])
            fin_c = int(r["fin_cnt"])
            q_c = int(r["q_cnt"])
            totals["chapters"] += ch_c
            totals["lessons"] += ls_c
            totals["midterms"] += mid_c
            totals["finals"] += fin_c
            totals["questions"] += q_c
            pdf_name = Path(r["pdf_source"]).name if r["pdf_source"] else "—"
            rows.append([
                f"{r['grade_number']}-sinf",
                r["name"],
                pdf_name,
                str(ch_c),
                str(ls_c),
                str(mid_c),
                str(fin_c),
                str(q_c),
            ])
    rows.append([
        "JAMI",
        f"{len(rows)} ta faol fan",
        "1–5-sinf PDF darsliklari",
        str(totals["chapters"]),
        str(totals["lessons"]),
        str(totals["midterms"]),
        str(totals["finals"]),
        str(totals["questions"]),
    ])
    return rows, totals


def build_report() -> None:
    doc = Document()

    # Sahifa chetlari: 2 sm
    for section in doc.sections:
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(2.0)
        section.right_margin = Cm(2.0)
        section.different_first_page_header_footer = True

        # Asosiy sahifalar pastki qismi (Footer)
        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r1 = fp.add_run("Online Maktab — Texnik va amaliy hisobot   |   Sahifa ")
        r1.font.name = "Calibri"
        r1.font.size = Pt(9)
        r1.font.color.rgb = COLOR_MUTED
        r2 = fp.add_run()
        r2.font.name = "Calibri"
        r2.font.size = Pt(9)
        r2.font.bold = True
        r2.font.color.rgb = COLOR_PRIMARY
        add_page_number_to_run(r2)

    # Standart uslub
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11.5)
    normal.font.color.rgb = COLOR_TEXT

    # ============================================================
    # 1. TITUL SAHIFASI (Alohida 1-bet)
    # ============================================================
    p_top = doc.add_paragraph()
    p_top.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_top.paragraph_format.space_before = Pt(36)
    p_top.paragraph_format.space_after = Pt(10)
    r_org = p_top.add_run("O‘ZBEKISTON RESPUBLIKASI UMUMTA’LIM MAKTABLARI UCHUN RAQAMLI TA’LIM LOYIHASI")
    r_org.font.name = "Calibri"
    r_org.font.size = Pt(11)
    r_org.font.bold = True
    r_org.font.color.rgb = COLOR_MUTED

    # Dekorativ ko‘k chiziq
    p_line = doc.add_paragraph()
    p_line.paragraph_format.space_before = Pt(4)
    p_line.paragraph_format.space_after = Pt(64)
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="18" w:space="1" w:color="{HEX_HEADER}"/></w:pBdr>'
    )
    p_line._p.get_or_add_pPr().append(pBdr)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(16)
    p_title.paragraph_format.space_after = Pt(14)
    p_title.paragraph_format.line_spacing = 1.2
    rt = p_title.add_run("ONLINE MAKTAB")
    rt.font.name = "Calibri"
    rt.font.size = Pt(30)
    rt.font.bold = True
    rt.font.color.rgb = COLOR_PRIMARY

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(24)
    p_sub.paragraph_format.line_spacing = 1.25
    rs = p_sub.add_run("O‘zbekiston 1–11-sinf o‘quvchilari uchun onlayn o‘quv platformasi")
    rs.font.name = "Calibri"
    rs.font.size = Pt(17)
    rs.font.bold = True
    rs.font.color.rgb = COLOR_SECONDARY

    p_type = doc.add_paragraph()
    p_type.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_type.paragraph_format.space_before = Pt(12)
    p_type.paragraph_format.space_after = Pt(48)
    rtype = p_type.add_run("Loyiha bo‘yicha to‘liq texnik va amaliy hisobot")
    rtype.font.name = "Calibri"
    rtype.font.size = Pt(14)
    rtype.font.italic = True
    rtype.font.color.rgb = COLOR_TEXT

    # Titul sahifasidagi asosiy ko‘rsatkichlar kartochkasi
    add_styled_table(
        doc,
        headers=["Ko‘rsatkich", "Qiymati"],
        rows=[
            ["Qamrov darajasi", "1-sinfdan 11-sinfgacha (barcha hududlar va maktablar)"],
            ["Faol o‘quv kurslari (1–5-sinflar)", "16 ta faol fan • 61 ta bob • 183 ta dars"],
            ["Nazorat testlari va savollar banki", "183 ta dars testi • 61 ta oraliq nazorat • 16 ta yakuniy nazorat • 1 701 ta savol"],
            ["Texnologik stek", "Python 3, FastAPI, Uvicorn, SQLite (WAL), HTML5/CSS3/Vanilla JS"],
            ["Xavfsizlik va boshqaruv", "bcrypt, PyJWT, HttpOnly cookie, alohida /admin/login, rate-limiting"],
        ],
        col_widths_cm=[6.4, 10.4],
        font_size=10.5,
    )

    p_date = doc.add_paragraph()
    p_date.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_date.paragraph_format.space_before = Pt(64)
    p_date.paragraph_format.space_after = Pt(0)
    rd = p_date.add_run("Toshkent — 2026-yil dekabr")
    rd.font.name = "Calibri"
    rd.font.size = Pt(12)
    rd.font.bold = True
    rd.font.color.rgb = COLOR_MUTED

    doc.add_page_break()

    # ============================================================
    # 2. KIRISH VA LOYIHA MAQSADI
    # ============================================================
    add_h1(doc, "1. Kirish va loyiha maqsadi")
    add_body(
        doc,
        "Raqamli ta’lim texnologiyalarining rivojlanishi umumta’lim maktablari o‘quvchilariga "
        "darsdan tashqari vaqtda mustaqil bilim olish, o‘tilgan mavzularni qayta mustahkamlash "
        "hamda o‘z o‘zlashtirish darajasini aniq ko‘rsatkichlar orqali kuzatib borish imkonini beradi. "
        "«Online Maktab» loyihasi O‘zbekiston umumta’lim maktablarining 1–11-sinf o‘quvchilari uchun "
        "to‘liq o‘zbek tilida (lotin yozuvida) ishlab chiqilgan zamonaviy, tezkor va yengil EdTech platformasidir.",
    )
    add_body(
        doc,
        "Loyihaning asosiy maqsadi — maktab darsliklarining haqiqiy tuzilmasi (boblar, mavzular, "
        "qoidalar va topshiriqlar) asosida yagona tizimli o‘quv muhitini yaratish hamda bilimni "
        "bosqichma-bosqich (mavzu testi → oraliq nazorat → yakuniy nazorat) baholash mexanizmini joriy etishdir.",
    )

    add_h2(doc, "Maqsadli auditoriya va hal qilinadigan vazifalar")
    add_bullet(
        doc,
        "1–11-sinf o‘quvchilari: ",
        "O‘zbekistonning barcha viloyatlari, Qoraqalpog‘iston Respublikasi va Toshkent shahri maktab "
        "o‘quvchilari uchun yoshga mos, mobil va kompyuter qurilmalarida qulay ishlaydigan shaxsiy kabinet.",
    )
    add_bullet(
        doc,
        "Haqiqiy darsliklar asosidagi tizimli o‘qitish: ",
        "1–5-sinflarning 16 ta faol PDF darsligi tahlil qilinib, har bir fan bo‘yicha aniq boblar, "
        "tushunarli dars bayonlari, mustahkamlash savollari va taymerli nazorat testlari yaratildi.",
    )
    add_bullet(
        doc,
        "Shaffof baholash va tahlil: ",
        "Har bir fanning 100% o‘zlashtirilishi 50% (mavzular) + 25% (oraliq nazoratlar) + 25% (yakuniy nazorat) "
        "qoidasi bilan hisoblanadi; topshirilgan har bir test natijasi va xatolar tahlili bazada saqlanadi.",
    )
    add_bullet(
        doc,
        "Markazlashgan kontent boshqaruvi (Admin panel): ",
        "Administrator alohida himoyalangan /admin/login orqali kirib, o‘quvchilar statistikasini kuzatishi, "
        "fanlarni «Faol» ↔ «Tez orada» holatiga o‘tkazishi, bob/darslar va test savollarini boshqarishi mumkin.",
    )

    # ============================================================
    # 3. TEXNOLOGIK STEK VA TIZIM ARXITEKTURASI
    # ============================================================
    add_h1(doc, "2. Texnologik stek va tizim arxitekturasi")
    add_body(
        doc,
        "Platforma minimal tashqi bog‘liqlik, yuqori ishonchlilik va tez ishlash tamoyillari asosida qurilgan. "
        "Backend qismi Python 3 + FastAPI freymvorkida, ma’lumotlar bazasi esa WAL (Write-Ahead Logging) "
        "rejimida sozlangan SQLite bazasida ishlaydi. Frontend qismi tashqi JS freymvorklarsiz (React/Vue siz), "
        "toza HTML5, mobile-first CSS3 va Vanilla JavaScript texnologiyalarida yaratilgan.",
    )

    add_h2(doc, "2.1. Qo‘llanilgan texnologiyalar")
    add_styled_table(
        doc,
        headers=["Qatlam / Yo‘nalish", "Texnologiya / Kutubxona", "Loyihadagi vazifasi"],
        rows=[
            ["Backend freymvork", "Python 3 + FastAPI + Pydantic v2", "REST API endpointlari, o‘zbekcha validatsiya, OpenAPI/Swagger hujjatlari"],
            ["ASGI server", "Uvicorn", "Yuqori unumdorlikdagi asinxron HTTP/ASGI server"],
            ["Ma’lumotlar bazasi", "SQLite (WAL rejimi)", "10 ta o‘zaro bog‘langan jadval, xavfsiz migratsiya va tranzaksiyalar"],
            ["Xavfsizlik va Auth", "bcrypt + PyJWT + HttpOnly cookie", "Parollarni xeshlash, JWT token, om_session cookie va rol tekshiruvi"],
            ["Frontend", "HTML5, CSS3, Vanilla JavaScript", "Mobile-first yorug‘ EdTech dizayn, interaktiv test taymeri va admin panel"],
            ["PDF darslik tahlili", "PyMuPDF (fitz) va pypdf", "1–5-sinf PDF darsliklarini skanerlash, mundarija va sahifalarni ajratish"],
            ["Avtomatik sinov", "httpx + FastAPI TestClient", "O‘quvchi va administrator oqimlarini to‘liq E2E tekshirish"],
        ],
        col_widths_cm=[3.8, 5.2, 7.8],
        font_size=10.0,
    )

    add_h2(doc, "2.2. Loyiha fayl tuzilmasi")
    add_code_block(
        doc,
        """OnlineMaktab/
├── 1-sinf/ ... 5-sinf/          # Asl PDF darsliklar (faqat manba sifatida o‘qiladi)
├── backend/
│   ├── main.py                  # FastAPI ilovasi, sahifa marshrutlari va o‘zbekcha validatsiya
│   ├── database.py              # SQLite ulanishi, 10 ta jadval, xavfsiz migratsiya va standart admin
│   ├── auth.py                  # bcrypt + JWT / HttpOnly cookie va admin huquq tekshiruvi
│   ├── progress.py              # 50% + 25% + 25% o‘zlashtirish foizini hisoblash xizmati
│   ├── schemas.py               # Pydantic v2 so‘rov modellari
│   └── routers/                 # auth_router, profile_router, learning_router, admin_router
├── frontend/
│   ├── css/styles.css           # Mobile-first yorug‘ EdTech dizayn tizimi
│   ├── js/common.js             # API mijoz, navigatsiya, doiraviy progress va modallar
│   ├── admin-login.html         # Alohida Administrator kirish sahifasi (/admin/login)
│   ├── admin.html               # 3 bo‘limli Administrator boshqaruv paneli (/admin)
│   └── *.html                   # index, auth, onboarding, dashboard, subject, lesson, test, results, profile
├── scripts/
│   ├── extract_pdfs.py          # PDF darsliklarni skanerlash va matn ajratish hisoboti
│   ├── seed_db.py               # Bazani 1–11-sinflar va 16 ta faol darslik kontenti bilan to‘ldirish
│   ├── verify_e2e.py            # To‘liq E2E integratsion tekshiruv skripti
│   └── curriculum/              # 1–5-sinflar bo‘yicha boblar, darslar va testlar banki
├── database/online_maktab.db    # SQLite ma’lumotlar bazasi
└── docs/screenshots/            # Hisobot uchun 15 ta 1440x900 jonli skrinshot""",
    )

    add_h2(doc, "2.3. Ma’lumotlar bazasi tuzilmasi (10 ta jadval)")
    add_styled_table(
        doc,
        headers=["№", "Jadval nomi", "Asosiy ustunlar va vazifasi"],
        rows=[
            ["1", "users", "id, phone (UNIQUE), username (UNIQUE), password_hash, role ('student'|'admin'), is_onboarded, created_at"],
            ["2", "profiles", "user_id (FK), first_name, last_name, region, school, birth_date, grade_number (1–11)"],
            ["3", "grades", "grade_number (1–11), title, status ('active'|'coming_soon'), description"],
            ["4", "subjects", "grade_id, grade_number, name, slug, icon, status ('active'|'coming_soon'), pdf_source"],
            ["5", "chapters", "subject_id (FK), order_index, title, description, page_range"],
            ["6", "lessons", "chapter_id, subject_id, order_index, title, summary, content_html, book_page, estimated_minutes"],
            ["7", "tests", "subject_id, chapter_id, lesson_id, test_type ('lesson_quiz'|'midterm'|'final'), duration_minutes, passing_percent"],
            ["8", "questions", "test_id (FK), order_index, question_text, options_json, correct_index (0–3), explanation"],
            ["9", "lesson_progress", "user_id, lesson_id, is_completed, quiz_score_percent, completed_at"],
            ["10", "test_attempts", "user_id, test_id, score_percent, correct_count, total_questions, passed, time_spent_seconds, answers_json"],
        ],
        col_widths_cm=[1.0, 3.6, 12.2],
        font_size=9.8,
    )

    # ============================================================
    # 4. PDF DARSLIKLAR TAHLILI VA O‘QUV DASTURI QAMROVI
    # ============================================================
    add_h1(doc, "3. PDF darsliklar tahlili va o‘quv dasturi qamrovi")
    add_body(
        doc,
        "Loyiha papkasidagi 1-sinfdan 5-sinfgacha bo‘lgan asl PDF darsliklar scripts/extract_pdfs.py "
        "yordamida skanerlandi va har bir faol fan tegishli darslik bilan aniq bog‘landi. Natijada "
        "16 ta faol fan bo‘yicha 61 ta bob, 183 ta to‘laqonli dars bayoni, 183 ta mavzu mustahkamlash testi, "
        "61 ta 15 daqiqalik Oraliq nazorat hamda 16 ta 30 daqiqalik Yakuniy nazorat (jami 1 701 ta savol) yaratildi.",
    )

    subj_rows, _ = fetch_active_subjects_stats()
    add_styled_table(
        doc,
        headers=["Sinf", "Faol fan", "Asl PDF darslik fayli", "Bob", "Dars", "Oraliq", "Yakuniy", "Savol"],
        rows=subj_rows,
        col_widths_cm=[1.6, 3.2, 5.8, 1.1, 1.2, 1.3, 1.3, 1.3],
        bold_last_row=True,
        font_size=9.0,
    )

    add_h2(doc, "3.1. Matnli va skanerlangan PDF darsliklar hisoboti")
    add_bullet(
        doc,
        "14 ta matnli PDF darslik: ",
        "PyMuPDF (fitz) va pypdf orqali lotin yozuvidagi to‘liq sahifa matnlari, bob nomlari va mundarijalari "
        "bevosita ajratib olindi va dars hamda savollar banki ularning real tarkibi asosida tuzildi.",
    )
    add_bullet(
        doc,
        "2 ta rasm/skaner ko‘rinishidagi PDF darslik: ",
        "1-sinf/Ona tili va o‘qish savodxonligi_1-qism.pdf (104 betdan 3 betida matn qatlami) hamda "
        "3-sinf/MATEM_3 (Uzbek).pdf (192 betdan 1 betida matn qatlami) fayllari vektor/rasm sifatida saqlangani "
        "aniqlandi. Ushbu ikki kitobning tasviriy mundarija sahifalari vizual o‘rganilib, asl bo‘limlari asosida "
        "to‘laqonli boblar, dars bayonlari va testlar ishlab chiqildi.",
    )

    add_h2(doc, "3.2. «Tez orada» (coming_soon) qoidasi")
    add_body(
        doc,
        "1–5-sinflarning qolgan fanlari (masalan: Ingliz tili, Musiqa, Tasviriy san’at, Adabiyot, Tarix, Biologiya) "
        "hamda 6–11-sinflarning barcha asosiy maktab fanlari platformada «Tez orada» (coming_soon) holatida taqdim "
        "etilgan. Ular uchun soxta darslar yaratilmagan: kartochkalarida qulf belgisi, «Tez orada» yorlig‘i va "
        "bosilganda tushunarli ma’lumot oynasi chiqadi. 6–11-sinf o‘quvchilari kabinetida alohida ogohlantirish "
        "banneri ko‘rsatiladi.",
    )

    # ============================================================
    # 5. O‘ZLASHTIRISH FOIZI VA XAVFSIZLIK MEXANIZMLARI
    # ============================================================
    add_h1(doc, "4. O‘zlashtirish foizi va xavfsizlik mexanizmlari")

    add_h2(doc, "4.1. Aniq o‘zlashtirish foizini hisoblash formulasi")
    add_callout(
        doc,
        "Fan o‘zlashtirish formulasi (0% – 100%):",
        "Fan foizi = (Tugatilgan darslar / Jami darslar) × 50%  +  "
        "(O‘tilgan oraliq nazoratlar / Jami oraliq nazoratlar) × 25%  +  "
        "(Yakuniy nazoratdan o‘tilgan bo‘lsa 25%, aks holda 0%)\n"
        "Umumiy sinf o‘zlashtirish foizi = Faqat o‘sha sinfdagi FAOL (active) fanlar foizlarining o‘rtacha qiymati "
        "(«Tez orada» fanlar umumiy foiz hisobiga qo‘shilmaydi).",
    )
    add_bullet(
        doc,
        "Mavzular ulushi (50%): ",
        "Har bir dars bayonini o‘qib, mavzu yakunidagi 3–4 ta mustahkamlash savolidan muvaffaqiyatli o‘tilganda dars tugatilgan hisoblanadi.",
    )
    add_bullet(
        doc,
        "Oraliq nazoratlar ulushi (25%): ",
        "Tegishli bobning barcha darslari tugatilgach ochiladi; 12 ta savol, 15 daqiqa taymer va kamida 70% o‘tish bali talab etiladi.",
    )
    add_bullet(
        doc,
        "Yakuniy nazorat ulushi (25%): ",
        "Fanning barcha darslari va barcha oraliq nazoratlari topshirilgach ochiladi; 24–25 ta savol, 30 daqiqa taymer va 70% o‘tish bali.",
    )

    add_h2(doc, "4.2. Xavfsizlik va rollarni ajratish arxitekturasi")
    add_bullet(
        doc,
        "Parol xeshlash va sessiya himoyasi: ",
        "Barcha parollar bcrypt algoritmi bilan xeshlanadi. Autentifikatsiya PyJWT tokeni va HttpOnly, SameSite=Lax "
        "xususiyatli om_session cookie orqali amalga oshiriladi.",
    )
    add_bullet(
        doc,
        "Rollar ajratilishi (student / admin): ",
        "users jadvalidagi role ustuni orqali o‘quvchi va administrator huquqlari qat’iy ajratilgan. Oddiy o‘quvchi "
        "/api/admin/* so‘rovlariga 403 Forbidden, /admin sahifasiga esa /dashboard ga yo‘naltirish oladi.",
    )
    add_bullet(
        doc,
        "Alohida administrator kirishi (/admin/login): ",
        "Administrator faqat /admin/login sahifasi va POST /api/admin/login endpointi orqali kira oladi. Oddiy /login "
        "(POST /api/auth/login) orqali admin hisobi bilan kirish yopilgan va hisob mavjudligi oshkor qilinmaydi (401).",
    )
    add_bullet(
        doc,
        "Brute-force (rate-limiting) himoyasi: ",
        "POST /api/admin/login da bitta IP/login bo‘yicha 15 daqiqa ichida 5 marta noto‘g‘ri parol kiritilsa, "
        "keyingi urinishlar 429 Too Many Requests va o‘zbekcha ogohlantirish bilan vaqtincha bloklanadi.",
    )

    # ============================================================
    # 6. PLATFORMANING BARCHA QADAMLAR BO‘YICHA ISHLASHI (15 TA SKRINSHOT)
    # ============================================================
    doc.add_page_break()
    add_h1(doc, "5. Platformaning barcha qadamlar bo‘yicha ishlashi")
    add_body(
        doc,
        "Quyida «Online Maktab» platformasining haqiqiy ishlab turgan serverdan (http://127.0.0.1:8000) "
        "1440×900 piksel o‘lchamda olingan 15 ta skrinshoti keltirilgan. Namoyish uchun 5-sinf o‘quvchisi "
        "(Azizbek Karimov, Toshkent shahri, 53-IDUM) sifatida ro‘yxatdan o‘tilib, 1-bob darslari va "
        "Oraliq nazorat testi amalda topshirilgan.",
    )

    screenshots_spec = [
        (
            "5.1. Bosh sahifa (Landing Page)",
            "Bosh sahifa platformaning asosiy maqsadi, 50% + 25% + 25% baholash tizimi ko‘rsatkichi hamda "
            "«Platforma haqida — Yagona raqamli maktab muhiti», «Oraliq va Yakuniy imtihonlar» va «Shaxsiy o‘quvchi kabineti» "
            "kartochkalarini taqdim etadi.",
            "01_bosh_sahifa.png",
            "Bosh sahifa (/) — «Platforma haqida» kartochkasi va baholash tizimi ko‘rinishi.",
        ),
        (
            "5.2. O‘quvchi kirish va ro‘yxatdan o‘tish sahifasi",
            "O‘quvchilar telefon raqam, yagona login va parol yordamida ro‘yxatdan o‘tadilar yoki mavjud hisobiga "
            "kiradilar. Ushbu sahifa faqat o‘quvchilar uchun mo‘ljallangan bo‘lib, admin kirishi bu yerdan yopilgan.",
            "02_kirish_royxatdan_otish.png",
            "O‘quvchi kirish va ro‘yxatdan o‘tish sahifasi (/login).",
        ),
        (
            "5.3. Majburiy profil to‘ldirish (Onboarding)",
            "Yangi ro‘yxatdan o‘tgan o‘quvchi ism-familiya, viloyat/hudud (O‘zbekistonning 14 ta hududi), "
            "maktab, tug‘ilgan sana va sinfini (1–11) kiritmaguncha kabinetga kira olmaydi.",
            "03_profil_toldirish.png",
            "Majburiy profil to‘ldirish (Onboarding) sahifasi (/onboarding).",
        ),
        (
            "5.4. O‘quvchi kabineti (Dashboard)",
            "Kabinetning yuqori qismida o‘quvchining ma’lumotlari va umumiy sinf o‘zlashtirish foizi doiraviy hamda "
            "chiziqli progress-bar ko‘rinishida aks etadi. Pastda 5-sinfning faol fanlari va «Tez orada» fanlari joylashgan.",
            "04_oquvchi_kabineti.png",
            "5-sinf o‘quvchi kabineti (/dashboard) — umumiy progress, faol fanlar va «Tez orada» fanlar.",
        ),
        (
            "5.5. Faol fan sahifasi (Boblar va nazoratlar)",
            "Tanlangan faol fan ichida kitobning asl boblari, har bir bobdagi darslar ro‘yxati, tugatilgan dars "
            "belgilari, 15 daqiqalik Oraliq nazorat va fan yakunidagi 30 daqiqalik Yakuniy nazorat holati ko‘rinadi.",
            "05_fan_boblari.png",
            "Faol fan sahifasi (/subject) — boblar, tugatilgan darslar hamda oraliq va yakuniy nazorat tuzilmasi.",
        ),
        (
            "5.6. Dars bayoni va mustahkamlash savollari",
            "Har bir mavzu sahifasida darslik betiga havola, o‘quvchi yoshiga mos matnli bayon, asosiy qoida va "
            "misollar hamda mavzu yakunida 3–4 ta tezkor mustahkamlash savoli joylashtirilgan.",
            "06_dars_sahifasi.png",
            "Dars sahifasi (/lesson) — mavzu bayoni, asosiy qoidalar va mustahkamlash savollari.",
        ),
        (
            "5.7. Taymerli Oraliq nazorat testi jarayoni",
            "Bobning barcha darslari tugatilgach Oraliq nazorat ochiladi. Sahifada jonli orqaga sanovchi 15 daqiqalik "
            "taymer, savollar navigatsiyasi paneli va belgilangan javoblar holati qulay tarzda ko‘rsatiladi.",
            "07_oraliq_nazorat.png",
            "Taymerli Oraliq nazorat testi jarayoni (/test) — jonli taymer va savollar navigatsiyasi.",
        ),
        (
            "5.8. Test natijasi va xatolar tahlili oynasi",
            "Test yakunlangach foiz ko‘rsatkichi, o‘tish holati (70%+), sarflangan vaqt hamda har bir savol bo‘yicha "
            "to‘g‘ri va xato javoblar tahlili (tushuntirish izohlari bilan) ko‘rsatiladi.",
            "08_test_natijasi.png",
            "Test yakunidagi natija kartochkasi va savollar bo‘yicha xatolar tahlili oynasi.",
        ),
        (
            "5.9. «Natijalarim» bo‘limi va tarix",
            "O‘quvchi topshirgan barcha oraliq va yakuniy nazoratlar bazada saqlanadi hamda «Natijalarim» sahifasida "
            "umumiy statistika, sana, ball va batafsil ko‘rib chiqish imkoniyati bilan ko‘rinadi.",
            "09_natijalar_tarixi.png",
            "O‘quvchining «Natijalarim» bo‘limi (/results) — topshirilgan nazoratlar tarixi.",
        ),
        (
            "5.10. 6–11-sinflar uchun «Tez orada» holati",
            "6–11-sinflardan biri tanlanganda darsliklar tayyorlanayotgani haqidagi maxsus banner hamda qulf belgisi "
            "va «Tez orada» yorlig‘iga ega barcha asosiy maktab fanlari ko‘rsatiladi.",
            "10_yuqori_sinf_tez_orada.png",
            "9-sinf kabineti (/dashboard?grade=9) — «Tez orada» banneri va qulflangan fan kartochkalari.",
        ),
        (
            "5.11. Alohida Administrator kirish sahifasi",
            "Xavfsizlikni oshirish maqsadida administrator uchun /admin/login alohida kirish sahifasi ajratilgan. "
            "Ushbu sahifa brute-force himoyasiga (15 daqiqada 5 urinish limiti) ega va faqat adminlarni kiritadi.",
            "11_admin_login.png",
            "Alohida Administrator kirish sahifasi (/admin/login).",
        ),
        (
            "5.12. Admin panel — Statistika va O‘quvchilar jadvali",
            "Admin panelning 1-bo‘limida jami o‘quvchilar, faol fanlar, darslar va topshirilgan testlar statistikasi "
            "hamda sinf, viloyat va qidiruv filtri bilan o‘quvchilar ro‘yxati aks etadi.",
            "12_admin_statistika.png",
            "Admin panel (/admin) — Statistika kartochkalari va filtrlanuvchi o‘quvchilar jadvali.",
        ),
        (
            "5.13. Admin panel — Fanlar va Darslar boshqaruvi",
            "2-bo‘limda 1–11-sinflar kesimida istalgan fanning holatini bitta tugma bilan «Faol» ↔ «Tez orada» ga "
            "o‘zgartirish, boblarni boshqarish, mavjud darslarni tahrirlash va yangi dars qo‘shish mumkin.",
            "13_admin_fan_dars.png",
            "Admin panel (/admin) — Fanlar holati («Faol» ↔ «Tez orada») va bob/darslar boshqaruvi.",
        ),
        (
            "5.14. Admin panel — Testlar va Savollar boshqaruvi",
            "3-bo‘limda sinf, fan va test turini (Dars testi, Oraliq nazorat, Yakuniy nazorat) tanlab, savollar "
            "matni, 4 ta javob varianti va to‘g‘ri javobni tahrirlash, qo‘shish yoki o‘chirish amalga oshiriladi.",
            "14_admin_testlar.png",
            "Admin panel (/admin) — Testlar va savollar bankini boshqarish oynasi.",
        ),
        (
            "5.15. FastAPI Swagger API hujjatlari",
            "Backend tomonidan avtomatik generatsiya qilinadigan interaktiv OpenAPI/Swagger hujjatlari (/docs) "
            "barcha autentifikatsiya, profil, o‘quv jarayoni va administrator API endpointlarini aks ettiradi.",
            "15_swagger_api.png",
            "FastAPI Swagger interaktiv API hujjatlari (/docs).",
        ),
    ]

    for fig_idx, (st_title, st_desc, fname, cap) in enumerate(screenshots_spec, start=1):
        add_screenshot_block(doc, st_title, st_desc, fname, fig_idx, cap)

    # ============================================================
    # 7. SINOV (E2E TEST) VA ISHGA TUSHIRISH QO‘LLANMASI
    # ============================================================
    doc.add_page_break()
    add_h1(doc, "6. Sinov (E2E test) va ishga tushirish qo‘llanmasi")
    add_body(
        doc,
        "Loyihaning barqarorligi va barcha biznes-qoidalarning to‘g‘ri ishlashini tasdiqlash uchun "
        "scripts/verify_e2e.py avtomatik E2E tekshiruv skripti ishlab chiqildi va --asgi rejimida hamda "
        "jonli Uvicorn serverida muvaffaqiyatli sinovdan o‘tkazildi.",
    )

    add_h2(doc, "6.1. E2E tekshiruv natijalari (scripts/verify_e2e.py --asgi)")
    add_styled_table(
        doc,
        headers=["Bosqich", "Tekshirilgan funksionallik", "Natija"],
        rows=[
            ["0-bosqich", "Baza butunligi: 16 faol fan, 183 dars, 1 701 savol mavjudligi", "OK"],
            ["1-bosqich", "Yangilangan Bosh sahifa, barcha HTML/statik fayllar, /admin/login va mehmon /admin → /admin/login (302)", "OK"],
            ["2-bosqich", "Ro‘yxatdan o‘tish, bcrypt parol xeshlash, takroriy login/telefonni rad etish (409)", "OK"],
            ["3-bosqich", "Majburiy onboarding himoyasi (profil to‘ldirilmaguncha /api/dashboard → 403)", "OK"],
            ["4–5-bosqich", "Onboarding saqlash va 4-sinf kabinetida 3 ta faol fan hamda «Tez orada» fanlarni ko‘rsatish", "OK"],
            ["6–7-bosqich", "Barcha darslar (50%) + oraliq nazoratlar (25%) + yakuniy nazorat (25%) → 100% fan va 33.3% sinf foizi", "OK"],
            ["8-bosqich", "«Natijalarim» tarixi, profil tahrirlash va 6–11-sinflar «Tez orada» qoidasi", "OK"],
            ["9-bosqich", "Oddiy o‘quvchining /admin (302 → /dashboard) va /api/admin/* (403 Forbidden) himoyasi", "OK"],
            ["10-bosqich", "/api/auth/login da admin rad etilishi (401), /api/admin/login da o‘quvchi rad etilishi (403), 5 xato → 429 rate-limit, admin CRUD amallari", "OK"],
            ["11-bosqich", "Sinov yozuvlarini tozalash va baza ko‘rsatkichlari o‘zgarmaganini qayta tasdiqlash", "OK"],
        ],
        col_widths_cm=[2.3, 12.7, 1.8],
        font_size=9.5,
    )

    add_h2(doc, "6.2. Loyihani o‘rnatish va ishga tushirish buyruqlari")
    add_code_block(
        doc,
        """# 1. Virtual muhit yaratish va kutubxonalarni o‘rnatish
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt

# 2. Serverni Uvicorn orqali ishga tushirish
./.venv/bin/python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000

# 3. Avtomatik E2E sinovini ishga tushirish
./.venv/bin/python scripts/verify_e2e.py --asgi""",
    )
    add_bullet(doc, "Asosiy manzil (Bosh sahifa): ", "http://127.0.0.1:8000")
    add_bullet(doc, "O‘quvchi kirish sahifasi: ", "http://127.0.0.1:8000/login")
    add_bullet(doc, "Administrator kirish sahifasi: ", "http://127.0.0.1:8000/admin/login  (Login: admin | Parol: Admin123!)")
    add_bullet(doc, "Swagger API hujjatlari: ", "http://127.0.0.1:8000/docs")

    # ============================================================
    # 8. XULOSA VA RIVOJLANTIRISH ISTIQBOLLARI
    # ============================================================
    add_h1(doc, "7. Xulosa va rivojlantirish istiqbollari")
    add_body(
        doc,
        "«Online Maktab» loyihasi doirasida O‘zbekiston umumta’lim maktablarining 1–11-sinf o‘quvchilari uchun "
        "to‘liq ishlaydigan, zamonaviy va xavfsiz onlayn o‘quv platformasi barpo etildi. 1–5-sinflarning 16 ta asl "
        "PDF darsligi asosida 61 ta bob, 183 ta tushunarli dars va 1 701 ta savoldan iborat to‘laqonli o‘quv bazasi "
        "shakllantirildi. 50% + 25% + 25% o‘zlashtirish formulasi, alohida himoyalangan administrator paneli hamda "
        "avtomatik E2E sinovlari tizimning amaliy foydalanishga tayyor ekanini tasdiqlaydi.",
    )

    add_h2(doc, "Keyingi rivojlantirish bosqichlari")
    add_bullet(
        doc,
        "6–11-sinf darsliklarini qo‘shish: ",
        "Yuqori sinflarning (Algebra, Geometriya, Fizika, Kimyo, Biologiya, Tarix, Informatika) PDF darsliklarini "
        "tahlil qilib, admin panel yoki import skriptlari orqali bosqichma-bosqich «Faol» holatiga o‘tkazish.",
    )
    add_bullet(
        doc,
        "Reyting, nishonlar va sertifikatlar tizimi: ",
        "O‘quvchilar motivatsiyasini oshirish uchun maktab va viloyat kesimidagi reyting jadvali, fanlarni 100% "
        "tugatganlik bo‘yicha PDF sertifikat generatsiyasi hamda kunlik o‘qish seriyalarini (streak) qo‘shish.",
    )
    add_bullet(
        doc,
        "O‘qituvchi va ota-ona kabineti: ",
        "Ota-onalar va sinf rahbarlari uchun o‘quvchining haftalik o‘zlashtirish hisobotlarini kuzatish imkoniyati.",
    )
    add_bullet(
        doc,
        "Bulutli serverga joylashtirish (Production): ",
        "PostgreSQL bazasiga o‘tkazish, HTTPS (SSL), Docker konteynerizatsiyasi va keshlash orqali minglab "
        "o‘quvchilarning bir vaqtda barqaror ishlashini ta’minlash.",
    )

    doc.save(str(OUTPUT_DOCX))
    print(f"[OK] Hisobot saqlandi: {OUTPUT_DOCX} ({OUTPUT_DOCX.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    build_report()
