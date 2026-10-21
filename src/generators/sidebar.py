"""
Modelo 04: Sidebar Duas Colunas (Dark Slate Sidebar).
"""

from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

from src.models import Curriculo
from src.helpers import DocxStyleHelper
from src.generators.base import AbstractCurriculoGenerator


class CurriculoSidebarGenerator(AbstractCurriculoGenerator):
    """Modelo 04: Sidebar Duas Colunas (Dark Slate Sidebar)."""

    def __init__(self, curriculo: Curriculo):
        super().__init__(curriculo)
        self.c_white = RGBColor(255, 255, 255)
        self.c_cyan = RGBColor(56, 189, 248)
        self.c_muted = RGBColor(203, 213, 225)
        self.c_dark = RGBColor(15, 23, 42)
        self.c_blue = RGBColor(2, 132, 199)
        self.c_gray = RGBColor(100, 116, 139)

    def _setup_page(self) -> None:
        DocxStyleHelper.set_document_default_font(self.doc, "Segoe UI", 9.5)
        for s in self.doc.sections:
            s.page_width = Inches(8.27)
            s.page_height = Inches(11.69)
            s.top_margin = Inches(0.47)
            s.bottom_margin = Inches(0.47)
            s.left_margin = Inches(0.55)
            s.right_margin = Inches(0.55)

    def generate(self, output_path: str) -> None:
        """Sobrescreve generate para preencher as duas colunas estruturais da tabela Word."""
        self._setup_page()
        table = self.doc.add_table(rows=1, cols=2)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        DocxStyleHelper.remove_table_borders(table)

        cell_left = table.cell(0, 0)
        cell_right = table.cell(0, 1)

        cell_left.width = Inches(2.3)
        cell_right.width = Inches(4.87)

        DocxStyleHelper.set_cell_background(cell_left, "1E293B")
        DocxStyleHelper.set_cell_margins(cell_left, top=160, bottom=160, left=140, right=140)
        DocxStyleHelper.set_cell_margins(cell_right, top=160, bottom=160, left=180, right=140)

        # Preenche Sidebar (Esquerda)
        self._build_sidebar_content(cell_left)

        # Preenche Coluna Principal (Direita)
        self._build_main_content(cell_right)

        self._save(output_path)

    def _build_sidebar_content(self, cell) -> None:
        p_av = cell.paragraphs[0]
        p_av.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_av.paragraph_format.space_after = Pt(14)
        r_av = p_av.add_run("● CS ●")
        r_av.font.size = Pt(18)
        r_av.font.bold = True
        r_av.font.color.rgb = self.c_cyan

        def add_sb_title(t):
            p = cell.add_paragraph()
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(6)
            DocxStyleHelper.add_bottom_paragraph_border(p, "334155", size="6")
            r = p.add_run(t.upper())
            r.font.size = Pt(10)
            r.font.bold = True
            r.font.color.rgb = self.c_cyan

        add_sb_title("Contato")
        cand = self.curriculo.candidato
        for item, lbl in [(cand.email, "E-mail"), (cand.telefone, "Telefone"), (cand.localidade, "Localização"), (cand.nacionalidade, "Nacionalidade")]:
            if item:
                pl = cell.add_paragraph()
                pl.paragraph_format.space_before = Pt(3)
                rl = pl.add_run(lbl)
                rl.font.size = Pt(8)
                rl.font.bold = True
                rl.font.color.rgb = RGBColor(148, 163, 184)
                pv = cell.add_paragraph(item)
                pv.paragraph_format.space_after = Pt(4)
                pv.runs[0].font.size = Pt(9)
                pv.runs[0].font.color.rgb = self.c_white

        if self.curriculo.habilidades:
            add_sb_title("Habilidades")
            for h in self.curriculo.habilidades:
                ph = cell.add_paragraph(f"▸  {h}")
                ph.runs[0].font.size = Pt(8.5)
                ph.runs[0].font.color.rgb = self.c_muted

        if self.curriculo.educacao:
            add_sb_title("Educação")
            for edu in self.curriculo.educacao:
                pe = cell.add_paragraph(edu.curso)
                pe.runs[0].font.bold = True
                pe.runs[0].font.size = Pt(9)
                pe.runs[0].font.color.rgb = self.c_white
                if edu.instituicao:
                    pi = cell.add_paragraph(edu.instituicao)
                    pi.runs[0].font.size = Pt(8)
                    pi.runs[0].font.color.rgb = RGBColor(148, 163, 184)

        if self.curriculo.cursos_certificados:
            add_sb_title("Certificações")
            for cert in self.curriculo.cursos_certificados:
                pc = cell.add_paragraph(cert.titulo)
                pc.runs[0].font.bold = True
                pc.runs[0].font.size = Pt(9)
                pc.runs[0].font.color.rgb = self.c_white
                if cert.instituicao:
                    pi = cell.add_paragraph(cert.instituicao)
                    pi.runs[0].font.size = Pt(8)
                    pi.runs[0].font.color.rgb = RGBColor(148, 163, 184)

    def _build_main_content(self, cell) -> None:
        p_name = cell.paragraphs[0]
        r_name = p_name.add_run(self.curriculo.candidato.nome.upper())
        r_name.font.size = Pt(20)
        r_name.font.bold = True
        r_name.font.color.rgb = self.c_dark

        top_skills = self.curriculo.habilidades[:2] if self.curriculo.habilidades else []
        sub_text = " & ".join(top_skills).upper() if top_skills else "OPERAÇÕES INDUSTRIAIS & SEGURANÇA"
        p_sub = cell.add_paragraph(sub_text)
        p_sub.runs[0].font.size = Pt(9.5)
        p_sub.runs[0].font.bold = True
        p_sub.runs[0].font.color.rgb = self.c_blue
        DocxStyleHelper.add_bottom_paragraph_border(p_sub, "E2E8F0", size="12")

        def add_main_title(t):
            p = cell.add_paragraph()
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(4)
            DocxStyleHelper.add_bottom_paragraph_border(p, "E2E8F0", size="8")
            r = p.add_run(t.upper())
            r.font.size = Pt(11)
            r.font.bold = True
            r.font.color.rgb = self.c_dark

        if self.curriculo.sobre_mim:
            add_main_title("Sobre Mim")
            ps = cell.add_paragraph(self.curriculo.sobre_mim)
            ps.runs[0].font.size = Pt(9.5)
            ps.runs[0].font.color.rgb = RGBColor(71, 85, 105)

        if self.curriculo.objetivo:
            add_main_title("Objetivo")
            po = cell.add_paragraph(self.curriculo.objetivo)
            po.runs[0].font.size = Pt(9.5)
            po.runs[0].font.color.rgb = RGBColor(71, 85, 105)

        add_main_title("Experiência Profissional")
        if not self.curriculo.experiencias:
            pe = cell.add_paragraph(self.curriculo.sem_experiencia_texto)
            pe.paragraph_format.space_before = Pt(4)
            pe.paragraph_format.space_after = Pt(6)
            pe.runs[0].font.size = Pt(9)
            pe.runs[0].font.italic = True
            pe.runs[0].font.color.rgb = self.c_gray
        else:
            for exp in self.curriculo.experiencias[:3]:
                p = cell.add_paragraph()
                p.paragraph_format.space_before = Pt(6)
                p.paragraph_format.space_after = Pt(1)
                rc = p.add_run(exp.cargo)
                rc.font.bold = True
                rc.font.size = Pt(10.5)
                rc.font.color.rgb = self.c_dark
                if exp.periodo:
                    p.add_run(f"   |   {exp.periodo}").font.color.rgb = self.c_blue
                if exp.empresa:
                    pe = cell.add_paragraph(exp.empresa)
                    pe.runs[0].font.size = Pt(9.5)
                    pe.runs[0].font.color.rgb = self.c_gray
                if exp.descricao:
                    pd = cell.add_paragraph(exp.descricao)
                    pd.runs[0].font.size = Pt(9)
                for act in exp.atividades:
                    pa = cell.add_paragraph(f"•  {act}")
                    pa.paragraph_format.left_indent = Inches(0.15)
                    pa.runs[0].font.size = Pt(8.5)

    def _build_header(self) -> None:
        pass

    def _build_objetivo(self) -> None:
        pass

    def _build_experiencias(self) -> None:
        pass

    def _build_educacao_certificados(self) -> None:
        pass

    def _build_habilidades(self) -> None:
        pass

