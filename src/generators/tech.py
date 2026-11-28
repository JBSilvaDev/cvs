"""
Modelo 05: Tech & Inovação (Índigo & Violeta).
"""

from docx.shared import Inches, Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT

from src.models import Curriculo
from src.helpers import DocxStyleHelper
from src.generators.base import AbstractCurriculoGenerator


class CurriculoTechGenerator(AbstractCurriculoGenerator):
    """Modelo 05: Tech & Inovação (Índigo & Violeta)."""

    def __init__(self, curriculo: Curriculo):
        super().__init__(curriculo)
        self.c_indigo = RGBColor(79, 70, 229)
        self.c_violet = RGBColor(124, 58, 237)
        self.c_white = RGBColor(255, 255, 255)
        self.c_dark = RGBColor(15, 23, 42)
        self.c_gray = RGBColor(100, 116, 139)
        self.c_slate = RGBColor(71, 85, 105)

    def _setup_page(self) -> None:
        DocxStyleHelper.set_document_default_font(self.doc, "Segoe UI", 9.5)
        for s in self.doc.sections:
            s.page_width = Inches(8.27)
            s.page_height = Inches(11.69)
            s.top_margin = Inches(0.47)
            s.bottom_margin = Inches(0.47)
            s.left_margin = Inches(0.55)
            s.right_margin = Inches(0.55)

    def _add_tech_header(self, titulo: str) -> None:
        # ATS: removidos emojis dos titulos de secao
        p = self.doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(titulo.upper())
        r.font.size = Pt(11.5)
        r.font.bold = True
        r.font.color.rgb = self.c_indigo

    def _build_header(self) -> None:
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = tbl.cell(0, 0)
        c.width = Inches(7.17)
        DocxStyleHelper.set_cell_background(c, "4F46E5")
        DocxStyleHelper.set_cell_margins(c, top=240, bottom=220, left=240, right=240)
        DocxStyleHelper.set_cell_borders(c)

        p_h = c.paragraphs[0]
        hr = p_h.add_run(self.curriculo.candidato.nome.upper())
        hr.font.size = Pt(22)
        hr.font.bold = True
        hr.font.color.rgb = self.c_white

        # 2 Primeiras Habilidades em Destaque logo abaixo do Nome (separadas por •)
        top_skills = self.curriculo.habilidades[:2] if self.curriculo.habilidades else []
        if top_skills:
            p_skills = c.add_paragraph()
            p_skills.paragraph_format.space_before = Pt(2)
            p_skills.paragraph_format.space_after = Pt(4)
            skills_txt = "  |  ".join(top_skills)  # ATS: "•" trocado por "|"
            r_skills = p_skills.add_run(skills_txt)
            r_skills.font.size = Pt(9)
            r_skills.font.bold = True
            r_skills.font.color.rgb = RGBColor(199, 210, 254)  # Indigo 200

        # ATS: removidos emojis de contato (📧 📱 📍 🌐)
        cand = self.curriculo.candidato
        info = [
            f"E-mail: {cand.email}" if cand.email else None,
            f"Tel: {cand.telefone}" if cand.telefone else None,
            f"Local: {cand.localidade}" if cand.localidade else None,
            f"Pais: {cand.nacionalidade}" if cand.nacionalidade else None,
        ]
        p_ct = c.add_paragraph("    ".join(filter(None, info)))
        p_ct.runs[0].font.size = Pt(9)
        p_ct.runs[0].font.bold = True
        p_ct.runs[0].font.color.rgb = self.c_white

    def _build_sobre_mim(self) -> None:
        self._add_tech_header("Sobre Mim")
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = tbl.cell(0, 0)
        c.width = Inches(7.17)
        DocxStyleHelper.set_cell_background(c, "F8FAFC")
        DocxStyleHelper.set_cell_margins(c, top=140, bottom=140, left=160, right=160)
        DocxStyleHelper.set_cell_borders(
            c,
            left={"val": "single", "sz": "24", "color": "4F46E5"},
            top={"val": "single", "sz": "4", "color": "E2E8F0"},
            bottom={"val": "single", "sz": "4", "color": "E2E8F0"},
            right={"val": "single", "sz": "4", "color": "E2E8F0"},
        )
        p = c.paragraphs[0]
        r = p.add_run(self.curriculo.sobre_mim)
        r.font.size = Pt(9.5)
        r.font.color.rgb = self.c_slate

    def _build_objetivo(self) -> None:
        self._add_tech_header("Objetivo Profissional")
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = tbl.cell(0, 0)
        c.width = Inches(7.17)
        DocxStyleHelper.set_cell_background(c, "F8FAFC")
        DocxStyleHelper.set_cell_margins(c, top=140, bottom=140, left=160, right=160)
        DocxStyleHelper.set_cell_borders(
            c,
            left={"val": "single", "sz": "24", "color": "4F46E5"},
            top={"val": "single", "sz": "4", "color": "E2E8F0"},
            bottom={"val": "single", "sz": "4", "color": "E2E8F0"},
            right={"val": "single", "sz": "4", "color": "E2E8F0"},
        )
        p = c.paragraphs[0]
        r = p.add_run(self.curriculo.objetivo)
        r.font.size = Pt(9.5)
        r.font.color.rgb = self.c_slate

    def _build_experiencias(self) -> None:
        self._add_tech_header("Experiência Profissional")
        if not self.curriculo.experiencias:
            tbl = self.doc.add_table(rows=1, cols=1)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            c = tbl.cell(0, 0)
            c.width = Inches(7.17)
            DocxStyleHelper.set_cell_background(c, "F8FAFC")
            DocxStyleHelper.set_cell_margins(c, top=120, bottom=120, left=160, right=160)
            DocxStyleHelper.set_cell_borders(
                c,
                left={"val": "single", "sz": "18", "color": "4F46E5"},
                top={"val": "single", "sz": "4", "color": "E2E8F0"},
                bottom={"val": "single", "sz": "4", "color": "E2E8F0"},
                right={"val": "single", "sz": "4", "color": "E2E8F0"},
            )
            p = c.paragraphs[0]
            r = p.add_run(self.curriculo.sem_experiencia_texto)
            r.font.size = Pt(9.5)
            r.font.color.rgb = self.c_slate
            return

        for exp in self.curriculo.experiencias[:3]:
            tbl = self.doc.add_table(rows=1, cols=1)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            c = tbl.cell(0, 0)
            c.width = Inches(7.17)
            DocxStyleHelper.set_cell_background(c, "FFFFFF")
            DocxStyleHelper.set_cell_margins(c, top=120, bottom=120, left=160, right=160)
            DocxStyleHelper.set_cell_borders(
                c,
                top={"val": "single", "sz": "6", "color": "E2E8F0"},
                bottom={"val": "single", "sz": "6", "color": "E2E8F0"},
                left={"val": "single", "sz": "6", "color": "E2E8F0"},
                right={"val": "single", "sz": "6", "color": "E2E8F0"},
            )
            p = c.paragraphs[0]
            rc = p.add_run(exp.cargo)
            rc.font.bold = True
            rc.font.size = Pt(11)
            rc.font.color.rgb = self.c_dark
            if exp.periodo:
                p.add_run(f"   [{exp.periodo}]").font.color.rgb = self.c_indigo
            if exp.empresa:
                pe = c.add_paragraph(exp.empresa)
                pe.runs[0].font.size = Pt(9.5)
                pe.runs[0].font.color.rgb = self.c_gray
            if exp.descricao:
                pd = c.add_paragraph(exp.descricao)
                pd.runs[0].font.size = Pt(9)
                pd.runs[0].font.color.rgb = self.c_slate
            # ATS: bullet simples "-" em vez de "✓" especial
            for act in exp.atividades:
                pa = c.add_paragraph(f"-  {act}")
                pa.paragraph_format.left_indent = Inches(0.15)
                pa.runs[0].font.size = Pt(9)

            p_sep = self.doc.add_paragraph()
            p_sep.paragraph_format.space_before = Pt(0)
            p_sep.paragraph_format.space_after = Pt(2)

    def _build_educacao_certificados(self) -> None:
        self._add_tech_header("Formação & Certificações")
        tbl = self.doc.add_table(rows=0, cols=2)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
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
                    rt.font.color.rgb = self.c_dark
                    if periodo:
                        p_dt = cell.add_paragraph(periodo)
                        p_dt.runs[0].font.size = Pt(9)
                        p_dt.runs[0].font.bold = True
                        p_dt.runs[0].font.color.rgb = self.c_indigo
                    if inst:
                        p_in = cell.add_paragraph(inst)
                        p_in.runs[0].font.size = Pt(9)
                        p_in.runs[0].font.color.rgb = self.c_gray
                    if desc:
                        p_de = cell.add_paragraph(desc)
                        p_de.runs[0].font.size = Pt(9)
                        p_de.runs[0].font.color.rgb = self.c_slate

    def _build_habilidades(self) -> None:
        self._add_tech_header("Habilidades & Competências")
        tbl = self.doc.add_table(rows=0, cols=2)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        DocxStyleHelper.remove_table_borders(tbl)

        habs = self.curriculo.habilidades
        for i in range(0, len(habs), 2):
            row = tbl.add_row()
            for col_idx in range(2):
                if i + col_idx < len(habs):
                    idx = i + col_idx
                    cell = row.cells[col_idx]
                    cell.width = Inches(3.585)
                    DocxStyleHelper.set_cell_background(cell, "EEF2FF")
                    DocxStyleHelper.set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
                    DocxStyleHelper.set_cell_borders(
                        cell,
                        top={"val": "single", "sz": "4", "color": "C7D2FE"},
                        bottom={"val": "single", "sz": "4", "color": "C7D2FE"},
                        left={"val": "single", "sz": "4", "color": "C7D2FE"},
                        right={"val": "single", "sz": "4", "color": "C7D2FE"},
                    )
                    p = cell.paragraphs[0]
                    r = p.add_run(habs[idx])
                    r.font.size = Pt(9)
                    r.font.bold = True
                    r.font.color.rgb = RGBColor(67, 56, 202)
