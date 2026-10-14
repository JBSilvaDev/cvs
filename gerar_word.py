"""
Gerador de Currículos em formato Word (.docx) a partir de arquivo JSON.
Implementa fidelidade visual e estrutural aos 5 modelos HTML:
1. Clássico Corporativo (Navy & Red - Banner Escuro e Linhas de Destaque)
2. Executivo Elegante (Deep Blue & Amber - Tipografia Clássica, Timeline e Cards)
3. Minimalista Clean (Charcoal & Forest Green - Grade Assimétrica Nórdica)
4. Sidebar Duas Colunas (Dark Slate Sidebar à esquerda & Conteúdo Principal à direita)
5. Tech & Inovação (Índigo & Violeta - Banner Gradiente, Cards, Chips e Emojis)
"""

import json
import os
import sys
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import OxmlElement, parse_xml


def carregar_dados_json(caminho_json: str) -> dict:
    """Carrega os dados do currículo a partir do arquivo JSON."""
    try:
        with open(caminho_json, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"❌ Erro: Arquivo JSON não encontrado em '{caminho_json}'")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"❌ Erro ao decodificar JSON: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Erro inesperado ao ler o JSON: {e}")
        sys.exit(1)


# ==========================================================
# UTILITÁRIOS XML PARA FORMATAÇÃO AVANÇADA DE TABELAS / BOXES
# ==========================================================
def set_cell_background(cell, hex_color: str) -> None:
    """Aplica cor de fundo a uma célula de tabela Word."""
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)


def set_cell_margins(cell, top=120, bottom=120, left=150, right=150) -> None:
    """Define margens internas (padding) de uma célula de tabela em dxa."""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)


def set_cell_borders(cell, top=None, bottom=None, left=None, right=None) -> None:
    """Define bordas personalizadas para uma célula."""
    def border_tag(name, spec):
        if not spec or spec.get("val") == "none":
            return f'<w:{name} w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        return f'<w:{name} w:val="{spec.get("val", "single")}" w:sz="{spec.get("sz", "4")}" w:space="0" w:color="{spec.get("color", "auto")}"/>'

    borders_xml = f'''
        <w:tcBorders {nsdecls("w")}>
            {border_tag("top", top)}
            {border_tag("left", left)}
            {border_tag("bottom", bottom)}
            {border_tag("right", right)}
        </w:tcBorders>
    '''
    cell._tc.get_or_add_tcPr().append(parse_xml(borders_xml))


def remove_table_borders(table) -> None:
    """Remove todas as bordas padrão de uma tabela."""
    tblPr = table._tbl.tblPr
    tblBorders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="none" w:sz="0" w:space="0" w:color="auto"/>
            <w:left w:val="none" w:sz="0" w:space="0" w:color="auto"/>
            <w:bottom w:val="none" w:sz="0" w:space="0" w:color="auto"/>
            <w:right w:val="none" w:sz="0" w:space="0" w:color="auto"/>
            <w:insideH w:val="none" w:sz="0" w:space="0" w:color="auto"/>
            <w:insideV w:val="none" w:sz="0" w:space="0" w:color="auto"/>
        </w:tblBorders>
    ''')
    tblPr.append(tblBorders)


# ==========================================================
# MODELO 01: CLÁSSICO CORPORATIVO (Navy & Coral Red)
# ==========================================================
def gerar_modelo_01(dados: dict, output_path: str) -> None:
    doc = Document()
    for s in doc.sections:
        s.top_margin = Inches(0.4)
        s.bottom_margin = Inches(0.4)
        s.left_margin = Inches(0.6)
        s.right_margin = Inches(0.6)

    c_navy = RGBColor(44, 62, 80)      # #2c3e50
    c_coral = RGBColor(231, 76, 60)    # #e74c3c
    c_gray = RGBColor(127, 140, 141)   # #7f8c8d
    c_white = RGBColor(255, 255, 255)
    c_dark = RGBColor(51, 51, 51)

    candidato = dados.get("candidato", {})

    # Banner Header Azul Marinho com Borda Inferior Coral
    tbl_h = doc.add_table(rows=1, cols=1)
    tbl_h.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell_h = tbl_h.cell(0, 0)
    cell_h.width = Inches(7.3)
    set_cell_background(cell_h, "2C3E50")
    set_cell_margins(cell_h, top=240, bottom=200, left=200, right=200)
    set_cell_borders(cell_h, bottom={"val": "single", "sz": "24", "color": "E74C3C"})

    p_name = cell_h.paragraphs[0]
    p_name.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_name.paragraph_format.space_after = Pt(4)
    r_name = p_name.add_run(candidato.get("nome", "").upper())
    r_name.font.size = Pt(22)
    r_name.font.bold = True
    r_name.font.color.rgb = c_white

    info = [candidato.get("email"), candidato.get("telefone"), candidato.get("localidade"), candidato.get("nacionalidade")]
    p_ct = cell_h.add_paragraph("  •  ".join(filter(None, info)))
    p_ct.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_ct.paragraph_format.space_after = Pt(0)
    p_ct.runs[0].font.size = Pt(9.5)
    p_ct.runs[0].font.color.rgb = RGBColor(236, 240, 241)

    def add_section_header(titulo):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        pPr = p._element.get_or_add_pPr()
        pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="18" w:space="1" w:color="E74C3C"/></w:pBdr>')
        pPr.append(pBdr)
        r = p.add_run(titulo.upper())
        r.font.size = Pt(11.5)
        r.font.bold = True
        r.font.color.rgb = c_navy

    # Objetivo
    if dados.get("objetivo"):
        add_section_header("Objetivo")
        tbl_o = doc.add_table(rows=1, cols=1)
        tbl_o.alignment = WD_TABLE_ALIGNMENT.CENTER
        c_o = tbl_o.cell(0, 0)
        c_o.width = Inches(7.3)
        set_cell_background(c_o, "F9F9F9")
        set_cell_margins(c_o, top=140, bottom=140, left=160, right=160)
        set_cell_borders(c_o, left={"val": "single", "sz": "24", "color": "E74C3C"})
        po = c_o.paragraphs[0]
        po.paragraph_format.space_after = Pt(0)
        ro = po.add_run(dados["objetivo"])
        ro.font.size = Pt(9.5)
        ro.font.italic = True
        ro.font.color.rgb = c_dark

    # Experiência Profissional
    if dados.get("experiencias"):
        add_section_header("Experiência Profissional")
        for exp in dados["experiencias"]:
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(1)
            rc = p.add_run(exp.get("cargo", ""))
            rc.font.bold = True
            rc.font.size = Pt(11)
            rc.font.color.rgb = c_navy

            if exp.get("periodo"):
                rd = p.add_run(f"  |  {exp['periodo']}")
                rd.font.size = Pt(9.5)
                rd.font.bold = True
                rd.font.color.rgb = c_coral

            if exp.get("empresa"):
                pe = doc.add_paragraph(exp["empresa"])
                pe.paragraph_format.space_after = Pt(3)
                pe.runs[0].font.size = Pt(9.5)
                pe.runs[0].font.color.rgb = c_gray

            if exp.get("descricao"):
                pd = doc.add_paragraph(exp["descricao"])
                pd.paragraph_format.space_after = Pt(3)
                pd.paragraph_format.left_indent = Inches(0.15)
                pd.runs[0].font.size = Pt(9.5)

            for act in exp.get("atividades", []):
                pa = doc.add_paragraph(f"▸  {act}")
                pa.paragraph_format.left_indent = Inches(0.25)
                pa.paragraph_format.space_after = Pt(2)
                pa.runs[0].font.size = Pt(9)
                pa.runs[0].font.color.rgb = c_dark

    # Educação & Cursos
    if dados.get("educacao") or dados.get("cursos_certificados"):
        add_section_header("Educação & Certificados")
        for edu in dados.get("educacao", []):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(1)
            rc = p.add_run(edu.get("curso", ""))
            rc.font.bold = True
            rc.font.size = Pt(10.5)
            rc.font.color.rgb = c_navy
            if edu.get("periodo"):
                rd = p.add_run(f"  ({edu['periodo']})")
                rd.font.size = Pt(9)
                rd.font.color.rgb = c_coral
            if edu.get("instituicao"):
                pi = doc.add_paragraph(edu["instituicao"])
                pi.paragraph_format.space_after = Pt(4)
                pi.runs[0].font.size = Pt(9.5)
                pi.runs[0].font.color.rgb = c_gray

        for cert in dados.get("cursos_certificados", []):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(1)
            rc = p.add_run(cert.get("titulo", ""))
            rc.font.bold = True
            rc.font.size = Pt(10.5)
            rc.font.color.rgb = c_navy
            if cert.get("periodo"):
                rd = p.add_run(f"  [{cert['periodo']}]")
                rd.font.size = Pt(9)
                rd.font.color.rgb = c_coral
            if cert.get("instituicao"):
                pi = doc.add_paragraph(cert["instituicao"])
                pi.paragraph_format.space_after = Pt(2)
                pi.runs[0].font.size = Pt(9.5)
                pi.runs[0].font.color.rgb = c_gray
            if cert.get("descricao"):
                pd = doc.add_paragraph(cert["descricao"])
                pd.paragraph_format.space_after = Pt(4)
                pd.paragraph_format.left_indent = Inches(0.15)
                pd.runs[0].font.size = Pt(9)

    # Habilidades em Caixas
    if dados.get("habilidades"):
        add_section_header("Habilidades")
        tbl_hab = doc.add_table(rows=0, cols=2)
        tbl_hab.alignment = WD_TABLE_ALIGNMENT.CENTER
        remove_table_borders(tbl_hab)
        habs = dados["habilidades"]
        for i in range(0, len(habs), 2):
            row = tbl_hab.add_row()
            for col_idx in range(2):
                if i + col_idx < len(habs):
                    cell = row.cells[col_idx]
                    cell.width = Inches(3.6)
                    set_cell_background(cell, "F9F9F9")
                    set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
                    set_cell_borders(cell, left={"val": "single", "sz": "18", "color": "E74C3C"})
                    p = cell.paragraphs[0]
                    p.paragraph_format.space_after = Pt(0)
                    r = p.add_run(f"✓  {habs[i + col_idx]}")
                    r.font.size = Pt(9)
                    r.font.bold = True
                    r.font.color.rgb = c_navy

    doc.save(output_path)
    print(f"✅ [Modelo 01 - Clássico] sincronizado e gerado em: {output_path}")


# ==========================================================
# MODELO 02: EXECUTIVO ELEGANTE (Deep Blue & Amber)
# ==========================================================
def gerar_modelo_02(dados: dict, output_path: str) -> None:
    doc = Document()
    for s in doc.sections:
        s.top_margin = Inches(0.5)
        s.bottom_margin = Inches(0.5)
        s.left_margin = Inches(0.65)
        s.right_margin = Inches(0.65)

    c_blue = RGBColor(26, 54, 93)      # #1A365D
    c_amber = RGBColor(192, 86, 33)    # #C05621
    c_dark = RGBColor(45, 55, 72)      # #2D3748
    c_gray = RGBColor(113, 128, 150)   # #718096

    candidato = dados.get("candidato", {})

    # Top Border Decorativo
    p_top = doc.add_paragraph()
    p_top.paragraph_format.space_after = Pt(4)
    pPr = p_top._element.get_or_add_pPr()
    pPr.append(parse_xml(f'<w:pBdr {nsdecls("w")}><w:top w:val="single" w:sz="36" w:space="1" w:color="1A365D"/></w:pBdr>'))

    # Header
    p_name = doc.add_paragraph()
    p_name.paragraph_format.space_before = Pt(6)
    p_name.paragraph_format.space_after = Pt(2)
    r_name = p_name.add_run(candidato.get("nome", "").upper())
    r_name.font.size = Pt(22)
    r_name.font.bold = True
    r_name.font.color.rgb = c_blue

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(6)
    r_sub = p_sub.add_run("PROFISSIONAL DE OPERAÇÕES & SEGURANÇA")
    r_sub.font.size = Pt(10)
    r_sub.font.bold = True
    r_sub.font.color.rgb = c_amber

    info = [
        f"✉ {candidato.get('email')}" if candidato.get('email') else None,
        f"☎ {candidato.get('telefone')}" if candidato.get('telefone') else None,
        f"📍 {candidato.get('localidade')}" if candidato.get('localidade') else None,
        f"🏳 {candidato.get('nacionalidade')}" if candidato.get('nacionalidade') else None
    ]
    p_ct = doc.add_paragraph("   ".join(filter(None, info)))
    p_ct.paragraph_format.space_after = Pt(10)
    p_ct.runs[0].font.size = Pt(9.5)
    p_ct.runs[0].font.color.rgb = c_gray
    p_ct._element.get_or_add_pPr().append(parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="dashed" w:sz="6" w:space="4" w:color="CBD5E0"/></w:pBdr>'))

    def add_exec_header(titulo):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        p._element.get_or_add_pPr().append(parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="2" w:color="C05621"/></w:pBdr>'))
        r = p.add_run(titulo.upper())
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = c_blue

    # Objetivo
    if dados.get("objetivo"):
        add_exec_header("Objetivo Profissional")
        tbl_o = doc.add_table(rows=1, cols=1)
        tbl_o.alignment = WD_TABLE_ALIGNMENT.CENTER
        c_o = tbl_o.cell(0, 0)
        c_o.width = Inches(7.2)
        set_cell_background(c_o, "F7FAFC")
        set_cell_margins(c_o, top=140, bottom=140, left=160, right=160)
        set_cell_borders(c_o, left={"val": "single", "sz": "24", "color": "1A365D"})
        po = c_o.paragraphs[0]
        po.paragraph_format.space_after = Pt(0)
        ro = po.add_run(dados["objetivo"])
        ro.font.size = Pt(9.5)
        ro.font.color.rgb = c_dark

    # Experiência com Timeline
    if dados.get("experiencias"):
        add_exec_header("Experiência Profissional")
        for exp in dados["experiencias"]:
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(1)
            rc = p.add_run(f"●  {exp.get('cargo', '')}")
            rc.font.bold = True
            rc.font.size = Pt(11)
            rc.font.color.rgb = c_blue

            if exp.get("periodo"):
                rp = p.add_run(f"   [{exp['periodo']}]")
                rp.font.size = Pt(9)
                rp.font.bold = True
                rp.font.color.rgb = c_amber

            if exp.get("empresa"):
                pe = doc.add_paragraph(exp["empresa"])
                pe.paragraph_format.space_after = Pt(3)
                pe.paragraph_format.left_indent = Inches(0.2)
                pe.runs[0].font.size = Pt(9.5)
                pe.runs[0].font.bold = True
                pe.runs[0].font.color.rgb = c_dark

            if exp.get("descricao"):
                pd = doc.add_paragraph(exp["descricao"])
                pd.paragraph_format.space_after = Pt(3)
                pd.paragraph_format.left_indent = Inches(0.2)
                pd.runs[0].font.size = Pt(9.5)

            for act in exp.get("atividades", []):
                pa = doc.add_paragraph(f"■  {act}")
                pa.paragraph_format.left_indent = Inches(0.35)
                pa.paragraph_format.space_after = Pt(2)
                pa.runs[0].font.size = Pt(9)
                pa.runs[0].font.color.rgb = c_dark

    # Formação & Cursos em Cards
    if dados.get("educacao") or dados.get("cursos_certificados"):
        add_exec_header("Formação Acadêmica & Cursos")
        tbl_cards = doc.add_table(rows=0, cols=2)
        tbl_cards.alignment = WD_TABLE_ALIGNMENT.CENTER
        remove_table_borders(tbl_cards)

        todos_itens = []
        for edu in dados.get("educacao", []):
            todos_itens.append((edu.get("curso"), edu.get("periodo"), edu.get("instituicao"), ""))
        for cert in dados.get("cursos_certificados", []):
            todos_itens.append((cert.get("titulo"), cert.get("periodo"), cert.get("instituicao"), cert.get("descricao", "")))

        for i in range(0, len(todos_itens), 2):
            row = tbl_cards.add_row()
            for col_idx in range(2):
                if i + col_idx < len(todos_itens):
                    titulo, periodo, inst, desc = todos_itens[i + col_idx]
                    cell = row.cells[col_idx]
                    cell.width = Inches(3.55)
                    set_cell_background(cell, "F8FAFC")
                    set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
                    set_cell_borders(cell, top={"val": "single", "sz": "4", "color": "E2E8F0"},
                                           bottom={"val": "single", "sz": "4", "color": "E2E8F0"},
                                           left={"val": "single", "sz": "4", "color": "E2E8F0"},
                                           right={"val": "single", "sz": "4", "color": "E2E8F0"})
                    p = cell.paragraphs[0]
                    p.paragraph_format.space_after = Pt(1)
                    rt = p.add_run(titulo)
                    rt.font.bold = True
                    rt.font.size = Pt(9.5)
                    rt.font.color.rgb = c_blue

                    if periodo:
                        p_dt = cell.add_paragraph(periodo)
                        p_dt.paragraph_format.space_after = Pt(1)
                        p_dt.runs[0].font.size = Pt(8.5)
                        p_dt.runs[0].font.bold = True
                        p_dt.runs[0].font.color.rgb = c_amber

                    if inst:
                        p_in = cell.add_paragraph(inst)
                        p_in.paragraph_format.space_after = Pt(2)
                        p_in.runs[0].font.size = Pt(9)
                        p_in.runs[0].font.color.rgb = c_gray

                    if desc:
                        p_de = cell.add_paragraph(desc)
                        p_de.paragraph_format.space_after = Pt(0)
                        p_de.runs[0].font.size = Pt(8.5)
                        p_de.runs[0].font.color.rgb = c_dark

    # Habilidades em Badges
    if dados.get("habilidades"):
        add_exec_header("Competências & Habilidades")
        p_hab = doc.add_paragraph("   |   ".join(dados["habilidades"]))
        p_hab.paragraph_format.space_before = Pt(4)
        p_hab.paragraph_format.space_after = Pt(8)
        p_hab.runs[0].font.size = Pt(9.5)
        p_hab.runs[0].font.bold = True
        p_hab.runs[0].font.color.rgb = c_blue

    doc.save(output_path)
    print(f"✅ [Modelo 02 - Executivo] sincronizado e gerado em: {output_path}")


# ==========================================================
# MODELO 03: MINIMALISTA CLEAN (Charcoal & Forest Green)
# ==========================================================
def gerar_modelo_03(dados: dict, output_path: str) -> None:
    doc = Document()
    for s in doc.sections:
        s.top_margin = Inches(0.5)
        s.bottom_margin = Inches(0.5)
        s.left_margin = Inches(0.65)
        s.right_margin = Inches(0.65)

    c_black = RGBColor(17, 24, 39)     # #111827
    c_green = RGBColor(5, 150, 105)    # #059669
    c_gray = RGBColor(107, 114, 128)   # #6B7280
    c_label = RGBColor(156, 163, 175)  # #9CA3AF
    c_dark = RGBColor(55, 65, 81)

    candidato = dados.get("candidato", {})

    # Header Minimalista
    p_name = doc.add_paragraph()
    p_name.paragraph_format.space_after = Pt(1)
    r_name = p_name.add_run(candidato.get("nome", ""))
    r_name.font.size = Pt(24)
    r_name.font.bold = True
    r_name.font.color.rgb = c_black

    p_tag = doc.add_paragraph("AUXILIAR DE PRODUÇÃO & OPERAÇÕES")
    p_tag.paragraph_format.space_after = Pt(6)
    p_tag.runs[0].font.size = Pt(10)
    p_tag.runs[0].font.bold = True
    p_tag.runs[0].font.color.rgb = c_green

    info = [candidato.get("email"), candidato.get("telefone"), candidato.get("localidade"), candidato.get("nacionalidade")]
    p_ct = doc.add_paragraph("   /   ".join(filter(None, info)))
    p_ct.paragraph_format.space_after = Pt(12)
    p_ct.runs[0].font.size = Pt(9.5)
    p_ct.runs[0].font.color.rgb = c_gray
    p_ct._element.get_or_add_pPr().append(parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="6" w:space="6" w:color="E5E7EB"/></w:pBdr>'))

    def add_minimal_section(titulo_label: str):
        tbl = doc.add_table(rows=1, cols=2)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        remove_table_borders(tbl)
        c_left = tbl.cell(0, 0)
        c_right = tbl.cell(0, 1)
        c_left.width = Inches(1.5)
        c_right.width = Inches(5.7)
        set_cell_margins(c_left, top=60, bottom=60, left=40, right=60)
        set_cell_margins(c_right, top=60, bottom=60, left=60, right=40)

        p_lbl = c_left.paragraphs[0]
        p_lbl.paragraph_format.space_before = Pt(2)
        r_lbl = p_lbl.add_run(titulo_label.upper())
        r_lbl.font.size = Pt(9.5)
        r_lbl.font.bold = True
        r_lbl.font.color.rgb = c_label
        return c_right

    # Objetivo
    if dados.get("objetivo"):
        c_r = add_minimal_section("Objetivo")
        p = c_r.paragraphs[0]
        p.paragraph_format.space_after = Pt(8)
        r = p.add_run(dados["objetivo"])
        r.font.size = Pt(9.5)
        r.font.color.rgb = c_dark

    # Experiência
    if dados.get("experiencias"):
        c_r = add_minimal_section("Experiência")
        for i, exp in enumerate(dados["experiencias"]):
            p = c_r.paragraphs[0] if i == 0 else c_r.add_paragraph()
            p.paragraph_format.space_before = Pt(0 if i == 0 else 6)
            p.paragraph_format.space_after = Pt(1)
            rc = p.add_run(exp.get("cargo", ""))
            rc.font.bold = True
            rc.font.size = Pt(10.5)
            rc.font.color.rgb = c_black

            if exp.get("periodo"):
                rp = p.add_run(f"   –   {exp['periodo']}")
                rp.font.size = Pt(9)
                rp.font.color.rgb = c_gray

            if exp.get("empresa"):
                pe = c_r.add_paragraph(exp["empresa"])
                pe.paragraph_format.space_after = Pt(2)
                pe.runs[0].font.size = Pt(9.5)
                pe.runs[0].font.color.rgb = c_green

            if exp.get("descricao"):
                pd = c_r.add_paragraph(exp["descricao"])
                pd.paragraph_format.space_after = Pt(3)
                pd.runs[0].font.size = Pt(9)
                pd.runs[0].font.color.rgb = c_dark

            for act in exp.get("atividades", []):
                pa = c_r.add_paragraph(f"–  {act}")
                pa.paragraph_format.left_indent = Inches(0.15)
                pa.paragraph_format.space_after = Pt(2)
                pa.runs[0].font.size = Pt(8.5)
                pa.runs[0].font.color.rgb = c_dark

    # Educação
    if dados.get("educacao"):
        c_r = add_minimal_section("Educação")
        for i, edu in enumerate(dados["educacao"]):
            p = c_r.paragraphs[0] if i == 0 else c_r.add_paragraph()
            p.paragraph_format.space_before = Pt(0 if i == 0 else 4)
            p.paragraph_format.space_after = Pt(1)
            rc = p.add_run(edu.get("curso", ""))
            rc.font.bold = True
            rc.font.size = Pt(10)
            rc.font.color.rgb = c_black

            if edu.get("periodo"):
                rp = p.add_run(f"   ({edu['periodo']})")
                rp.font.size = Pt(8.5)
                rp.font.color.rgb = c_gray

            if edu.get("instituicao"):
                pi = c_r.add_paragraph(edu["instituicao"])
                pi.paragraph_format.space_after = Pt(4)
                pi.runs[0].font.size = Pt(9)
                pi.runs[0].font.color.rgb = c_green

    # Certificados
    if dados.get("cursos_certificados"):
        c_r = add_minimal_section("Certificados")
        for i, cert in enumerate(dados["cursos_certificados"]):
            p = c_r.paragraphs[0] if i == 0 else c_r.add_paragraph()
            p.paragraph_format.space_before = Pt(0 if i == 0 else 4)
            p.paragraph_format.space_after = Pt(1)
            rc = p.add_run(cert.get("titulo", ""))
            rc.font.bold = True
            rc.font.size = Pt(10)
            rc.font.color.rgb = c_black

            if cert.get("periodo"):
                rp = p.add_run(f"   –   {cert['periodo']}")
                rp.font.size = Pt(8.5)
                rp.font.color.rgb = c_gray

            if cert.get("instituicao"):
                pi = c_r.add_paragraph(cert["instituicao"])
                pi.paragraph_format.space_after = Pt(2)
                pi.runs[0].font.size = Pt(9)
                pi.runs[0].font.color.rgb = c_green

            if cert.get("descricao"):
                pd = c_r.add_paragraph(cert["descricao"])
                pd.paragraph_format.space_after = Pt(4)
                pd.runs[0].font.size = Pt(8.5)
                pd.runs[0].font.color.rgb = c_dark

    # Competências
    if dados.get("habilidades"):
        c_r = add_minimal_section("Competências")
        p = c_r.paragraphs[0]
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run("   •   ".join(dados["habilidades"]))
        r.font.size = Pt(9)
        r.font.color.rgb = c_dark

    doc.save(output_path)
    print(f"✅ [Modelo 03 - Minimalista] sincronizado e gerado em: {output_path}")


# ==========================================================
# MODELO 04: SIDEBAR DUAS COLUNAS (Word Table Layout)
# ==========================================================
def gerar_modelo_04(dados: dict, output_path: str) -> None:
    doc = Document()
    for s in doc.sections:
        s.top_margin = Inches(0.3)
        s.bottom_margin = Inches(0.3)
        s.left_margin = Inches(0.35)
        s.right_margin = Inches(0.35)

    candidato = dados.get("candidato", {})
    c_white = RGBColor(255, 255, 255)
    c_cyan = RGBColor(56, 189, 248)    # #38BDF8
    c_muted = RGBColor(203, 213, 225)  # #CBD5E1
    c_dark = RGBColor(15, 23, 42)      # #0F172A
    c_blue = RGBColor(2, 132, 199)     # #0284C7
    c_gray = RGBColor(100, 116, 139)   # #64748B

    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    remove_table_borders(table)

    cell_left = table.cell(0, 0)
    cell_right = table.cell(0, 1)

    cell_left.width = Inches(2.6)
    cell_right.width = Inches(4.9)

    set_cell_background(cell_left, "1E293B")
    set_cell_margins(cell_left, top=200, bottom=200, left=180, right=180)
    set_cell_margins(cell_right, top=200, bottom=200, left=220, right=180)

    # --- SIDEBAR (ESQUERDA) ---
    p_avatar = cell_left.paragraphs[0]
    p_avatar.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_avatar.paragraph_format.space_after = Pt(14)
    r_av = p_avatar.add_run("● CS ●")
    r_av.font.size = Pt(18)
    r_av.font.bold = True
    r_av.font.color.rgb = c_cyan

    def add_sb_title(titulo):
        p = cell_left.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(6)
        p._element.get_or_add_pPr().append(parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="6" w:space="3" w:color="334155"/></w:pBdr>'))
        r = p.add_run(titulo.upper())
        r.font.size = Pt(10)
        r.font.bold = True
        r.font.color.rgb = c_cyan

    # Contato
    add_sb_title("Contato")
    for item, label in [
        (candidato.get("email"), "E-mail"),
        (candidato.get("telefone"), "Telefone"),
        (candidato.get("localidade"), "Localização"),
        (candidato.get("nacionalidade"), "Nacionalidade")
    ]:
        if item:
            p_lbl = cell_left.add_paragraph()
            p_lbl.paragraph_format.space_before = Pt(3)
            p_lbl.paragraph_format.space_after = Pt(0)
            rl = p_lbl.add_run(label)
            rl.font.size = Pt(8)
            rl.font.bold = True
            rl.font.color.rgb = RGBColor(148, 163, 184)

            p_val = cell_left.add_paragraph(item)
            p_val.paragraph_format.space_after = Pt(4)
            p_val.runs[0].font.size = Pt(9)
            p_val.runs[0].font.color.rgb = c_white

    # Habilidades na Sidebar
    if dados.get("habilidades"):
        add_sb_title("Habilidades")
        for h in dados["habilidades"]:
            ph = cell_left.add_paragraph(f"▸  {h}")
            ph.paragraph_format.space_after = Pt(3)
            ph.runs[0].font.size = Pt(8.5)
            ph.runs[0].font.color.rgb = c_muted

    # Educação na Sidebar
    if dados.get("educacao"):
        add_sb_title("Educação")
        for edu in dados["educacao"]:
            pe = cell_left.add_paragraph(edu.get("curso", ""))
            pe.paragraph_format.space_after = Pt(1)
            pe.runs[0].font.bold = True
            pe.runs[0].font.size = Pt(9)
            pe.runs[0].font.color.rgb = c_white

            if edu.get("instituicao"):
                pi = cell_left.add_paragraph(edu["instituicao"])
                pi.paragraph_format.space_after = Pt(4)
                pi.runs[0].font.size = Pt(8)
                pi.runs[0].font.color.rgb = RGBColor(148, 163, 184)

    # Certificações na Sidebar
    if dados.get("cursos_certificados"):
        add_sb_title("Certificações")
        for cert in dados["cursos_certificados"]:
            pc = cell_left.add_paragraph(cert.get("titulo", ""))
            pc.paragraph_format.space_after = Pt(1)
            pc.runs[0].font.bold = True
            pc.runs[0].font.size = Pt(9)
            pc.runs[0].font.color.rgb = c_white

            if cert.get("instituicao"):
                pi = cell_left.add_paragraph(cert["instituicao"])
                pi.paragraph_format.space_after = Pt(4)
                pi.runs[0].font.size = Pt(8)
                pi.runs[0].font.color.rgb = RGBColor(148, 163, 184)

    # --- CONTEÚDO PRINCIPAL (DIREITA) ---
    p_name = cell_right.paragraphs[0]
    p_name.paragraph_format.space_after = Pt(2)
    r_name = p_name.add_run(candidato.get("nome", "").upper())
    r_name.font.size = Pt(20)
    r_name.font.bold = True
    r_name.font.color.rgb = c_dark

    p_sub = cell_right.add_paragraph("OPERAÇÕES INDUSTRIAIS & SEGURANÇA")
    p_sub.paragraph_format.space_after = Pt(10)
    p_sub.runs[0].font.size = Pt(9.5)
    p_sub.runs[0].font.bold = True
    p_sub.runs[0].font.color.rgb = c_blue
    p_sub._element.get_or_add_pPr().append(parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="4" w:color="E2E8F0"/></w:pBdr>'))

    def add_main_title(titulo):
        p = cell_right.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
        p._element.get_or_add_pPr().append(parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="8" w:space="2" w:color="E2E8F0"/></w:pBdr>'))
        r = p.add_run(titulo.upper())
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = c_dark

    # Objetivo
    if dados.get("objetivo"):
        add_main_title("Objetivo")
        po = cell_right.add_paragraph(dados["objetivo"])
        po.paragraph_format.space_after = Pt(8)
        po.runs[0].font.size = Pt(9.5)
        po.runs[0].font.color.rgb = RGBColor(71, 85, 105)

    # Experiência
    if dados.get("experiencias"):
        add_main_title("Experiência Profissional")
        for exp in dados["experiencias"]:
            p = cell_right.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(1)
            rc = p.add_run(exp.get("cargo", ""))
            rc.font.bold = True
            rc.font.size = Pt(10.5)
            rc.font.color.rgb = c_dark

            if exp.get("periodo"):
                rp = p.add_run(f"   |   {exp['periodo']}")
                rp.font.size = Pt(9)
                rp.font.bold = True
                rp.font.color.rgb = c_blue

            if exp.get("empresa"):
                pem = cell_right.add_paragraph(exp["empresa"])
                pem.paragraph_format.space_after = Pt(3)
                pem.runs[0].font.size = Pt(9.5)
                pem.runs[0].font.color.rgb = c_gray

            if exp.get("descricao"):
                pd = cell_right.add_paragraph(exp["descricao"])
                pd.paragraph_format.space_after = Pt(3)
                pd.runs[0].font.size = Pt(9)

            for act in exp.get("atividades", []):
                pact = cell_right.add_paragraph(f"•  {act}")
                pact.paragraph_format.left_indent = Inches(0.15)
                pact.paragraph_format.space_after = Pt(2)
                pact.runs[0].font.size = Pt(8.5)

    doc.save(output_path)
    print(f"✅ [Modelo 04 - Sidebar] sincronizado e gerado em: {output_path}")


# ==========================================================
# MODELO 05: TECH & INOVAÇÃO (Indigo & Modern Violet)
# ==========================================================
def gerar_modelo_05(dados: dict, output_path: str) -> None:
    doc = Document()
    for s in doc.sections:
        s.top_margin = Inches(0.4)
        s.bottom_margin = Inches(0.4)
        s.left_margin = Inches(0.55)
        s.right_margin = Inches(0.55)

    c_indigo = RGBColor(79, 70, 229)   # #4F46E5
    c_violet = RGBColor(124, 58, 237)  # #7C3AED
    c_white = RGBColor(255, 255, 255)
    c_dark = RGBColor(15, 23, 42)      # #0F172A
    c_gray = RGBColor(100, 116, 139)   # #64748B
    c_slate = RGBColor(71, 85, 105)    # #475569

    candidato = dados.get("candidato", {})

    # Banner Header Moderno em Caixa Roxa/Índigo com Chips de Contato
    tbl_banner = doc.add_table(rows=1, cols=1)
    tbl_banner.alignment = WD_TABLE_ALIGNMENT.CENTER
    c_ban = tbl_banner.cell(0, 0)
    c_ban.width = Inches(7.4)
    set_cell_background(c_ban, "4F46E5")
    set_cell_margins(c_ban, top=240, bottom=220, left=240, right=240)
    set_cell_borders(c_ban)

    p_h = c_ban.paragraphs[0]
    p_h.paragraph_format.space_after = Pt(2)
    hr = p_h.add_run(candidato.get("nome", "").upper())
    hr.font.size = Pt(22)
    hr.font.bold = True
    hr.font.color.rgb = c_white

    p_tag = c_ban.add_paragraph("AUXILIAR DE PRODUÇÃO • OPERAÇÕES INDUSTRIAIS & LOGÍSTICA")
    p_tag.paragraph_format.space_after = Pt(10)
    p_tag.runs[0].font.size = Pt(10)
    p_tag.runs[0].font.color.rgb = RGBColor(224, 231, 255)

    info = [
        f"📧 {candidato.get('email')}" if candidato.get('email') else None,
        f"📱 {candidato.get('telefone')}" if candidato.get('telefone') else None,
        f"📍 {candidato.get('localidade')}" if candidato.get('localidade') else None,
        f"🌐 {candidato.get('nacionalidade')}" if candidato.get('nacionalidade') else None
    ]
    p_ct = c_ban.add_paragraph("    ".join(filter(None, info)))
    p_ct.paragraph_format.space_after = Pt(0)
    p_ct.runs[0].font.size = Pt(9)
    p_ct.runs[0].font.bold = True
    p_ct.runs[0].font.color.rgb = c_white

    def add_tech_section_header(icone: str, titulo: str):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(f"{icone}  {titulo.upper()}")
        r.font.size = Pt(11.5)
        r.font.bold = True
        r.font.color.rgb = c_indigo

    # Objetivo em Card
    if dados.get("objetivo"):
        add_tech_section_header("🎯", "Objetivo Profissional")
        tbl_o = doc.add_table(rows=1, cols=1)
        tbl_o.alignment = WD_TABLE_ALIGNMENT.CENTER
        c_o = tbl_o.cell(0, 0)
        c_o.width = Inches(7.4)
        set_cell_background(c_o, "F8FAFC")
        set_cell_margins(c_o, top=140, bottom=140, left=160, right=160)
        set_cell_borders(c_o, left={"val": "single", "sz": "24", "color": "4F46E5"},
                              top={"val": "single", "sz": "4", "color": "E2E8F0"},
                              bottom={"val": "single", "sz": "4", "color": "E2E8F0"},
                              right={"val": "single", "sz": "4", "color": "E2E8F0"})
        po = c_o.paragraphs[0]
        po.paragraph_format.space_after = Pt(0)
        ro = po.add_run(dados["objetivo"])
        ro.font.size = Pt(9.5)
        ro.font.color.rgb = c_slate

    # Experiência em Timeline de Cards
    if dados.get("experiencias"):
        add_tech_section_header("💼", "Experiência Profissional")
        for exp in dados["experiencias"]:
            tbl_exp = doc.add_table(rows=1, cols=1)
            tbl_exp.alignment = WD_TABLE_ALIGNMENT.CENTER
            c_e = tbl_exp.cell(0, 0)
            c_e.width = Inches(7.4)
            set_cell_background(c_e, "FFFFFF")
            set_cell_margins(c_e, top=120, bottom=120, left=160, right=160)
            set_cell_borders(c_e, top={"val": "single", "sz": "6", "color": "E2E8F0"},
                                  bottom={"val": "single", "sz": "6", "color": "E2E8F0"},
                                  left={"val": "single", "sz": "6", "color": "E2E8F0"},
                                  right={"val": "single", "sz": "6", "color": "E2E8F0"})

            p = c_e.paragraphs[0]
            p.paragraph_format.space_after = Pt(1)
            rc = p.add_run(exp.get("cargo", ""))
            rc.font.bold = True
            rc.font.size = Pt(11)
            rc.font.color.rgb = c_dark

            if exp.get("periodo"):
                rp = p.add_run(f"   [{exp['periodo']}]")
                rp.font.size = Pt(9)
                rp.font.bold = True
                rp.font.color.rgb = c_indigo

            if exp.get("empresa"):
                pe = c_e.add_paragraph(exp["empresa"])
                pe.paragraph_format.space_after = Pt(3)
                pe.runs[0].font.size = Pt(9.5)
                pe.runs[0].font.color.rgb = c_gray

            if exp.get("descricao"):
                pd = c_e.add_paragraph(exp["descricao"])
                pd.paragraph_format.space_after = Pt(3)
                pd.runs[0].font.size = Pt(9)
                pd.runs[0].font.color.rgb = c_slate

            for act in exp.get("atividades", []):
                pa = c_e.add_paragraph(f"✓  {act}")
                pa.paragraph_format.left_indent = Inches(0.15)
                pa.paragraph_format.space_after = Pt(2)
                pa.runs[0].font.size = Pt(8.5)
                pa.runs[0].font.color.rgb = c_dark

            # Espaço entre cards
            p_sep = doc.add_paragraph()
            p_sep.paragraph_format.space_before = Pt(0)
            p_sep.paragraph_format.space_after = Pt(2)

    # Formação & Cursos em Grade de 2 Colunas
    if dados.get("educacao") or dados.get("cursos_certificados"):
        add_tech_section_header("🎓", "Formação & Certificações")
        tbl_info = doc.add_table(rows=0, cols=2)
        tbl_info.alignment = WD_TABLE_ALIGNMENT.CENTER
        remove_table_borders(tbl_info)

        cards_data = []
        for edu in dados.get("educacao", []):
            cards_data.append((edu.get("curso"), edu.get("periodo"), edu.get("instituicao"), ""))
        for cert in dados.get("cursos_certificados", []):
            cards_data.append((cert.get("titulo"), cert.get("periodo"), cert.get("instituicao"), cert.get("descricao", "")))

        for i in range(0, len(cards_data), 2):
            row = tbl_info.add_row()
            for col_idx in range(2):
                if i + col_idx < len(cards_data):
                    titulo, periodo, inst, desc = cards_data[i + col_idx]
                    cell = row.cells[col_idx]
                    cell.width = Inches(3.65)
                    set_cell_background(cell, "F8FAFC")
                    set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
                    set_cell_borders(cell, top={"val": "single", "sz": "4", "color": "E2E8F0"},
                                           bottom={"val": "single", "sz": "4", "color": "E2E8F0"},
                                           left={"val": "single", "sz": "4", "color": "E2E8F0"},
                                           right={"val": "single", "sz": "4", "color": "E2E8F0"})
                    p = cell.paragraphs[0]
                    p.paragraph_format.space_after = Pt(1)
                    rt = p.add_run(titulo)
                    rt.font.bold = True
                    rt.font.size = Pt(9.5)
                    rt.font.color.rgb = c_dark

                    if periodo:
                        p_dt = cell.add_paragraph(periodo)
                        p_dt.paragraph_format.space_after = Pt(1)
                        p_dt.runs[0].font.size = Pt(8.5)
                        p_dt.runs[0].font.bold = True
                        p_dt.runs[0].font.color.rgb = c_indigo

                    if inst:
                        p_in = cell.add_paragraph(inst)
                        p_in.paragraph_format.space_after = Pt(2)
                        p_in.runs[0].font.size = Pt(9)
                        p_in.runs[0].font.color.rgb = c_gray

                    if desc:
                        p_de = cell.add_paragraph(desc)
                        p_de.paragraph_format.space_after = Pt(0)
                        p_de.runs[0].font.size = Pt(8.5)
                        p_de.runs[0].font.color.rgb = c_slate

    # Habilidades em Chips
    if dados.get("habilidades"):
        add_tech_section_header("⚡", "Habilidades & Competências")
        tbl_chips = doc.add_table(rows=0, cols=2)
        tbl_chips.alignment = WD_TABLE_ALIGNMENT.CENTER
        remove_table_borders(tbl_chips)

        emojis = ["✨", "🚀", "💡", "🤝", "🔍", "🛡️"]
        habs = dados["habilidades"]
        for i in range(0, len(habs), 2):
            row = tbl_chips.add_row()
            for col_idx in range(2):
                if i + col_idx < len(habs):
                    idx = i + col_idx
                    emoji = emojis[idx % len(emojis)]
                    cell = row.cells[col_idx]
                    cell.width = Inches(3.65)
                    set_cell_background(cell, "EEF2FF")
                    set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
                    set_cell_borders(cell, top={"val": "single", "sz": "4", "color": "C7D2FE"},
                                           bottom={"val": "single", "sz": "4", "color": "C7D2FE"},
                                           left={"val": "single", "sz": "4", "color": "C7D2FE"},
                                           right={"val": "single", "sz": "4", "color": "C7D2FE"})
                    p = cell.paragraphs[0]
                    p.paragraph_format.space_after = Pt(0)
                    r = p.add_run(f"{emoji}  {habs[idx]}")
                    r.font.size = Pt(9)
                    r.font.bold = True
                    r.font.color.rgb = RGBColor(67, 56, 202)

    doc.save(output_path)
    print(f"✅ [Modelo 05 - Tech] sincronizado e gerado em: {output_path}")


# ==========================================================
# EXECUÇÃO PRINCIPAL
# ==========================================================
def gerar_todos_modelos(caminho_json: str, dir_saida: str) -> None:
    """Gera todos os 5 modelos de currículo Word com fidelidade aos modelos HTML."""
    dados = carregar_dados_json(caminho_json)

    modelos = [
        ("CV_Modelo_01_Classico.docx", gerar_modelo_01),
        ("CV_Modelo_02_Executivo.docx", gerar_modelo_02),
        ("CV_Modelo_03_Minimalista.docx", gerar_modelo_03),
        ("CV_Modelo_04_Sidebar.docx", gerar_modelo_04),
        ("CV_Modelo_05_Tech.docx", gerar_modelo_05),
    ]

    print("\n🚀 Gerando todos os 5 modelos Word atualizados e calibrados...\n")
    for nome_arquivo, funcao_geradora in modelos:
        caminho_arquivo = os.path.join(dir_saida, nome_arquivo)
        funcao_geradora(dados, caminho_arquivo)
    print("\n🎉 Todos os 5 modelos foram gerados com sucesso e fidelidade visual aos HTMLs!")


if __name__ == "__main__":
    diretorio_atual = os.path.dirname(os.path.abspath(__file__))
    caminho_json = os.path.join(diretorio_atual, "dados_cv.json")

    gerar_todos_modelos(caminho_json, diretorio_atual)
