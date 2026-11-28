"""
Modelo 06: Moderno Esmeralda (Emerald & Slate).
"""

from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

from src.models import Curriculo
from src.helpers import DocxStyleHelper
from src.generators.base import AbstractCurriculoGenerator


class CurriculoModernoGenerator(AbstractCurriculoGenerator):
    """Modelo 06: Moderno Esmeralda (Emerald & Slate)."""

    def __init__(self, curriculo: Curriculo):
        super().__init__(curriculo)
        self.c_emerald = RGBColor(4, 120, 87)       # #047857
        self.c_mint = RGBColor(16, 185, 129)        # #10B981
        self.c_slate = RGBColor(30, 41, 59)         # #1E293B
        self.c_dark = RGBColor(51, 65, 85)          # #334155
        self.c_gray = RGBColor(100, 116, 139)       # #64748B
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
        DocxStyleHelper.add_bottom_paragraph_border(p, "047857", size="16")
        # ATS: removido caractere especial "❖" do título da seção
        r = p.add_run(titulo.upper())
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = self.c_emerald

    def _build_header(self) -> None:
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        cell.width = Inches(7.17)
        DocxStyleHelper.set_cell_background(cell, "064E3B")  # Verde escuro profundo
        DocxStyleHelper.set_cell_margins(cell, top=220, bottom=200, left=200, right=200)
        DocxStyleHelper.set_cell_borders(cell, bottom={"val": "single", "sz": "24", "color": "10B981"})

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
        p_ct.runs[0].font.color.rgb = RGBColor(209, 250, 229)

    def _build_sobre_mim(self) -> None:
        self._add_section_title("Sobre Mim")
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = tbl.cell(0, 0)
        c.width = Inches(7.17)
        DocxStyleHelper.set_cell_background(c, "F0FDF4")
        DocxStyleHelper.set_cell_margins(c, top=130, bottom=130, left=150, right=150)
        DocxStyleHelper.set_cell_borders(c, left={"val": "single", "sz": "20", "color": "047857"})
        p = c.paragraphs[0]
        r = p.add_run(self.curriculo.sobre_mim)
        r.font.size = Pt(9.5)
        r.font.color.rgb = self.c_slate

    def _build_objetivo(self) -> None:
        self._add_section_title("Objetivo Profissional")
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = tbl.cell(0, 0)
        c.width = Inches(7.17)
        DocxStyleHelper.set_cell_background(c, "F8FAFC")
        DocxStyleHelper.set_cell_margins(c, top=130, bottom=130, left=150, right=150)
        DocxStyleHelper.set_cell_borders(c, left={"val": "single", "sz": "20", "color": "10B981"})
        p = c.paragraphs[0]
        r = p.add_run(self.curriculo.objetivo)
        r.font.size = Pt(9.5)
        r.font.italic = True
        r.font.color.rgb = self.c_slate

    def _build_experiencias(self) -> None:
        self._add_section_title("Experiência Profissional")
        if not self.curriculo.experiencias:
            tbl = self.doc.add_table(rows=1, cols=1)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            c = tbl.cell(0, 0)
            c.width = Inches(7.17)
            DocxStyleHelper.set_cell_background(c, "F8FAFC")
            DocxStyleHelper.set_cell_margins(c, top=120, bottom=120, left=140, right=140)
            DocxStyleHelper.set_cell_borders(c, left={"val": "single", "sz": "18", "color": "047857"})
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
            c_left.width = Inches(5.17)
            c_right.width = Inches(2.0)

            p_cargo = c_left.paragraphs[0]
            p_cargo.paragraph_format.space_after = Pt(2)
            r_cargo = p_cargo.add_run(exp.cargo)
            r_cargo.font.size = Pt(10.5)
            r_cargo.font.bold = True
            r_cargo.font.color.rgb = self.c_slate

            p_per = c_right.paragraphs[0]
            p_per.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            p_per.paragraph_format.space_after = Pt(2)
            r_per = p_per.add_run(exp.periodo)
            r_per.font.size = Pt(9)
            r_per.font.bold = True
            r_per.font.color.rgb = self.c_emerald

            p_emp = self.doc.add_paragraph()
            p_emp.paragraph_format.space_after = Pt(4)
            r_emp = p_emp.add_run(f"• {exp.empresa}")
            r_emp.font.size = Pt(9.5)
            r_emp.font.color.rgb = self.c_gray

            if exp.descricao:
                p_desc = self.doc.add_paragraph(exp.descricao)
                p_desc.paragraph_format.space_after = Pt(4)
                p_desc.runs[0].font.size = Pt(9.5)
                p_desc.runs[0].font.color.rgb = self.c_dark

            for atv in exp.atividades:
                p_atv = self.doc.add_paragraph(style="List Bullet")
                p_atv.paragraph_format.space_after = Pt(2)
                p_atv.paragraph_format.left_indent = Inches(0.2)
                r_atv = p_atv.add_run(atv)
                r_atv.font.size = Pt(9)
                r_atv.font.color.rgb = self.c_dark

    def _build_educacao(self) -> None:
        self._add_section_title("Formação Acadêmica")
        for edu in self.curriculo.educacao:
            p = self.doc.add_paragraph()
            p.paragraph_format.space_after = Pt(2)
            r_curso = p.add_run(edu.curso)
            r_curso.font.size = Pt(10)
            r_curso.font.bold = True
            r_curso.font.color.rgb = self.c_slate

            if edu.periodo:
                r_per = p.add_run(f"  ({edu.periodo})")
                r_per.font.size = Pt(9)
                r_per.font.color.rgb = self.c_emerald

            p_inst = self.doc.add_paragraph(edu.instituicao)
            p_inst.paragraph_format.space_after = Pt(6)
            p_inst.runs[0].font.size = Pt(9)
            p_inst.runs[0].font.color.rgb = self.c_gray

    def _build_cursos(self) -> None:
        if not self.curriculo.cursos_certificados:
            return

        self._add_section_title("Cursos & Certificações")
        for c in self.curriculo.cursos_certificados:
            p = self.doc.add_paragraph()
            p.paragraph_format.space_after = Pt(2)
            r_tit = p.add_run(c.titulo)
            r_tit.font.size = Pt(10)
            r_tit.font.bold = True
            r_tit.font.color.rgb = self.c_slate

            if c.periodo:
                r_per = p.add_run(f"  [{c.periodo}]")
                r_per.font.size = Pt(9)
                r_per.font.color.rgb = self.c_emerald

            p_inst = self.doc.add_paragraph(c.instituicao)
            p_inst.paragraph_format.space_after = Pt(2)
            p_inst.runs[0].font.size = Pt(9)
            p_inst.runs[0].font.color.rgb = self.c_gray

            if c.descricao:
                p_desc = self.doc.add_paragraph(c.descricao)
                p_desc.paragraph_format.space_after = Pt(6)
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

        self._add_section_title("Principais Habilidades")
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
                r1.font.color.rgb = self.c_slate

            if i < len(col2):
                p2 = c2.paragraphs[0]
                p2.paragraph_format.space_after = Pt(2)
                r2 = p2.add_run(col2[i])
                r2.font.size = Pt(9)
                r2.font.bold = True
                r2.font.color.rgb = self.c_slate

