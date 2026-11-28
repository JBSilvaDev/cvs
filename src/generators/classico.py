"""
Modelo 01: Clássico Corporativo (Navy & Coral Red).
"""

from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

from src.models import Curriculo
from src.helpers import DocxStyleHelper
from src.generators.base import AbstractCurriculoGenerator


class CurriculoClassicoGenerator(AbstractCurriculoGenerator):
    """Modelo 01: Clássico Corporativo (Navy & Coral Red)."""

    def __init__(self, curriculo: Curriculo):
        super().__init__(curriculo)
        self.c_navy = RGBColor(44, 62, 80)
        self.c_coral = RGBColor(231, 76, 60)
        self.c_gray = RGBColor(127, 140, 141)
        self.c_dark = RGBColor(51, 51, 51)

    def _setup_page(self) -> None:
        DocxStyleHelper.set_document_default_font(self.doc, "Segoe UI", 9.5)
        for s in self.doc.sections:
            s.page_width = Inches(8.27)
            s.page_height = Inches(11.69)
            s.top_margin = Inches(0.47)
            s.bottom_margin = Inches(0.47)
            s.left_margin = Inches(0.55)
            s.right_margin = Inches(0.55)

    def _add_section_title(self, titulo: str) -> None:
        p = self.doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        DocxStyleHelper.add_bottom_paragraph_border(p, "E74C3C", size="18")
        r = p.add_run(titulo.upper())
        r.font.size = Pt(11.5)
        r.font.bold = True
        r.font.color.rgb = self.c_navy

    def _build_header(self) -> None:
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        cell.width = Inches(7.17)
        DocxStyleHelper.set_cell_background(cell, "2C3E50")
        DocxStyleHelper.set_cell_margins(cell, top=240, bottom=200, left=200, right=200)
        DocxStyleHelper.set_cell_borders(cell, bottom={"val": "single", "sz": "24", "color": "E74C3C"})

        p_name = cell.paragraphs[0]
        p_name.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_name.paragraph_format.space_after = Pt(4)
        r_name = p_name.add_run(self.curriculo.candidato.nome.upper())
        r_name.font.size = Pt(22)
        r_name.font.bold = True
        r_name.font.color.rgb = RGBColor(255, 255, 255)

        contato_str = self.curriculo.candidato.obter_contato_formatado("  •  ")
        p_ct = cell.add_paragraph(contato_str)
        p_ct.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_ct.runs[0].font.size = Pt(9.5)
        p_ct.runs[0].font.color.rgb = RGBColor(236, 240, 241)

    def _build_sobre_mim(self) -> None:
        self._add_section_title("Sobre Mim")
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = tbl.cell(0, 0)
        c.width = Inches(7.17)
        DocxStyleHelper.set_cell_background(c, "F9F9F9")
        DocxStyleHelper.set_cell_margins(c, top=140, bottom=140, left=160, right=160)
        DocxStyleHelper.set_cell_borders(c, left={"val": "single", "sz": "24", "color": "2C3E50"})
        p = c.paragraphs[0]
        r = p.add_run(self.curriculo.sobre_mim)
        r.font.size = Pt(9.5)
        r.font.color.rgb = self.c_dark

    def _build_objetivo(self) -> None:
        self._add_section_title("Objetivo")
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = tbl.cell(0, 0)
        c.width = Inches(7.17)
        DocxStyleHelper.set_cell_background(c, "F9F9F9")
        DocxStyleHelper.set_cell_margins(c, top=140, bottom=140, left=160, right=160)
        DocxStyleHelper.set_cell_borders(c, left={"val": "single", "sz": "24", "color": "E74C3C"})
        p = c.paragraphs[0]
        r = p.add_run(self.curriculo.objetivo)
        r.font.size = Pt(9.5)
        r.font.italic = True
        r.font.color.rgb = self.c_dark

    def _build_experiencias(self) -> None:
        self._add_section_title("Experiência Profissional")
        if not self.curriculo.experiencias:
            tbl = self.doc.add_table(rows=1, cols=1)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            c = tbl.cell(0, 0)
            c.width = Inches(7.17)
            DocxStyleHelper.set_cell_background(c, "F9F9F9")
            DocxStyleHelper.set_cell_margins(c, top=100, bottom=100, left=140, right=140)
            DocxStyleHelper.set_cell_borders(c, left={"val": "single", "sz": "18", "color": "2C3E50"})
            p = c.paragraphs[0]
            r = p.add_run(self.curriculo.sem_experiencia_texto)
            r.font.size = Pt(9.5)
            r.font.italic = True
            r.font.color.rgb = self.c_dark
            return

        for exp in self.curriculo.experiencias[:3]:
            p = self.doc.add_paragraph()
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(1)
            rc = p.add_run(exp.cargo)
            rc.font.bold = True
            rc.font.size = Pt(11)
            rc.font.color.rgb = self.c_navy

            if exp.periodo:
                rd = p.add_run(f"  |  {exp.periodo}")
                rd.font.size = Pt(9.5)
                rd.font.bold = True
                rd.font.color.rgb = self.c_coral

            if exp.empresa:
                pe = self.doc.add_paragraph(exp.empresa)
                pe.paragraph_format.space_after = Pt(3)
                pe.runs[0].font.size = Pt(9.5)
                pe.runs[0].font.color.rgb = self.c_gray

            if exp.descricao:
                pd = self.doc.add_paragraph(exp.descricao)
                pd.paragraph_format.space_after = Pt(3)
                pd.paragraph_format.left_indent = Inches(0.15)
                pd.runs[0].font.size = Pt(9.5)

            # ATS: bullet simples "-" em vez de caractere especial
            for act in exp.atividades:
                pa = self.doc.add_paragraph(f"-  {act}")
                pa.paragraph_format.left_indent = Inches(0.25)
                pa.paragraph_format.space_after = Pt(2)
                pa.runs[0].font.size = Pt(9)
                pa.runs[0].font.color.rgb = self.c_dark

    def _build_educacao_certificados(self) -> None:
        self._add_section_title("Educação & Certificados")
        for edu in self.curriculo.educacao:
            p = self.doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(1)
            rc = p.add_run(edu.curso)
            rc.font.bold = True
            rc.font.size = Pt(10.5)
            rc.font.color.rgb = self.c_navy
            if edu.periodo:
                p.add_run(f"  ({edu.periodo})").font.color.rgb = self.c_coral
            if edu.instituicao:
                pi = self.doc.add_paragraph(edu.instituicao)
                pi.paragraph_format.space_after = Pt(4)
                pi.runs[0].font.size = Pt(9.5)
                pi.runs[0].font.color.rgb = self.c_gray

        for cert in self.curriculo.cursos_certificados:
            p = self.doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(1)
            rc = p.add_run(cert.titulo)
            rc.font.bold = True
            rc.font.size = Pt(10.5)
            rc.font.color.rgb = self.c_navy
            if cert.periodo:
                p.add_run(f"  [{cert.periodo}]").font.color.rgb = self.c_coral
            if cert.instituicao:
                pi = self.doc.add_paragraph(cert.instituicao)
                pi.paragraph_format.space_after = Pt(2)
                pi.runs[0].font.size = Pt(9.5)
                pi.runs[0].font.color.rgb = self.c_gray
            if cert.descricao:
                pd = self.doc.add_paragraph(cert.descricao)
                pd.paragraph_format.space_after = Pt(4)
                pd.paragraph_format.left_indent = Inches(0.15)
                pd.runs[0].font.size = Pt(9)

    def _build_habilidades(self) -> None:
        self._add_section_title("Habilidades")
        tbl = self.doc.add_table(rows=0, cols=2)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        DocxStyleHelper.remove_table_borders(tbl)
        habs = self.curriculo.habilidades
        for i in range(0, len(habs), 2):
            row = tbl.add_row()
            for col_idx in range(2):
                if i + col_idx < len(habs):
                    cell = row.cells[col_idx]
                    cell.width = Inches(3.585)
                    DocxStyleHelper.set_cell_background(cell, "F9F9F9")
                    DocxStyleHelper.set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
                    DocxStyleHelper.set_cell_borders(cell, left={"val": "single", "sz": "18", "color": "E74C3C"})
                    p = cell.paragraphs[0]
                    r = p.add_run(habs[i + col_idx])
                    r.font.size = Pt(9)
                    r.font.bold = True
                    r.font.color.rgb = self.c_navy

