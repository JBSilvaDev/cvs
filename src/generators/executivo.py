"""
Modelo 02: Executivo Elegante (Deep Blue & Amber).
"""

from docx.shared import Inches, Pt, RGBColor

from src.models import Curriculo
from src.helpers import DocxStyleHelper
from src.generators.base import AbstractCurriculoGenerator


class CurriculoExecutivoGenerator(AbstractCurriculoGenerator):
    """Modelo 02: Executivo Elegante (Deep Blue & Amber)."""

    def __init__(self, curriculo: Curriculo):
        super().__init__(curriculo)
        self.c_blue = RGBColor(26, 54, 93)
        self.c_amber = RGBColor(192, 86, 33)
        self.c_dark = RGBColor(45, 55, 72)
        self.c_gray = RGBColor(113, 128, 150)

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
        DocxStyleHelper.add_bottom_paragraph_border(p, "C05621", size="12")
        r = p.add_run(titulo.upper())
        r.font.name = "Georgia"
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = self.c_blue

    def _build_header(self) -> None:
        p_top = self.doc.add_paragraph()
        p_top.paragraph_format.space_after = Pt(4)
        DocxStyleHelper.add_top_paragraph_border(p_top, "1A365D", size="36")

        p_name = self.doc.add_paragraph()
        p_name.paragraph_format.space_before = Pt(4)
        p_name.paragraph_format.space_after = Pt(2)
        r_name = p_name.add_run(self.curriculo.candidato.nome.upper())
        r_name.font.name = "Georgia"
        r_name.font.size = Pt(22)
        r_name.font.bold = True
        r_name.font.color.rgb = self.c_blue

        # 2 Primeiras Habilidades em Destaque logo abaixo do Nome (separadas por &)
        top_skills = self.curriculo.habilidades[:2] if self.curriculo.habilidades else []
        sub_text = " & ".join(top_skills) if top_skills else "PROFISSIONAL DE OPERAÇÕES & SEGURANÇA"
        p_sub = self.doc.add_paragraph(sub_text.upper())
        p_sub.paragraph_format.space_after = Pt(6)
        p_sub.runs[0].font.size = Pt(10)
        p_sub.runs[0].font.bold = True
        p_sub.runs[0].font.color.rgb = self.c_amber

        # ATS: removidos emojis de contato (✉ ☎ 📍 🏳)
        cand = self.curriculo.candidato
        info = [
            f"E-mail: {cand.email}" if cand.email else None,
            f"Tel: {cand.telefone}" if cand.telefone else None,
            f"Local: {cand.localidade}" if cand.localidade else None,
            f"Nacionalidade: {cand.nacionalidade}" if cand.nacionalidade else None,
        ]
        p_ct = self.doc.add_paragraph("   ".join(filter(None, info)))
        p_ct.paragraph_format.space_after = Pt(10)
        p_ct.runs[0].font.size = Pt(9.5)
        p_ct.runs[0].font.color.rgb = self.c_gray
        DocxStyleHelper.add_bottom_paragraph_border(p_ct, "CBD5E0", size="6", style="dashed")

    def _build_sobre_mim(self) -> None:
        self._add_section_title("Sobre Mim")
        tbl = self.doc.add_table(rows=1, cols=1)
        c = tbl.cell(0, 0)
        c.width = Inches(7.17)
        DocxStyleHelper.set_cell_background(c, "F7FAFC")
        DocxStyleHelper.set_cell_margins(c, top=140, bottom=140, left=160, right=160)
        DocxStyleHelper.set_cell_borders(c, left={"val": "single", "sz": "24", "color": "C05621"})
        p = c.paragraphs[0]
        r = p.add_run(self.curriculo.sobre_mim)
        r.font.size = Pt(9.5)
        r.font.color.rgb = self.c_dark

    def _build_objetivo(self) -> None:
        self._add_section_title("Objetivo Profissional")
        tbl = self.doc.add_table(rows=1, cols=1)
        c = tbl.cell(0, 0)
        c.width = Inches(7.17)
        DocxStyleHelper.set_cell_background(c, "F7FAFC")
        DocxStyleHelper.set_cell_margins(c, top=140, bottom=140, left=160, right=160)
        DocxStyleHelper.set_cell_borders(c, left={"val": "single", "sz": "24", "color": "1A365D"})
        p = c.paragraphs[0]
        r = p.add_run(self.curriculo.objetivo)
        r.font.size = Pt(9.5)
        r.font.color.rgb = self.c_dark

    def _build_experiencias(self) -> None:
        self._add_section_title("Experiência Profissional")
        if not self.curriculo.experiencias:
            tbl = self.doc.add_table(rows=1, cols=1)
            c = tbl.cell(0, 0)
            c.width = Inches(7.17)
            DocxStyleHelper.set_cell_background(c, "F7FAFC")
            DocxStyleHelper.set_cell_margins(c, top=100, bottom=100, left=140, right=140)
            DocxStyleHelper.set_cell_borders(c, left={"val": "single", "sz": "18", "color": "1A365D"})
            p = c.paragraphs[0]
            r = p.add_run(self.curriculo.sem_experiencia_texto)
            r.font.size = Pt(9.5)
            r.font.color.rgb = self.c_dark
            return

        for exp in self.curriculo.experiencias[:3]:
            p = self.doc.add_paragraph()
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(1)
            # ATS: removido bullet "●" decorativo
            rc = p.add_run(exp.cargo)
            rc.font.bold = True
            rc.font.size = Pt(11)
            rc.font.color.rgb = self.c_blue

            if exp.periodo:
                rp = p.add_run(f"   [{exp.periodo}]")
                rp.font.size = Pt(9)
                rp.font.bold = True
                rp.font.color.rgb = self.c_amber

            if exp.empresa:
                pe = self.doc.add_paragraph(exp.empresa)
                pe.paragraph_format.space_after = Pt(3)
                pe.paragraph_format.left_indent = Inches(0.2)
                pe.runs[0].font.size = Pt(9.5)
                pe.runs[0].font.bold = True
                pe.runs[0].font.color.rgb = self.c_dark

            if exp.descricao:
                pd = self.doc.add_paragraph(exp.descricao)
                pd.paragraph_format.space_after = Pt(3)
                pd.paragraph_format.left_indent = Inches(0.2)
                pd.runs[0].font.size = Pt(9.5)

            # ATS: bullet simples "-" em vez de "■" especial
            for act in exp.atividades:
                pa = self.doc.add_paragraph(f"-  {act}")
                pa.paragraph_format.left_indent = Inches(0.35)
                pa.paragraph_format.space_after = Pt(2)
                pa.runs[0].font.size = Pt(9)

    def _build_educacao_certificados(self) -> None:
        self._add_section_title("Formação Acadêmica & Cursos")
        tbl = self.doc.add_table(rows=0, cols=2)
        DocxStyleHelper.remove_table_borders(tbl)

        itens = []
        for edu in self.curriculo.educacao:
            itens.append((edu.curso, edu.periodo, edu.instituicao, ""))
        for cert in self.curriculo.cursos_certificados:
            itens.append((cert.titulo, cert.periodo, cert.instituicao, cert.descricao))

        for i in range(0, len(itens), 2):
            row = tbl.add_row()
            for col_idx in range(2):
                if i + col_idx < len(itens):
                    titulo, periodo, inst, desc = itens[i + col_idx]
                    cell = row.cells[col_idx]
                    cell.width = Inches(3.585)
                    DocxStyleHelper.set_cell_background(cell, "F8FAFC")
                    DocxStyleHelper.set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
                    DocxStyleHelper.set_cell_borders(
                        cell,
                        top={"val": "single", "sz": "4", "color": "E2E8F0"},
                        bottom={"val": "single", "sz": "4", "color": "E2E8F0"},
                        left={"val": "single", "sz": "4", "color": "E2E8F0"},
                        right={"val": "single", "sz": "4", "color": "E2E8F0"},
                    )
                    p = cell.paragraphs[0]
                    rt = p.add_run(titulo)
                    rt.font.bold = True
                    rt.font.size = Pt(9.5)
                    rt.font.color.rgb = self.c_blue
                    if periodo:
                        p_dt = cell.add_paragraph(periodo)
                        p_dt.runs[0].font.size = Pt(8.5)
                        p_dt.runs[0].font.bold = True
                        p_dt.runs[0].font.color.rgb = self.c_amber
                    if inst:
                        p_in = cell.add_paragraph(inst)
                        p_in.runs[0].font.size = Pt(9)
                        p_in.runs[0].font.color.rgb = self.c_gray
                    if desc:
                        p_de = cell.add_paragraph(desc)
                        p_de.runs[0].font.size = Pt(8.5)

    def _build_habilidades(self) -> None:
        self._add_section_title("Competências & Habilidades")
        p = self.doc.add_paragraph("   |   ".join(self.curriculo.habilidades))
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(8)
        p.runs[0].font.size = Pt(9.5)
        p.runs[0].font.bold = True
        p.runs[0].font.color.rgb = self.c_blue

