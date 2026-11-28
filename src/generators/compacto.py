"""
Modelo 10: Compacto ATS Friendly (Black & White Monocromático).
"""

from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

from src.models import Curriculo
from src.helpers import DocxStyleHelper
from src.generators.base import AbstractCurriculoGenerator


class CurriculoCompactoGenerator(AbstractCurriculoGenerator):
    """Modelo 10: Compacto ATS Friendly (Black & White Monocromático)."""

    def __init__(self, curriculo: Curriculo):
        super().__init__(curriculo)
        self.c_black = RGBColor(24, 24, 27)       # #18181B
        self.c_charcoal = RGBColor(63, 63, 70)    # #3F3F46
        self.c_gray = RGBColor(113, 113, 122)     # #71717A

    def _setup_page(self) -> None:
        DocxStyleHelper.set_document_default_font(self.doc, "Arial", 9.5)
        for s in self.doc.sections:
            s.page_width = Inches(8.27)
            s.page_height = Inches(11.69)
            s.top_margin = Inches(0.47)
            s.bottom_margin = Inches(0.47)
            s.left_margin = Inches(0.55)
            s.right_margin = Inches(0.55)

    def _add_section_title(self, titulo: str) -> None:
        p = self.doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(3)
        DocxStyleHelper.add_bottom_paragraph_border(p, "18181B", size="12")
        r = p.add_run(titulo.upper())
        r.font.name = "Arial"
        r.font.size = Pt(10.5)
        r.font.bold = True
        r.font.color.rgb = self.c_black

    def _build_header(self) -> None:
        p_name = self.doc.add_paragraph()
        p_name.paragraph_format.space_before = Pt(0)
        p_name.paragraph_format.space_after = Pt(2)
        r_name = p_name.add_run(self.curriculo.candidato.nome.upper())
        r_name.font.name = "Arial"
        r_name.font.size = Pt(20)
        r_name.font.bold = True
        r_name.font.color.rgb = self.c_black

        contato_str = self.curriculo.candidato.obter_contato_formatado(" | ")
        p_ct = self.doc.add_paragraph(contato_str)
        p_ct.paragraph_format.space_after = Pt(4)
        p_ct.runs[0].font.name = "Arial"
        p_ct.runs[0].font.size = Pt(9.5)
        p_ct.runs[0].font.color.rgb = self.c_charcoal

        p_line = self.doc.add_paragraph()
        p_line.paragraph_format.space_after = Pt(4)
        DocxStyleHelper.add_bottom_paragraph_border(p_line, "18181B", size="20")

    def _build_sobre_mim(self) -> None:
        self._add_section_title("Resumo Profissional")
        p = self.doc.add_paragraph(self.curriculo.sobre_mim)
        p.paragraph_format.space_after = Pt(4)
        p.runs[0].font.name = "Arial"
        p.runs[0].font.size = Pt(9.5)
        p.runs[0].font.color.rgb = self.c_charcoal

    def _build_objetivo(self) -> None:
        self._add_section_title("Objetivo")
        p = self.doc.add_paragraph(self.curriculo.objetivo)
        p.paragraph_format.space_after = Pt(4)
        p.runs[0].font.name = "Arial"
        p.runs[0].font.size = Pt(9.5)
        p.runs[0].font.color.rgb = self.c_charcoal

    def _build_experiencias(self) -> None:
        self._add_section_title("Experiência Profissional")
        if not self.curriculo.experiencias:
            p = self.doc.add_paragraph(self.curriculo.sem_experiencia_texto)
            p.paragraph_format.space_after = Pt(4)
            p.runs[0].font.name = "Arial"
            p.runs[0].font.size = Pt(9.5)
            p.runs[0].font.italic = True
            p.runs[0].font.color.rgb = self.c_gray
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
            p_cargo.paragraph_format.space_after = Pt(1)
            r_cargo = p_cargo.add_run(exp.cargo)
            r_cargo.font.name = "Arial"
            r_cargo.font.size = Pt(10)
            r_cargo.font.bold = True
            r_cargo.font.color.rgb = self.c_black

            p_per = c_right.paragraphs[0]
            p_per.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            p_per.paragraph_format.space_after = Pt(1)
            r_per = p_per.add_run(exp.periodo)
            r_per.font.name = "Arial"
            r_per.font.size = Pt(9)
            r_per.font.bold = True
            r_per.font.color.rgb = self.c_charcoal

            p_emp = self.doc.add_paragraph()
            p_emp.paragraph_format.space_after = Pt(3)
            r_emp = p_emp.add_run(exp.empresa)
            r_emp.font.name = "Arial"
            r_emp.font.size = Pt(9)
            r_emp.font.bold = True
            r_emp.font.color.rgb = self.c_charcoal

            if exp.descricao:
                p_desc = self.doc.add_paragraph(exp.descricao)
                p_desc.paragraph_format.space_after = Pt(3)
                p_desc.runs[0].font.name = "Arial"
                p_desc.runs[0].font.size = Pt(9)
                p_desc.runs[0].font.color.rgb = self.c_charcoal

            for atv in exp.atividades:
                p_atv = self.doc.add_paragraph()
                p_atv.paragraph_format.space_after = Pt(2)
                p_atv.paragraph_format.left_indent = Inches(0.2)
                r_dash = p_atv.add_run("-  ")
                r_dash.font.name = "Arial"
                r_dash.font.size = Pt(9)
                r_dash.font.bold = True
                r_dash.font.color.rgb = self.c_black
                r_txt = p_atv.add_run(atv)
                r_txt.font.name = "Arial"
                r_txt.font.size = Pt(9)
                r_txt.font.color.rgb = self.c_charcoal

    def _build_educacao(self) -> None:
        self._add_section_title("Formação Acadêmica")
        for edu in self.curriculo.educacao:
            p = self.doc.add_paragraph()
            p.paragraph_format.space_after = Pt(1)
            r_curso = p.add_run(edu.curso)
            r_curso.font.name = "Arial"
            r_curso.font.size = Pt(9.5)
            r_curso.font.bold = True
            r_curso.font.color.rgb = self.c_black

            if edu.periodo:
                r_per = p.add_run(f" | {edu.periodo}")
                r_per.font.name = "Arial"
                r_per.font.size = Pt(9)
                r_per.font.color.rgb = self.c_charcoal

            p_inst = self.doc.add_paragraph(edu.instituicao)
            p_inst.paragraph_format.space_after = Pt(4)
            p_inst.runs[0].font.name = "Arial"
            p_inst.runs[0].font.size = Pt(9)
            p_inst.runs[0].font.color.rgb = self.c_gray

    def _build_cursos(self) -> None:
        if not self.curriculo.cursos_certificados:
            return

        self._add_section_title("Cursos & Certificações")
        for c in self.curriculo.cursos_certificados:
            p = self.doc.add_paragraph()
            p.paragraph_format.space_after = Pt(1)
            r_tit = p.add_run(c.titulo)
            r_tit.font.name = "Arial"
            r_tit.font.size = Pt(9.5)
            r_tit.font.bold = True
            r_tit.font.color.rgb = self.c_black

            if c.periodo:
                r_per = p.add_run(f" | {c.periodo}")
                r_per.font.name = "Arial"
                r_per.font.size = Pt(8.5)
                r_per.font.color.rgb = self.c_charcoal

            p_inst = self.doc.add_paragraph(c.instituicao)
            p_inst.paragraph_format.space_after = Pt(2)
            p_inst.runs[0].font.name = "Arial"
            p_inst.runs[0].font.size = Pt(8.5)
            p_inst.runs[0].font.color.rgb = self.c_gray

            if c.descricao:
                p_desc = self.doc.add_paragraph(c.descricao)
                p_desc.paragraph_format.space_after = Pt(3)
                p_desc.runs[0].font.name = "Arial"
                p_desc.runs[0].font.size = Pt(8.5)
                p_desc.runs[0].font.color.rgb = self.c_charcoal


    def _build_educacao_certificados(self) -> None:
        """Renderiza educacao e cursos certificados integrados."""
        if self.curriculo.educacao:
            self._build_educacao()
        if self.curriculo.cursos_certificados:
            self._build_cursos()

    def _build_habilidades(self) -> None:
        if not self.curriculo.habilidades:
            return

        self._add_section_title("Habilidades & Conhecimentos")
        p = self.doc.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        skills_str = " | ".join(self.curriculo.habilidades)
        r = p.add_run(skills_str)
        r.font.name = "Arial"
        r.font.size = Pt(9)
        r.font.color.rgb = self.c_charcoal

