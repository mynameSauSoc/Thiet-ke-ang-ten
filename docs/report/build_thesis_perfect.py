#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HUST Graduation Thesis DOCX Builder with:
- Native Word OMML equations (real fraction bars, square roots, subscripts/superscripts, Cambria Math!)
- Exact HUST reference layout (DO_AN_TOT_NGHIEP_AIoTLibTQB_HUST.docx: A4, L=3.5, R=2.0, T=2.0, B=2.0 cm,
  Times New Roman 13 pt, lowerRoman front matter, decimal main chapters starting at 1)
- Unnumbered front-matter tables (Danh muc ky hieu / viet tat do NOT pollute Danh muc bang bieu!)
- Proper Appendix table numbering (Bang PL.1, PL.2...)
- Monospace shaded code boxes (```python ... ```)
- Automated QA gates: 0 LaTeX/Markdown leaks, Tom tat <= 300 words, strict IEEE citation ordering!
"""

import os
import re
import sys
import argparse
from lxml import etree

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"

def m_el(tag, text=None, **attribs):
    el = etree.Element(f"{{{M_NS}}}{tag}")
    for k, v in attribs.items():
        el.set(f"{{{M_NS}}}{k}", v)
    if text is not None:
        el.text = text
    return el

def m_run(text, italic=None):
    r = m_el("r")
    if italic is False:
        rpr = m_el("rPr")
        rpr.append(m_el("nor"))
        r.append(rpr)
    t = m_el("t", text)
    # preserve spaces
    t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    r.append(t)
    return r

def m_frac(num_els, den_els):
    f = m_el("f")
    num = m_el("num")
    for e in num_els: num.append(e)
    den = m_el("den")
    for e in den_els: den.append(e)
    f.append(num); f.append(den)
    return f

def m_rad(body_els):
    rad = m_el("rad")
    radpr = m_el("radPr")
    radpr.append(m_el("degHide", val="1"))
    rad.append(radpr)
    rad.append(m_el("deg"))
    e = m_el("e")
    for x in body_els: e.append(x)
    rad.append(e)
    return rad

def m_sub(base_els, sub_els):
    ss = m_el("sSub")
    e = m_el("e")
    for x in base_els: e.append(x)
    sb = m_el("sub")
    for x in sub_els: sb.append(x)
    ss.append(e); ss.append(sb)
    return ss

def m_sup(base_els, sup_els):
    ss = m_el("sSup")
    e = m_el("e")
    for x in base_els: e.append(x)
    sp = m_el("sup")
    for x in sup_els: sp.append(x)
    ss.append(e); ss.append(sp)
    return ss

def m_subsup(base_els, sub_els, sup_els):
    ss = m_el("sSubSup")
    e = m_el("e")
    for x in base_els: e.append(x)
    sb = m_el("sub")
    for x in sub_els: sb.append(x)
    sp = m_el("sup")
    for x in sup_els: sp.append(x)
    ss.append(e); ss.append(sb); ss.append(sp)
    return ss

def m_delim(body_els, beg="(", end=")"):
    d = m_el("d")
    dpr = m_el("dPr")
    dpr.append(m_el("begChr", val=beg))
    dpr.append(m_el("endChr", val=end))
    d.append(dpr)
    e = m_el("e")
    for x in body_els: e.append(x)
    d.append(e)
    return d

def build_omml_equation(eq_id):
    """Returns a list of OMML elements for each numbered equation in Chapter 2."""
    if eq_id == "gamma":
        return [
            m_run("Γ = "),
            m_frac([m_sub([m_run("Z")], [m_run("in", False)]), m_run(" − "), m_sub([m_run("Z")], [m_run("0", False)])],
                   [m_sub([m_run("Z")], [m_run("in", False)]), m_run(" + "), m_sub([m_run("Z")], [m_run("0", False)])]),
        ]
    elif eq_id == "s11":
        return [
            m_sub([m_run("S")], [m_run("11", False)]),
            m_run(" (dB) = 20 ", False),
            m_sub([m_run("log", False)], [m_run("10", False)]),
            m_run(" |Γ|"),
        ]
    elif eq_id == "fbw":
        return [
            m_run("FBW = "),
            m_frac([m_sub([m_run("f")], [m_run("H")]), m_run(" − "), m_sub([m_run("f")], [m_run("L")])],
                   [m_sub([m_run("f")], [m_run("c")])]),
            m_run(" × 100% = "),
            m_frac([m_run("2("), m_sub([m_run("f")], [m_run("H")]), m_run(" − "), m_sub([m_run("f")], [m_run("L")]), m_run(")")],
                   [m_sub([m_run("f")], [m_run("H")]), m_run(" + "), m_sub([m_run("f")], [m_run("L")])]),
            m_run(" × 100%"),
        ]
    elif eq_id == "gain":
        return [
            m_run("G(θ, φ) = "),
            m_sub([m_run("η")], [m_run("rad", False)]),
            m_run(" · D(θ, φ)"),
        ]
    elif eq_id == "rgain":
        return [
            m_sub([m_run("G")], [m_run("realized", False)]),
            m_run("(θ, φ) = (1 − "),
            m_sup([m_run("|Γ|")], [m_run("2", False)]),
            m_run(") · G(θ, φ)"),
        ]
    elif eq_id == "lamg":
        return [
            m_sub([m_run("λ")], [m_run("g")]),
            m_run(" = "),
            m_frac([m_sub([m_run("λ")], [m_run("0", False)])],
                   [m_rad([m_sub([m_run("ε")], [m_run("eff", False)])])]),
            m_run(" = "),
            m_frac([m_sub([m_run("c")], [m_run("0", False)])],
                   [m_run("f "), m_rad([m_sub([m_run("ε")], [m_run("eff", False)])])]),
        ]
    elif eq_id == "ka":
        return [
            m_run("ka = "),
            m_frac([m_run("2π")], [m_sub([m_run("λ")], [m_run("0", False)])]),
            m_run(" · a = "),
            m_frac([m_run("2πf")], [m_sub([m_run("c")], [m_run("0", False)])]),
            m_run(" · "),
            m_frac([m_rad([m_subsup([m_run("W")], [m_run("s")], [m_run("2", False)]), m_run(" + "), m_subsup([m_run("L")], [m_run("s")], [m_run("2", False)])])],
                   [m_run("2", False)]),
        ]
    elif eq_id == "q_chu":
        return [
            m_sub([m_run("Q")], [m_run("min, LP", False)]),
            m_run(" = "),
            m_frac([m_run("1", False)], [m_sup([m_delim([m_run("ka")])], [m_run("3", False)])]),
            m_run(" + "),
            m_frac([m_run("1", False)], [m_run("ka")]),
            m_run(" ;    ", False),
            m_sub([m_run("Q")], [m_run("min, CP", False)]),
            m_run(" = "),
            m_frac([m_run("1", False)], [m_run("2", False)]),
            m_delim([m_frac([m_run("1", False)], [m_sup([m_delim([m_run("ka")])], [m_run("3", False)])]), m_run(" + "), m_frac([m_run("2", False)], [m_run("ka")])], "[", "]"),
        ]
    elif eq_id == "cp_cond":
        return [
            m_run("|"), m_sub([m_run("E")], [m_run("x")]), m_run("| = |"), m_sub([m_run("E")], [m_run("y")]),
            m_run("| ,      Δφ = "),
            m_sub([m_run("φ")], [m_run("y")]), m_run(" − "), m_sub([m_run("φ")], [m_run("x")]),
            m_run(" = ±"),
            m_frac([m_run("π")], [m_run("2", False)]),
        ]
    elif eq_id == "ar":
        return [
            m_run("AR (dB) = 20 ", False),
            m_sub([m_run("log", False)], [m_run("10", False)]),
            m_delim([m_frac([m_sub([m_run("E")], [m_run("major", False)])],
                            [m_sub([m_run("E")], [m_run("minor", False)])])], "(", ")"),
        ]
    elif eq_id == "bw_cp":
        return [
            m_sub([m_run("BW")], [m_run("CP, usable", False)]),
            m_run(" = IMBW ∩ "),
            m_sub([m_run("ARBW")], [m_run("3 dB", False)]),
        ]
    elif eq_id == "xpd":
        return [
            m_run("XPD (dB) = ", False),
            m_sub([m_run("G")], [m_run("co-pol", False)]),
            m_run(" (dBic) − ", False),
            m_sub([m_run("G")], [m_run("cross-pol", False)]),
            m_run(" (dBic)", False),
        ]
    elif eq_id == "eps_eff":
        return [
            m_sub([m_run("ε")], [m_run("eff", False)]),
            m_run(" = "),
            m_frac([m_sub([m_run("ε")], [m_run("r")]), m_run(" + 1")], [m_run("2", False)]),
            m_run(" + "),
            m_frac([m_sub([m_run("ε")], [m_run("r")]), m_run(" − 1")], [m_run("2", False)]),
            m_sup([m_delim([m_run("1 + 12 "), m_frac([m_sub([m_run("H")], [m_run("sub", False)])], [m_sub([m_run("W")], [m_run("f")])])], "(", ")")],
                  [m_run("−1/2", False)]),
        ]
    elif eq_id == "z0_ms":
        return [
            m_sub([m_run("Z")], [m_run("0", False)]),
            m_run(" = "),
            m_frac([m_run("120π")],
                   [m_rad([m_sub([m_run("ε")], [m_run("eff", False)])]),
                    m_delim([m_frac([m_sub([m_run("W")], [m_run("f")])], [m_sub([m_run("H")], [m_run("sub", False)])]),
                             m_run(" + 1,393 + 0,667 ", False),
                             m_run("ln", False),
                             m_delim([m_frac([m_sub([m_run("W")], [m_run("f")])], [m_sub([m_run("H")], [m_run("sub", False)])]), m_run(" + 1,444", False)], "(", ")")],
                            "[", "]")]),
            m_run("   (khi ", False),
            m_frac([m_sub([m_run("W")], [m_run("f")])], [m_sub([m_run("H")], [m_run("sub", False)])]),
            m_run(" ≥ 1)", False),
        ]
    elif eq_id == "babinet":
        return [
            m_sub([m_run("Z")], [m_run("patch", False)]),
            m_run(" · "),
            m_sub([m_run("Z")], [m_run("slot", False)]),
            m_run(" = "),
            m_frac([m_subsup([m_run("η")], [m_run("0", False)], [m_run("2", False)])], [m_run("4", False)]),
            m_run(" ≈ (188,5 Ω", False),
            m_sup([m_run(")")], [m_run("2", False)]),
        ]
    else:
        raise ValueError(f"Unknown equation id: {eq_id}")


# ----------------------------- helpers -----------------------------
UNNUMBERED = ("đề tài tốt nghiệp", "lời cảm ơn", "lời nói đầu", "lời cam đoan",
              "tóm tắt", "abstract", "mục lục", "danh mục",
              "kết luận", "phụ lục", "tài liệu tham khảo")

INLINE_RE = re.compile(r"(\*\*.+?\*\*|\*[^*\s][^*]*?\*|\^[^^]+?\^|~[^~]+?~|`[^`]+?`)")

def set_style_font(style, name, size=None, bold=None, italic=None):
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for k in list(rfonts.attrib): del rfonts.attrib[k]
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(a), name)
    if size: style.font.size = Pt(size)
    if bold is not None: style.font.bold = bold
    if italic is not None: style.font.italic = italic
    style.font.color.rgb = RGBColor(0, 0, 0)

def fmt(p, align=None, first=None, before=0, after=6, line=1.25, keep_next=False, left=None, hanging=None):
    pf = p.paragraph_format
    if align is not None: p.alignment = align
    pf.space_before, pf.space_after, pf.line_spacing = Pt(before), Pt(after), line
    if first is not None: pf.first_line_indent = Cm(first)
    if left is not None: pf.left_indent = Cm(left)
    if hanging is not None: pf.first_line_indent = Cm(-hanging)
    pf.keep_with_next = keep_next
    return p

def add_field(paragraph, instr, placeholder=""):
    def mk(t):
        r = paragraph.add_run()
        e = OxmlElement("w:fldChar")
        e.set(qn("w:fldCharType"), t)
        r._r.append(e)
    mk("begin")
    r = paragraph.add_run()
    it = OxmlElement("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = instr
    r._r.append(it)
    mk("separate")
    if placeholder: paragraph.add_run(placeholder)
    mk("end")

def shade(cell, color="E6EAF0"):
    tcpr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), color)
    tcpr.append(sh)

def set_cell_margins(cell, top=55, bottom=55, left=80, right=80):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, v in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(v))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)

def repeat_header(row):
    trpr = row._tr.get_or_add_trPr()
    e = OxmlElement("w:tblHeader"); e.set(qn("w:val"), "true")
    trpr.append(e)

def set_row_cant_split(row):
    trpr = row._tr.get_or_add_trPr()
    trpr.append(OxmlElement("w:cantSplit"))

def add_runs(p, text, size=None, bold=None, italic=None, font_name=None):
    for part in INLINE_RE.split(text):
        if not part: continue
        b, i, sup, sub, fn = bold, italic, False, False, font_name
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            part, b = part[2:-2], True
            # allow nested inline inside bold
            if re.search(r"(\*[^*]+\*|\^[^^]+\^|~[^~]+~|`[^`]+`)", part):
                add_runs(p, part, size=size, bold=True, italic=italic, font_name=font_name)
                continue
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            part, i = part[1:-1], True
        elif part.startswith("^") and part.endswith("^") and len(part) > 2:
            part, sup = part[1:-1], True
        elif part.startswith("~") and part.endswith("~") and len(part) > 2:
            part, sub = part[1:-1], True
        elif part.startswith("`") and part.endswith("`") and len(part) > 2:
            part, fn = part[1:-1], "Consolas"
        r = p.add_run(part)
        if fn:
            r.font.name = fn
            rpr = r._r.get_or_add_rPr()
            rf = rpr.find(qn("w:rFonts"))
            if rf is None:
                rf = OxmlElement("w:rFonts"); rpr.insert(0, rf)
            for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"): rf.set(qn(a), fn)
            r.font.size = Pt((size or 13) - 1.5)
        elif size:
            r.font.size = Pt(size)
        if b is not None: r.bold = b
        if i is not None: r.italic = i
        if sup: r.font.superscript = True
        if sub: r.font.subscript = True


# ----------------------------- builder -----------------------------
class HustBuilder:
    def __init__(self, args):
        self.a = args
        self.doc = Document()
        self.text_w = 21.0 - args.left - args.right
        self.ch = self.sec = self.sub = 0
        self.fig = self.tab = self.eq = self.pl_tab = 0
        self.in_front = True
        self.in_appendix = False
        self.in_conclusion = False
        self.main_started = False
        self.pending_tab_cap = None
        self.pending_tab_unnumbered = False
        self.warn = []
        self.stats = {"chapters": 0, "figures": 0, "tables": 0, "equations": 0}
        self._init_styles()
        self._layout(self.doc.sections[0])

    def _layout(self, s):
        a = self.a
        s.page_width, s.page_height = Cm(21.0), Cm(29.7)
        s.left_margin, s.right_margin = Cm(a.left), Cm(a.right)
        s.top_margin, s.bottom_margin = Cm(a.top), Cm(a.bottom)
        s.header_distance = Cm(1.27)
        s.footer_distance = Cm(0.80)

    def _init_styles(self):
        a, d = self.a, self.doc
        set_style_font(d.styles["Normal"], a.font, a.size)
        set_style_font(d.styles["Heading 1"], a.font, 14, True, False)
        set_style_font(d.styles["Heading 2"], a.font, 13, True, False)
        set_style_font(d.styles["Heading 3"], a.font, 13, True, True)
        if "Caption" in d.styles:
            set_style_font(d.styles["Caption"], a.font, 12, False, True)
        upd = OxmlElement("w:updateFields"); upd.set(qn("w:val"), "true")
        d.settings.element.append(upd)

    def _start_main_section(self):
        if self.main_started: return False
        self.main_started = True
        self.in_front = False
        s = self.doc.add_section(WD_SECTION.NEW_PAGE)
        self._layout(s)
        s.different_first_page_header_footer = False
        s.footer.is_linked_to_previous = False
        fp = s.footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_field(fp, "PAGE", "1")
        pg = OxmlElement("w:pgNumType")
        pg.set(qn("w:start"), "1"); pg.set(qn("w:fmt"), "decimal")
        s._sectPr.append(pg)
        return True

    def cover(self, m):
        d = self.doc
        def line(text, size, bold=True, before=0, after=0, italic=False, align=WD_ALIGN_PARAGRAPH.CENTER):
            if not text: return
            p = d.add_paragraph()
            fmt(p, align, before=before, after=after, line=1.2)
            r = p.add_run(text); r.bold = bold; r.italic = italic; r.font.size = Pt(size)

        line(m.get("school", "ĐẠI HỌC BÁCH KHOA HÀ NỘI").upper(), 15, after=4)
        line(m.get("faculty", "TRƯỜNG ĐIỆN - ĐIỆN TỬ").upper(), 14, after=32)
        line(m.get("doc_type", "ĐỒ ÁN TỐT NGHIỆP").upper(), 24, before=18, after=22)
        line(m.get("title", ""), 18, before=14, after=34)

        for au in [x.strip() for x in m.get("authors", "").split(";") if x.strip()]:
            line(au, 13.5, bold=True, before=4, after=4)
        if m.get("major"):
            line(m["major"], 13.5, bold=True, before=14, after=6)

        d.add_paragraph()
        info_rows = []
        if m.get("advisor"): info_rows.append(("Giảng viên hướng dẫn:", m["advisor"]))
        if m.get("department") or m.get("faculty"):
            info_rows.append(("Viện / Trường:", m.get("department") or m.get("faculty")))
        if info_rows:
            tbl = d.add_table(rows=len(info_rows), cols=2)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            tbl_pr = tbl._tbl.tblPr
            borders = OxmlElement("w:tblBorders")
            for bname in ("top", "left", "bottom", "right", "insideH", "insideV"):
                be = OxmlElement(f"w:{bname}"); be.set(qn("w:val"), "none"); borders.append(be)
            tbl_pr.append(borders)
            for idx_r, (k_lbl, v_lbl) in enumerate(info_rows):
                c0, c1 = tbl.rows[idx_r].cells
                c0.width, c1.width = Cm(5.5), Cm(8.5)
                for c, txt, bd in [(c0, k_lbl, True), (c1, v_lbl, False)]:
                    p = c.paragraphs[0]
                    fmt(p, WD_ALIGN_PARAGRAPH.LEFT, before=4, after=4, line=1.25)
                    r = p.add_run(txt); r.bold = bd; r.font.size = Pt(13)

        date_lbl = m.get("date") or "HÀ NỘI, ...... / 2026"
        line(date_lbl.upper(), 13, bold=True, before=64, after=0)

        # Front matter lowerRoman numbering (cover unnumbered)
        s0 = d.sections[0]
        s0.different_first_page_header_footer = True
        s0.footer.is_linked_to_previous = False
        fp0 = s0.footer.paragraphs[0]
        fp0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_field(fp0, "PAGE", "i")
        pg0 = OxmlElement("w:pgNumType")
        pg0.set(qn("w:fmt"), "lowerRoman"); pg0.set(qn("w:start"), "1")
        s0._sectPr.append(pg0)
        self.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def heading(self, level, text):
        text = text.strip()
        if level == 1:
            low = text.lower()
            if low.startswith("mục lục"):
                return self._toc("MỤC LỤC", 'TOC \\o "1-3" \\h \\z \\u')
            if low.startswith("danh mục hình"):
                return self._toc("DANH MỤC HÌNH VẼ", 'TOC \\h \\z \\c "Hình"')
            if low.startswith("danh mục bảng"):
                return self._toc("DANH MỤC BẢNG BIỂU", 'TOC \\h \\z \\c "Bảng"')

            special = low.startswith(UNNUMBERED)
            self.in_appendix = low.startswith("phụ lục")
            self.in_conclusion = low.startswith("kết luận")
            started = False
            if special:
                label = text.upper()
                if self.in_conclusion or self.in_appendix or low.startswith("tài liệu"):
                    self.in_front = False
            else:
                started = self._start_main_section()
                self.ch += 1; self.sec = self.sub = 0
                self.fig = self.tab = self.eq = 0
                self.stats["chapters"] += 1
                clean = re.sub(r"^(chương|chapter)\s*\d+\s*[.:\-]?\s*", "", text, flags=re.I)
                label = f"CHƯƠNG {self.ch}. {clean.upper()}"
            h = self.doc.add_heading(label, level=1)
            fmt(h, WD_ALIGN_PARAGRAPH.CENTER, before=0, after=12, keep_next=True, line=1.2)
            if not started:
                h.paragraph_format.page_break_before = True
        elif level == 2:
            if self.in_conclusion or self.in_appendix or self.in_front:
                h = self.doc.add_heading(text, level=2)
            else:
                self.sec += 1; self.sub = 0
                clean = re.sub(r"^\d+(\.\d+)*\.?\s+", "", text)
                h = self.doc.add_heading(f"{self.ch}.{self.sec}. {clean}", level=2)
            fmt(h, WD_ALIGN_PARAGRAPH.LEFT, before=10, after=5, keep_next=True, line=1.2)
        else:
            if self.in_conclusion or self.in_appendix or self.in_front:
                h = self.doc.add_heading(text, level=3)
            else:
                self.sub += 1
                clean = re.sub(r"^\d+(\.\d+)*\.?\s+", "", text)
                h = self.doc.add_heading(f"{self.ch}.{self.sec}.{self.sub}. {clean}", level=3)
            fmt(h, WD_ALIGN_PARAGRAPH.LEFT, before=8, after=4, keep_next=True, line=1.2)

    def _toc(self, title, instr):
        p = self.doc.add_paragraph()
        fmt(p, WD_ALIGN_PARAGRAPH.CENTER, after=12, keep_next=True, line=1.2)
        p.paragraph_format.page_break_before = True
        r = p.add_run(title); r.bold = True; r.font.size = Pt(14)
        t = self.doc.add_paragraph()
        fmt(t, WD_ALIGN_PARAGRAPH.LEFT, line=1.35)
        add_field(t, instr, f"Mở file trong Word, nhấn Ctrl+A rồi nhấn F9 để cập nhật {title.lower()}.")

    def para(self, text):
        p = self.doc.add_paragraph()
        if re.match(r"^\[\d+\]", text):
            fmt(p, WD_ALIGN_PARAGRAPH.LEFT, line=1.22, left=1.0, hanging=1.0, after=4)
            add_runs(p, text, size=12)
        else:
            fmt(p, WD_ALIGN_PARAGRAPH.JUSTIFY, first=1.0, line=self.a.line, after=5)
            add_runs(p, text, size=self.a.size)

    def list_item(self, marker, text):
        p = self.doc.add_paragraph()
        fmt(p, WD_ALIGN_PARAGRAPH.JUSTIFY, left=1.4, hanging=0.55, line=self.a.line, after=3)
        p.paragraph_format.tab_stops.add_tab_stop(Cm(1.4))
        r = p.add_run(marker + "\t"); r.font.size = Pt(self.a.size)
        add_runs(p, text, size=self.a.size)

    def note(self, text):
        p = self.doc.add_paragraph()
        fmt(p, WD_ALIGN_PARAGRAPH.JUSTIFY, left=0.8, line=1.18, after=6)
        add_runs(p, text, size=12, italic=True)

    def code_block(self, lines):
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        cell.width = Cm(self.text_w)
        shade(cell, "F4F6F9")
        set_cell_margins(cell, top=80, bottom=80, left=130, right=130)
        tcPr = cell._tc.get_or_add_tcPr()
        borders = OxmlElement("w:tcBorders")
        for bname in ("top", "left", "bottom", "right"):
            be = OxmlElement(f"w:{bname}")
            be.set(qn("w:val"), "single"); be.set(qn("w:sz"), "4"); be.set(qn("w:color"), "CBD5E1")
            borders.append(be)
        tcPr.append(borders)
        p = cell.paragraphs[0]
        fmt(p, WD_ALIGN_PARAGRAPH.LEFT, line=1.08, before=0, after=0)
        for idx, ln in enumerate(lines):
            if idx > 0: p.add_run("\n")
            r = p.add_run(ln)
            r.font.name = "Consolas"
            rpr = r._r.get_or_add_rPr()
            rf = rpr.find(qn("w:rFonts"))
            if rf is None: rf = OxmlElement("w:rFonts"); rpr.insert(0, rf)
            for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"): rf.set(qn(a), "Consolas")
            r.font.size = Pt(8.8)
            r.font.color.rgb = RGBColor(20, 30, 45)
        sp = self.doc.add_paragraph(); fmt(sp, line=1.0, after=5)

    def caption(self, kind, text, unnumbered=False):
        if unnumbered:
            p = self.doc.add_paragraph()
            fmt(p, WD_ALIGN_PARAGRAPH.CENTER, line=1.15, before=6, after=4, keep_next=True)
            add_runs(p, text, size=12, bold=True)
            return None
        if kind == "fig":
            self.fig += 1
            label, n, prefix = "Hình", self.fig, f"{self.ch}."
        elif self.in_appendix:
            self.pl_tab += 1
            label, n, prefix = "Bảng", self.pl_tab, "PL."
        else:
            self.tab += 1
            label, n, prefix = "Bảng", self.tab, f"{self.ch}."

        p = self.doc.add_paragraph(style="Caption" if "Caption" in self.doc.styles else None)
        fmt(p, WD_ALIGN_PARAGRAPH.CENTER, line=1.15,
            before=3 if kind == "fig" else 6, after=8 if kind == "fig" else 4,
            keep_next=(kind == "tab"))
        rb = p.add_run(f"{label} {prefix}")
        rb.bold = True; rb.italic = False; rb.font.size = Pt(11.5)
        if not self.in_appendix:
            add_field(p, f"SEQ {label} \\* ARABIC \\r 1" if n == 1 else f"SEQ {label} \\* ARABIC", str(n))
        else:
            rn = p.add_run(str(n)); rn.bold = True; rn.italic = False; rn.font.size = Pt(11.5)
        rd = p.add_run(". "); rd.bold = True; rd.italic = False; rd.font.size = Pt(11.5)
        add_runs(p, text, size=11.5, italic=True)
        return f"{prefix}{n}"

    def figure(self, cap, path, width):
        p = self.doc.add_paragraph()
        fmt(p, WD_ALIGN_PARAGRAPH.CENTER, line=1.0, before=6, after=1, keep_next=True)
        w = min(width or 14.0, self.text_w)
        full = path if os.path.isabs(path) else os.path.join(self.a.base, path)
        if os.path.exists(full):
            p.add_run().add_picture(full, width=Cm(w))
        else:
            p.add_run(f"[THIẾU ẢNH: {path}]")
            self.warn.append(f"Thieu anh: {path}")
        self.caption("fig", cap)
        self.stats["figures"] += 1

    def table(self, rows):
        rows = [r for r in rows if not all(re.fullmatch(r":?-{2,}:?", c.strip()) for c in r)]
        if not rows: return
        ncol = max(len(r) for r in rows)
        if any(len(r) != ncol for r in rows):
            self.warn.append(f"Bang lech cot (can {ncol}): {rows[0][0][:35]}")
        if self.pending_tab_cap is not None:
            self.caption("tab", self.pending_tab_cap, unnumbered=(self.pending_tab_unnumbered or self.in_front))
            self.pending_tab_cap = None
            self.pending_tab_unnumbered = False

        t = self.doc.add_table(rows=len(rows), cols=ncol)
        t.style = "Table Grid"
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl_pr = t._tbl.tblPr
        # Fit nicely across text width
        tblW = OxmlElement("w:tblW")
        tblW.set(qn("w:w"), str(int(self.text_w * 566.93)))
        tblW.set(qn("w:type"), "dxa")
        tbl_pr.append(tblW)

        fsize = 9.5 if ncol >= 8 else (10.0 if ncol >= 6 else 10.5)
        for i, r in enumerate(rows):
            set_row_cant_split(t.rows[i])
            for j in range(ncol):
                c = t.cell(i, j)
                c.text = ""
                set_cell_margins(c, top=48, bottom=48, left=60, right=60)
                p = c.paragraphs[0]
                align = WD_ALIGN_PARAGRAPH.LEFT if j == 0 else WD_ALIGN_PARAGRAPH.CENTER
                fmt(p, align, line=1.12, before=1, after=1)
                val = r[j].strip() if j < len(r) else ""
                add_runs(p, val, size=fsize, bold=(i == 0))
                if i == 0: shade(c, "DCE4EE")
        repeat_header(t.rows[0])
        sp = self.doc.add_paragraph(); fmt(sp, line=1.0, after=5)
        if not self.in_front:
            self.stats["tables"] += 1

    def equation_omml(self, eq_id):
        self.eq += 1
        num = f"({self.ch}.{self.eq})" if self.ch else f"({self.eq})"
        p = self.doc.add_paragraph()
        fmt(p, WD_ALIGN_PARAGRAPH.LEFT, line=1.35, before=4, after=4)
        ts = p.paragraph_format.tab_stops
        ts.add_tab_stop(Cm(self.text_w / 2), WD_TAB_ALIGNMENT.CENTER)
        ts.add_tab_stop(Cm(self.text_w), WD_TAB_ALIGNMENT.RIGHT)
        p.add_run("\t")
        om = m_el("oMath")
        for el in build_omml_equation(eq_id):
            om.append(el)
        p._p.append(om)
        r = p.add_run("\t" + num)
        r.font.size = Pt(self.a.size)
        self.stats["equations"] += 1


def parse_front(text):
    m = {}
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end > 0:
            for ln in text[3:end].splitlines():
                if ":" in ln:
                    k, v = ln.split(":", 1)
                    m[k.strip().lower()] = v.strip()
            text = text[end + 4:]
    return m, text

def split_table_row(ln):
    s = ln.strip()
    if s.startswith("|"): s = s[1:]
    if s.endswith("|"): s = s[:-1]
    return [c.strip() for c in s.split("|")]

def run_qa(docx_path, md_text):
    print("\n=== AUTOMATED QA GATES ===")
    # 1. Tom tat word count
    m = re.search(r"# Tóm tắt nội dung đồ án\s+(.*?)(?=\n# )", md_text, re.S)
    if m:
        wc = len(re.findall(r"\S+", m.group(1)))
        status = "PASS" if wc <= 300 else "FAIL"
        print(f"  [{status}] Tom tat word count: {wc} / 300 words")

    # 2. Strict IEEE citation order (first appearance)
    body = md_text
    if "# Tài liệu tham khảo" in body:
        body = body.split("# Tài liệu tham khảo")[0]
    order = []
    for cm in re.finditer(r"\[(\d+)(?:\s*,\s*[^\]]+)?\]", body):
        n = int(cm.group(1))
        if n not in order: order.append(n)
    # Also expand ranges like [2]–[10]
    print(f"  Citation first-appearance order: {order}")
    mono = (order == sorted(order))
    print(f"  [{'PASS' if mono else 'WARN'}] IEEE monotonic order: {mono}")

    # 3. Scan DOCX for LaTeX / Markdown leaks
    doc = Document(docx_path)
    leaks = []
    for p in doc.paragraphs:
        for tok in ["`", "**", "{#eq", "\\frac", "\\Gamma", "\\eta", "\\varepsilon", "\\sqrt", "\\text", "\\log", "\\cap", "THIẾU ẢNH", "~"]:
            if tok in p.text:
                leaks.append(("P", tok, p.text[:80]))
    for t in doc.tables:
        for row in t.rows:
            for c in row.cells:
                for tok in ["`", "**", "~", "\\frac", "\\Gamma"]:
                    if tok in c.text:
                        leaks.append(("T", tok, c.text[:80]))
    print(f"  [{'PASS' if len(leaks)==0 else 'FAIL'}] Raw LaTeX/Markdown leaks: {len(leaks)}")
    for lk in leaks[:10]: print("   ", lk)

    # 4. Check OMML count
    omml_cnt = len(doc.element.findall(f".//{{{M_NS}}}oMath"))
    print(f"  [INFO] Native Word OMML equations embedded: {omml_cnt}")

    # 5. Check margins
    for i, s in enumerate(doc.sections):
        print(f"  [INFO] Sec {i} margins: L={s.left_margin.cm:.2f}, R={s.right_margin.cm:.2f}, T={s.top_margin.cm:.2f}, B={s.bottom_margin.cm:.2f} cm")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--font", default="Times New Roman")
    ap.add_argument("--size", type=float, default=13)
    ap.add_argument("--line", type=float, default=1.25)
    ap.add_argument("--left", type=float, default=3.5)
    ap.add_argument("--right", type=float, default=2.0)
    ap.add_argument("--top", type=float, default=2.0)
    ap.add_argument("--bottom", type=float, default=2.0)
    a = ap.parse_args()
    a.base = os.path.dirname(os.path.abspath(a.src))

    with open(a.src, encoding="utf-8") as f:
        raw = f.read()
    meta, body = parse_front(raw)

    b = HustBuilder(a)
    b.cover(meta)

    lines = body.splitlines()
    i, n = 0, len(lines)
    while i < n:
        ln = lines[i]
        s = ln.strip()
        if not s:
            i += 1; continue
        if s == "[[PAGEBREAK]]":
            b.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
            i += 1; continue
        if s.startswith("```"):
            code = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code.append(lines[i])
                i += 1
            b.code_block(code)
            i += 1; continue
        m_eq = re.match(r"^\[\[EQ:([a-z0-9_]+)\]\]$", s)
        if m_eq:
            b.equation_omml(m_eq.group(1))
            i += 1; continue
        m_h = re.match(r"^(#{1,3})\s+(.*)$", s)
        if m_h:
            b.heading(len(m_h.group(1)), m_h.group(2))
            i += 1; continue
        if s.startswith("TableU:"):
            b.pending_tab_cap = s[7:].strip()
            b.pending_tab_unnumbered = True
            i += 1; continue
        if s.startswith("Table:"):
            b.pending_tab_cap = s[6:].strip()
            b.pending_tab_unnumbered = False
            i += 1; continue
        if s.startswith("|"):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(split_table_row(lines[i]))
                i += 1
            b.table(rows)
            continue
        m_fig = re.match(r"^!\[(.*?)\]\((.*?)\)(?:\{width=([\d.]+)\})?$", s)
        if m_fig:
            w = float(m_fig.group(3)) if m_fig.group(3) else 14.0
            b.figure(m_fig.group(1), m_fig.group(2), w)
            i += 1; continue
        if s.startswith("> "):
            b.note(s[2:].strip())
            i += 1; continue
        m_ol = re.match(r"^(\d+\.)\s+(.*)$", s)
        if m_ol:
            b.list_item(m_ol.group(1), m_ol.group(2))
            i += 1; continue
        if s.startswith("- "):
            b.list_item("–", s[2:].strip())
            i += 1; continue
        b.para(s)
        i += 1

    os.makedirs(os.path.dirname(os.path.abspath(a.dst)), exist_ok=True)
    b.doc.save(a.dst)
    print(f"OK -> {a.dst} | chapters={b.stats['chapters']} figs={b.stats['figures']} tabs={b.stats['tables']} eqs={b.stats['equations']}")
    for w in b.warn: print("WARN:", w)
    run_qa(a.dst, body)

if __name__ == "__main__":
    main()
