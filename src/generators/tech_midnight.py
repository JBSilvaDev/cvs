"""
Modelo 11: Portfolio Dev (Modern Midnight & Indigo).
Inspirado no template moderno do portfólio de desenvolvimento, com header escuro (#1a1a2e),
layout em duas colunas, barra lateral de apoio clara (#f4f4f5) e destaques em Indigo (#6366f1).
"""

import io
import urllib.parse
import urllib.request
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

from src.models import Curriculo
from src.helpers import DocxStyleHelper
from src.generators.base import AbstractCurriculoGenerator


class CurriculoTechMidnightGenerator(AbstractCurriculoGenerator):
    """Modelo 07: Tech Midnight (Modern Midnight & Indigo)."""

    def __init__(self, curriculo: Curriculo):
        super().__init__(curriculo)
        self.c_dark = RGBColor(26, 26, 46)       # #1A1A2E - Midnight Dark
        self.c_indigo = RGBColor(99, 102, 241)   # #6366F1 - Indigo Accent
        self.c_text = RGBColor(30, 41, 59)       # #1E293B - Slate Text
        self.c_muted = RGBColor(100, 116, 139)   # #64748B - Gray Muted
        self.c_white = RGBColor(255, 255, 255)   # #FFFFFF

    def _setup_page(self) -> None:
        DocxStyleHelper.set_document_default_font(self.doc, "Arial", 9.5)
        for s in self.doc.sections:
            s.page_width = Inches(8.27)
            s.page_height = Inches(11.69)
            s.top_margin = Inches(0.4)
            s.bottom_margin = Inches(0.4)
            s.left_margin = Inches(0.45)
            s.right_margin = Inches(0.45)

    def generate(self, output_path: str) -> None:
        """Gera o documento completo com Header Escuro e Grade de 2 Colunas."""
        self._setup_page()

        # 1. Header Moderno em Bloco Escuro
        self._build_portfolio_header()

        # Espaçamento entre header e corpo
        p_spacer = self.doc.add_paragraph()
        p_spacer.paragraph_format.space_before = Pt(4)
        p_spacer.paragraph_format.space_after = Pt(4)

        # 2. Tabela de 2 Colunas (Coluna Principal 63% + Sidebar 37%)
        table = self.doc.add_table(rows=1, cols=2)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        DocxStyleHelper.remove_table_borders(table)

        cell_main = table.cell(0, 0)
        cell_side = table.cell(0, 1)

        cell_main.width = Inches(4.65)
        cell_side.width = Inches(2.72)

        DocxStyleHelper.set_cell_background(cell_side, "F4F4F5")
        DocxStyleHelper.set_cell_margins(cell_main, top=100, bottom=120, left=60, right=140)
        DocxStyleHelper.set_cell_margins(cell_side, top=120, bottom=120, left=140, right=140)

        # Preenche Coluna Principal (Esquerda)
        self._build_main_column(cell_main)

        # Preenche Coluna Lateral (Direita)
        self._build_side_column(cell_side)

        self._save(output_path)

    def _build_portfolio_header(self) -> None:
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        DocxStyleHelper.remove_table_borders(tbl)
        c = tbl.cell(0, 0)
        c.width = Inches(7.37)
        DocxStyleHelper.set_cell_background(c, "1A1A2E")
        DocxStyleHelper.set_cell_margins(c, top=160, bottom=160, left=180, right=180)

        # Nome
        p_name = c.paragraphs[0]
        p_name.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_name.paragraph_format.space_after = Pt(2)
        r_name = p_name.add_run(self.curriculo.candidato.nome.upper())
        r_name.font.size = Pt(17)
        r_name.font.bold = True
        r_name.font.color.rgb = self.c_white

        # 3 Primeiras Habilidades em Destaque logo abaixo do Nome (separadas por •)
        top_skills = self.curriculo.habilidades[:3] if self.curriculo.habilidades else []
        if top_skills:
            p_skills = c.add_paragraph()
            p_skills.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_skills.paragraph_format.space_before = Pt(2)
            p_skills.paragraph_format.space_after = Pt(4)
            skills_txt = "  •  ".join(top_skills)
            r_skills = p_skills.add_run(skills_txt)
            r_skills.font.size = Pt(8.5)
            r_skills.font.bold = True
            r_skills.font.color.rgb = RGBColor(199, 210, 254)  # Indigo 200

        # Linha de Contatos
        contato = self.curriculo.candidato.obter_contato_formatado(" | ")
        if contato:
            p_cont = c.add_paragraph()
            p_cont.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cont.paragraph_format.space_after = Pt(0)
            r_cont = p_cont.add_run(contato)
            r_cont.font.size = Pt(8.5)
            r_cont.font.color.rgb = RGBColor(226, 232, 240)  # Slate 200

    def _add_section_heading(self, container, title: str) -> None:
        p = container.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(6)
        DocxStyleHelper.add_bottom_paragraph_border(p, "6366F1", size="12")
        r = p.add_run(title.upper())
        r.font.size = Pt(10.5)
        r.font.bold = True
        r.font.color.rgb = self.c_dark

    def _build_main_column(self, cell) -> None:
        # 1. Sobre Mim
        if self.curriculo.sobre_mim:
            self._add_section_heading(cell, "Sobre Mim")
            p = cell.add_paragraph(self.curriculo.sobre_mim)
            p.paragraph_format.space_after = Pt(8)
            p.paragraph_format.line_spacing = 1.15
            p.runs[0].font.size = Pt(8.5)
            p.runs[0].font.color.rgb = self.c_text

        # 2. Objetivo Profissional
        if self.curriculo.objetivo:
            self._add_section_heading(cell, "Objetivo Profissional")
            p = cell.add_paragraph(self.curriculo.objetivo)
            p.paragraph_format.space_after = Pt(8)
            p.paragraph_format.line_spacing = 1.15
            p.runs[0].font.size = Pt(8.5)
            p.runs[0].font.color.rgb = self.c_text

        # 3. Experiência Profissional
        self._add_section_heading(cell, "Experiência Profissional")

        if self.curriculo.experiencias:
            for exp in self.curriculo.experiencias:
                p_item = cell.add_paragraph()
                p_item.paragraph_format.space_before = Pt(4)
                p_item.paragraph_format.space_after = Pt(1)

                r_role = p_item.add_run(exp.cargo)
                r_role.font.bold = True
                r_role.font.size = Pt(10)
                r_role.font.color.rgb = RGBColor(15, 23, 42)

                if exp.empresa:
                    r_emp = p_item.add_run(f" — {exp.empresa}")
                    r_emp.font.bold = True
                    r_emp.font.size = Pt(9.5)
                    r_emp.font.color.rgb = self.c_indigo

                if exp.periodo:
                    p_date = cell.add_paragraph()
                    p_date.paragraph_format.space_after = Pt(3)
                    r_date = p_date.add_run(exp.periodo)
                    r_date.font.size = Pt(8)
                    r_date.font.italic = True
                    r_date.font.color.rgb = self.c_muted

                if exp.descricao:
                    p_desc = cell.add_paragraph(exp.descricao)
                    p_desc.paragraph_format.space_after = Pt(3)
                    p_desc.paragraph_format.line_spacing = 1.15
                    p_desc.runs[0].font.size = Pt(8.5)
                    p_desc.runs[0].font.color.rgb = self.c_text

                for atv in exp.atividades:
                    p_atv = cell.add_paragraph()
                    p_atv.paragraph_format.left_indent = Inches(0.12)
                    p_atv.paragraph_format.space_after = Pt(1.5)
                    r_b = p_atv.add_run("▸ ")
                    r_b.font.color.rgb = self.c_indigo
                    r_b.font.size = Pt(8.5)
                    r_t = p_atv.add_run(atv)
                    r_t.font.size = Pt(8.5)
                    r_t.font.color.rgb = self.c_text
        elif self.curriculo.sem_experiencia_texto:
            p = cell.add_paragraph(self.curriculo.sem_experiencia_texto)
            p.paragraph_format.space_after = Pt(6)
            p.runs[0].font.size = Pt(9)
            p.runs[0].font.italic = True
            p.runs[0].font.color.rgb = self.c_muted

    def _build_side_column(self, cell) -> None:
        # 1. Educação / Formação Acadêmica
        if self.curriculo.educacao:
            self._add_section_heading(cell, "Educação")
            for edu in self.curriculo.educacao:
                p_inst = cell.add_paragraph()
                p_inst.paragraph_format.space_before = Pt(3)
                p_inst.paragraph_format.space_after = Pt(1)
                r_inst = p_inst.add_run(edu.instituicao)
                r_inst.font.bold = True
                r_inst.font.size = Pt(9)
                r_inst.font.color.rgb = RGBColor(15, 23, 42)

                if edu.periodo:
                    p_dt = cell.add_paragraph()
                    p_dt.paragraph_format.space_after = Pt(2)
                    r_dt = p_dt.add_run(edu.periodo)
                    r_dt.font.size = Pt(8)
                    r_dt.font.italic = True
                    r_dt.font.color.rgb = self.c_muted

                p_cur = cell.add_paragraph(edu.curso)
                p_cur.paragraph_format.space_after = Pt(5)
                p_cur.runs[0].font.size = Pt(8.5)
                p_cur.runs[0].font.color.rgb = self.c_text

        # 2. Cursos & Certificações
        if self.curriculo.cursos_certificados:
            self._add_section_heading(cell, "Certificações")
            for cert in self.curriculo.cursos_certificados:
                p_cert = cell.add_paragraph()
                p_cert.paragraph_format.space_before = Pt(2)
                p_cert.paragraph_format.space_after = Pt(1)
                r_t = p_cert.add_run(cert.titulo)
                r_t.font.bold = True
                r_t.font.size = Pt(8.5)
                r_t.font.color.rgb = RGBColor(15, 23, 42)

                info = f"{cert.instituicao} ({cert.periodo})" if cert.periodo else cert.instituicao
                p_inst = cell.add_paragraph(info)
                p_inst.paragraph_format.space_after = Pt(2)
                p_inst.runs[0].font.size = Pt(8)
                p_inst.runs[0].font.color.rgb = self.c_muted

                if cert.descricao:
                    p_d = cell.add_paragraph(cert.descricao)
                    p_d.paragraph_format.space_after = Pt(4)
                    p_d.runs[0].font.size = Pt(8)
                    p_d.runs[0].font.color.rgb = self.c_text

        # 3. Habilidades Técnicas
        if self.curriculo.habilidades:
            self._add_section_heading(cell, "Habilidades")
            for h in self.curriculo.habilidades:
                p_h = cell.add_paragraph()
                p_h.paragraph_format.space_after = Pt(2)
                r_dot = p_h.add_run("■ ")
                r_dot.font.color.rgb = self.c_indigo
                r_dot.font.size = Pt(7)
                r_txt = p_h.add_run(h)
                r_txt.font.bold = True
                r_txt.font.size = Pt(8.5)
                r_txt.font.color.rgb = self.c_text

        # 4. Bloco de Contato / QR Code
        qr_data = ""
        c = self.curriculo.candidato
        if c.telefone:
            clean_tel = "".join(ch for ch in c.telefone if ch.isdigit())
            qr_data = f"https://wa.me/55{clean_tel}" if clean_tel else c.telefone
        elif c.email:
            qr_data = f"mailto:{c.email}"
        else:
            qr_data = "https://github.com/JBSilvaDev"

        qr_img_stream = None

        # 1. Tenta carregar imagem gravada no sistema de arquivos virtual (Pyodide /tmp) ou local
        import os
        for candidate_path in ["/tmp/qr_contact.png", "qr_contact.png"]:
            if os.path.exists(candidate_path):
                try:
                    with open(candidate_path, "rb") as f:
                        data = f.read()
                        if len(data) > 0:
                            qr_img_stream = io.BytesIO(data)
                    break
                except Exception:
                    pass

        # 2. Se não encontrou localmente, tenta baixar via urllib (CLI / ambiente com rede)
        if not qr_img_stream:
            try:
                url = f"https://api.qrserver.com/v1/create-qr-code/?size=150x150&data={urllib.parse.quote(qr_data)}"
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=3.0) as resp:
                    if resp.status == 200:
                        qr_img_stream = io.BytesIO(resp.read())
            except Exception:
                qr_img_stream = None

        if qr_img_stream:
            p_qr_title = cell.add_paragraph()
            p_qr_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_qr_title.paragraph_format.space_before = Pt(12)
            p_qr_title.paragraph_format.space_after = Pt(3)
            DocxStyleHelper.add_top_paragraph_border(p_qr_title, "CBD5E1", size="4")
            r_title = p_qr_title.add_run("📱 CONTATO / QR CODE")
            r_title.font.bold = True
            r_title.font.size = Pt(8)
            r_title.font.color.rgb = self.c_muted

            p_img = cell.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.space_before = Pt(1)
            p_img.paragraph_format.space_after = Pt(2)
            p_img.add_run().add_picture(qr_img_stream, width=Inches(0.85), height=Inches(0.85))

            p_cap = cell.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_before = Pt(0)
            p_cap.paragraph_format.space_after = Pt(2)
            r_cap = p_cap.add_run("Aponte para contato rápido")
            r_cap.font.size = Pt(7)
            r_cap.font.color.rgb = self.c_muted
        else:
            p_qr = cell.add_paragraph()
            p_qr.paragraph_format.space_before = Pt(10)
            p_qr.paragraph_format.space_after = Pt(2)
            r_qr_icon = p_qr.add_run("📱 ")
            r_qr_icon.font.size = Pt(9)
            r_qr_lbl = p_qr.add_run("Contato & WhatsApp")
            r_qr_lbl.font.bold = True
            r_qr_lbl.font.size = Pt(8.5)
            r_qr_lbl.font.color.rgb = self.c_indigo

            if self.curriculo.candidato.telefone:
                p_tel = cell.add_paragraph(f"Tel/WA: {self.curriculo.candidato.telefone}")
                p_tel.paragraph_format.space_after = Pt(1)
                p_tel.runs[0].font.size = Pt(8)
                p_tel.runs[0].font.color.rgb = self.c_text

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


# Alias para retrocompatibilidade
CurriculoPortfolioGenerator = CurriculoTechMidnightGenerator

