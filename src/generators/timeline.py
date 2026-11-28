"""
Modelo 09: Linha do Tempo / Timeline (Teal & Ocean Blue).
"""

from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

from src.models import Curriculo
from src.helpers import DocxStyleHelper
from src.generators.base import AbstractCurriculoGenerator


class CurriculoTimelineGenerator(AbstractCurriculoGenerator):
    """Modelo 09: Linha do Tempo / Timeline (Teal & Ocean Blue)."""

    def __init__(self, curriculo: Curriculo):
        super().__init__(curriculo)
        self.c_teal = RGBColor(14, 116, 144)      # #0E7490
        self.c_cyan = RGBColor(2, 132, 199)       # #0284C7
        self.c_dark = RGBColor(15, 23, 42)        # #0F172A
        self.c_gray = RGBColor(100, 116, 139)     # #64748B
        self.c_white = RGBColor(255, 255, 255)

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
        p.paragraph_format.space_before = Pt(13)
        p.paragraph_format.space_after = Pt(4)
        DocxStyleHelper.add_bottom_paragraph_border(p, "0E7490", size="18")
        # ATS: removido "●" decorativo do título da seção
        r = p.add_run(titulo.upper())
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = self.c_teal

    def _build_header(self) -> None:
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        cell.width = Inches(7.17)
        DocxStyleHelper.set_cell_background(cell, "083344")  # Teal escuro
        DocxStyleHelper.set_cell_margins(cell, top=220, bottom=200, left=200, right=200)
        DocxStyleHelper.set_cell_borders(cell, bottom={"val": "single", "sz": "24", "color": "06B6D4"})

        p_name = cell.paragraphs[0]
        p_name.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_name.paragraph_format.space_after = Pt(4)
        r_name = p_name.add_run(self.curriculo.candidato.nome.upper())
        r_name.font.size = Pt(21)
        r_name.font.bold = True
        r_name.font.color.rgb = self.c_white

        contato_str = self.curriculo.candidato.obter_contato_formatado("  •  ")
        p_ct = cell.add_paragraph(contato_str)
        p_ct.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_ct.runs[0].font.size = Pt(9.5)
        p_ct.runs[0].font.color.rgb = RGBColor(207, 250, 254)

    def _build_sobre_mim(self) -> None:
        self._add_section_title("Perfil Profissional")
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = tbl.cell(0, 0)
        c.width = Inches(7.17)
        DocxStyleHelper.set_cell_background(c, "ECFEFF")
        DocxStyleHelper.set_cell_margins(c, top=120, bottom=120, left=150, right=150)
        DocxStyleHelper.set_cell_borders(c, left={"val": "single", "sz": "20", "color": "0E7490"})
        p = c.paragraphs[0]
        r = p.add_run(self.curriculo.sobre_mim)
        r.font.size = Pt(9.5)
        r.font.color.rgb = self.c_dark

    def _build_objetivo(self) -> None:
        self._add_section_title("Objetivo de Carreira")
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = tbl.cell(0, 0)
        c.width = Inches(7.17)
        DocxStyleHelper.set_cell_background(c, "F0F9FF")
        DocxStyleHelper.set_cell_margins(c, top=120, bottom=120, left=150, right=150)
        DocxStyleHelper.set_cell_borders(c, left={"val": "single", "sz": "20", "color": "0284C7"})
        p = c.paragraphs[0]
        r = p.add_run(self.curriculo.objetivo)
        r.font.size = Pt(9.5)
        r.font.italic = True
        r.font.color.rgb = self.c_dark

    def _build_experiencias(self) -> None:
        # ATS: título padronizado "Experiência Profissional"
        self._add_section_title("Experiência Profissional")
        if not self.curriculo.experiencias:
            tbl = self.doc.add_table(rows=1, cols=1)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            c = tbl.cell(0, 0)
            c.width = Inches(7.17)
            DocxStyleHelper.set_cell_background(c, "F8FAFC")
            DocxStyleHelper.set_cell_margins(c, top=120, bottom=120, left=140, right=140)
            DocxStyleHelper.set_cell_borders(c, left={"val": "single", "sz": "18", "color": "0E7490"})
            p = c.paragraphs[0]
            r = p.add_run(self.curriculo.sem_experiencia_texto)
            r.font.size = Pt(9.5)
            r.font.italic = True
            r.font.color.rgb = self.c_gray
            return

        for exp in self.curriculo.experiencias:
            tbl = self.doc.add_table(rows=1, cols=2)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            DocxStyleHelper.remove_table_borders(tbl)
            
            c_left = tbl.cell(0, 0)
            c_right = tbl.cell(0, 1)
            c_left.width = Inches(1.8)
            c_right.width = Inches(5.37)
            
            DocxStyleHelper.set_cell_margins(c_left, top=60, bottom=60, left=40, right=80)
            DocxStyleHelper.set_cell_margins(c_right, top=60, bottom=60, left=100, right=40)
            DocxStyleHelper.set_cell_borders(c_right, left={"val": "single", "sz": "12", "color": "06B6D4"})

            # Coluna da esquerda: Período destacado
            p_per = c_left.paragraphs[0]
            p_per.paragraph_format.space_after = Pt(2)
            # ATS: removido "┃" decorativo do período
            r_per = p_per.add_run(exp.periodo)
            r_per.font.size = Pt(9)
            r_per.font.bold = True
            r_per.font.color.rgb = self.c_teal

            # Coluna da direita: Cargo, Empresa, Descrição
            p_cargo = c_right.paragraphs[0]
            p_cargo.paragraph_format.space_after = Pt(1)
            r_cargo = p_cargo.add_run(exp.cargo)
            r_cargo.font.size = Pt(10.5)
            r_cargo.font.bold = True
            r_cargo.font.color.rgb = self.c_dark

            p_emp = c_right.add_paragraph()
            p_emp.paragraph_format.space_after = Pt(3)
            r_emp = p_emp.add_run(f"• {exp.empresa}")
            r_emp.font.size = Pt(9)
            r_emp.font.color.rgb = self.c_gray

            if exp.descricao:
                p_desc = c_right.add_paragraph(exp.descricao)
                p_desc.paragraph_format.space_after = Pt(3)
                p_desc.runs[0].font.size = Pt(9)
                p_desc.runs[0].font.color.rgb = self.c_dark

            # ATS: bullet simples "-" em vez de "▸" especial
            for atv in exp.atividades:
                p_atv = c_right.add_paragraph()
                p_atv.paragraph_format.space_after = Pt(2)
                r_txt = p_atv.add_run(f"-  {atv}")
                r_txt.font.size = Pt(9)
                r_txt.font.color.rgb = self.c_dark

    def _build_educacao(self) -> None:
        self._add_section_title("Formação & Histórico Acadêmico")
        for edu in self.curriculo.educacao:
            p = self.doc.add_paragraph()
            p.paragraph_format.space_after = Pt(1)
            r_curso = p.add_run(edu.curso)
            r_curso.font.size = Pt(10)
            r_curso.font.bold = True
            r_curso.font.color.rgb = self.c_dark

            if edu.periodo:
                r_per = p.add_run(f"  ({edu.periodo})")
                r_per.font.size = Pt(9)
                r_per.font.color.rgb = self.c_teal

            p_inst = self.doc.add_paragraph(edu.instituicao)
            p_inst.paragraph_format.space_after = Pt(5)
            p_inst.runs[0].font.size = Pt(9)
            p_inst.runs[0].font.color.rgb = self.c_gray

    def _build_cursos(self) -> None:
        if not self.curriculo.cursos_certificados:
            return

        self._add_section_title("Cursos & Treinamentos Complementares")
        for c in self.curriculo.cursos_certificados:
            p = self.doc.add_paragraph()
            p.paragraph_format.space_after = Pt(1)
            r_tit = p.add_run(c.titulo)
            r_tit.font.size = Pt(9.5)
            r_tit.font.bold = True
            r_tit.font.color.rgb = self.c_dark

            if c.periodo:
                r_per = p.add_run(f"  [{c.periodo}]")
                r_per.font.size = Pt(8.5)
                r_per.font.color.rgb = self.c_teal

            p_inst = self.doc.add_paragraph(c.instituicao)
            p_inst.paragraph_format.space_after = Pt(2)
            p_inst.runs[0].font.size = Pt(8.5)
            p_inst.runs[0].font.color.rgb = self.c_gray

            if c.descricao:
                p_desc = self.doc.add_paragraph(c.descricao)
                p_desc.paragraph_format.space_after = Pt(4)
                p_desc.runs[0].font.size = Pt(8.5)
                p_desc.runs[0].font.color.rgb = self.c_dark


    def _build_educacao_certificados(self) -> None:
        """Renderiza educacao e cursos certificados integrados."""
        if self.curriculo.educacao:
            self._build_educacao()
        if self.curriculo.cursos_certificados:
            self._build_cursos()

    def _build_habilidades(self) -> None:
        if not self.curriculo.habilidades:
            return

        self._add_section_title("Habilidades & Competências-Chave")
        habs = self.curriculo.habilidades
        mid = (len(habs) + 1) // 2
        col1 = habs[:mid]
        col2 = habs[mid:]

        tbl = self.doc.add_table(rows=max(len(col1), len(col2)), cols=2)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        DocxStyleHelper.remove_table_borders(tbl)

        for i in range(max(len(col1), len(col2))):
            c1 = tbl.cell(i, 0)
            c2 = tbl.cell(i, 1)
            c1.width = Inches(3.58)
            c2.width = Inches(3.58)
            DocxStyleHelper.set_cell_margins(c1, top=40, bottom=40, left=60, right=60)
            DocxStyleHelper.set_cell_margins(c2, top=40, bottom=40, left=60, right=60)

            if i < len(col1):
                p1 = c1.paragraphs[0]
                p1.paragraph_format.space_after = Pt(2)
                r1 = p1.add_run(col1[i])
                r1.font.size = Pt(9)
                r1.font.bold = True
                r1.font.color.rgb = self.c_dark

            if i < len(col2):
                p2 = c2.paragraphs[0]
                p2.paragraph_format.space_after = Pt(2)
                r2 = p2.add_run(col2[i])
                r2.font.size = Pt(9)
                r2.font.bold = True
                r2.font.color.rgb = self.c_dark

