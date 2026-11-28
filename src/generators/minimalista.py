"""
Modelo 03: Minimalista Clean (Charcoal & Forest Green).
"""

from docx.shared import Inches, Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT

from src.models import Curriculo
from src.helpers import DocxStyleHelper
from src.generators.base import AbstractCurriculoGenerator


class CurriculoMinimalistaGenerator(AbstractCurriculoGenerator):
    """Modelo 03: Minimalista Clean (Charcoal & Forest Green)."""

    def __init__(self, curriculo: Curriculo):
        super().__init__(curriculo)
        self.c_black = RGBColor(17, 24, 39)
        self.c_green = RGBColor(5, 150, 105)
        self.c_gray = RGBColor(107, 114, 128)
        self.c_label = RGBColor(156, 163, 175)
        self.c_dark = RGBColor(55, 65, 81)

    def _setup_page(self) -> None:
        DocxStyleHelper.set_document_default_font(self.doc, "Segoe UI", 9.5)
        for s in self.doc.sections:
            s.page_width = Inches(8.27)
            s.page_height = Inches(11.69)
            s.top_margin = Inches(0.47)
            s.bottom_margin = Inches(0.47)
            s.left_margin = Inches(0.55)
            s.right_margin = Inches(0.55)

    def _create_asymmetric_section(self, label: str):
        tbl = self.doc.add_table(rows=1, cols=2)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        DocxStyleHelper.remove_table_borders(tbl)
        c_left = tbl.cell(0, 0)
        c_right = tbl.cell(0, 1)
        c_left.width = Inches(1.5)
        c_right.width = Inches(5.67)
        DocxStyleHelper.set_cell_margins(c_left, top=60, bottom=60, left=40, right=60)
        DocxStyleHelper.set_cell_margins(c_right, top=60, bottom=60, left=60, right=40)

        p_lbl = c_left.paragraphs[0]
        r_lbl = p_lbl.add_run(label.upper())
        r_lbl.font.size = Pt(9.5)
        r_lbl.font.bold = True
        r_lbl.font.color.rgb = self.c_label
        return c_right

    def _build_header(self) -> None:
        p_name = self.doc.add_paragraph()
        r_name = p_name.add_run(self.curriculo.candidato.nome)
        r_name.font.size = Pt(24)
        r_name.font.bold = True
        r_name.font.color.rgb = self.c_black

        top_skills = self.curriculo.habilidades[:2] if self.curriculo.habilidades else []
        tag_text = " & ".join(top_skills).upper() if top_skills else "AUXILIAR DE PRODUÇÃO & OPERAÇÕES"
        p_tag = self.doc.add_paragraph(tag_text)
        p_tag.runs[0].font.size = Pt(10)
        p_tag.runs[0].font.bold = True
        p_tag.runs[0].font.color.rgb = self.c_green

        contato_str = self.curriculo.candidato.obter_contato_formatado("   /   ")
        p_ct = self.doc.add_paragraph(contato_str)
        p_ct.paragraph_format.space_after = Pt(12)
        p_ct.runs[0].font.size = Pt(9.5)
        p_ct.runs[0].font.color.rgb = self.c_gray
        DocxStyleHelper.add_bottom_paragraph_border(p_ct, "E5E7EB", size="6")

    def _build_sobre_mim(self) -> None:
        c_r = self._create_asymmetric_section("Sobre Mim")
        p = c_r.paragraphs[0]
        r = p.add_run(self.curriculo.sobre_mim)
        r.font.size = Pt(9.5)
        r.font.color.rgb = self.c_dark

    def _build_objetivo(self) -> None:
        c_r = self._create_asymmetric_section("Objetivo")
        p = c_r.paragraphs[0]
        r = p.add_run(self.curriculo.objetivo)
        r.font.size = Pt(9.5)
        r.font.color.rgb = self.c_dark

    def _build_experiencias(self) -> None:
        c_r = self._create_asymmetric_section("Experiência")
        if not self.curriculo.experiencias:
            p = c_r.paragraphs[0]
            r = p.add_run(self.curriculo.sem_experiencia_texto)
            r.font.size = Pt(9)
            r.font.italic = True
            r.font.color.rgb = self.c_gray
            return

        for i, exp in enumerate(self.curriculo.experiencias[:3]):
            p = c_r.paragraphs[0] if i == 0 else c_r.add_paragraph()
            p.paragraph_format.space_before = Pt(0 if i == 0 else 6)
            rc = p.add_run(exp.cargo)
            rc.font.bold = True
            rc.font.size = Pt(10.5)
            rc.font.color.rgb = self.c_black
            if exp.periodo:
                p.add_run(f"   -   {exp.periodo}").font.color.rgb = self.c_gray
            if exp.empresa:
                pe = c_r.add_paragraph(exp.empresa)
                pe.runs[0].font.size = Pt(9.5)
                pe.runs[0].font.color.rgb = self.c_green
            if exp.descricao:
                pd = c_r.add_paragraph(exp.descricao)
                pd.runs[0].font.size = Pt(9)
            # ATS: bullet simples "-" em vez de "–" especial
            for act in exp.atividades:
                pa = c_r.add_paragraph(f"-  {act}")
                pa.paragraph_format.left_indent = Inches(0.15)
                pa.runs[0].font.size = Pt(8.5)

    def _build_educacao_certificados(self) -> None:
        if self.curriculo.educacao:
            c_r = self._create_asymmetric_section("Educação")
            for i, edu in enumerate(self.curriculo.educacao):
                p = c_r.paragraphs[0] if i == 0 else c_r.add_paragraph()
                p.paragraph_format.space_before = Pt(0 if i == 0 else 4)
                rc = p.add_run(edu.curso)
                rc.font.bold = True
                rc.font.size = Pt(10)
                if edu.periodo:
                    p.add_run(f"   ({edu.periodo})").font.color.rgb = self.c_gray
                if edu.instituicao:
                    pi = c_r.add_paragraph(edu.instituicao)
                    pi.runs[0].font.size = Pt(9)
                    pi.runs[0].font.color.rgb = self.c_green

        if self.curriculo.cursos_certificados:
            c_r = self._create_asymmetric_section("Certificados")
            for i, cert in enumerate(self.curriculo.cursos_certificados):
                p = c_r.paragraphs[0] if i == 0 else c_r.add_paragraph()
                p.paragraph_format.space_before = Pt(0 if i == 0 else 4)
                rc = p.add_run(cert.titulo)
                rc.font.bold = True
                rc.font.size = Pt(10)
                if cert.periodo:
                    p.add_run(f"   –   {cert.periodo}").font.color.rgb = self.c_gray
                if cert.instituicao:
                    pi = c_r.add_paragraph(cert.instituicao)
                    pi.runs[0].font.size = Pt(9)
                    pi.runs[0].font.color.rgb = self.c_green
                if cert.descricao:
                    pd = c_r.add_paragraph(cert.descricao)
                    pd.runs[0].font.size = Pt(8.5)

    def _build_habilidades(self) -> None:
        c_r = self._create_asymmetric_section("Competências")
        p = c_r.paragraphs[0]
        r = p.add_run("   |   ".join(self.curriculo.habilidades))
        r.font.size = Pt(9)
        r.font.color.rgb = self.c_dark

