"""
Módulo Orientado a Objetos para Geração de Currículos em formato Word (.docx).
Arquitetura baseada em Strategy Pattern, Factory Pattern e Domain Dataclasses.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
import json
import os
import sys
from typing import Dict, List, Optional, Type

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import OxmlElement, parse_xml


# ==========================================================
# 1. MODELOS DE DOMÍNIO (DATACLASSES)
# ==========================================================
@dataclass
class Candidato:
    nome: str = ""
    email: str = ""
    telefone: str = ""
    localidade: str = ""
    nacionalidade: str = ""

    def obter_contato_formatado(self, separador: str = " | ") -> str:
        campos = [self.email, self.telefone, self.localidade, self.nacionalidade]
        return separador.join(filter(None, campos))


@dataclass
class Experiencia:
    cargo: str = ""
    periodo: str = ""
    empresa: str = ""
    descricao: str = ""
    atividades: List[str] = field(default_factory=list)


@dataclass
class Educacao:
    curso: str = ""
    periodo: str = ""
    instituicao: str = ""


@dataclass
class CursoCertificado:
    titulo: str = ""
    periodo: str = ""
    instituicao: str = ""
    descricao: str = ""


@dataclass
class Curriculo:
    candidato: Candidato = field(default_factory=Candidato)
    objetivo: str = ""
    experiencias: List[Experiencia] = field(default_factory=list)
    educacao: List[Educacao] = field(default_factory=list)
    cursos_certificados: List[CursoCertificado] = field(default_factory=list)
    habilidades: List[str] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict) -> "Curriculo":
        cand_data = data.get("candidato", {})
        candidato = Candidato(
            nome=cand_data.get("nome", ""),
            email=cand_data.get("email", ""),
            telefone=cand_data.get("telefone", ""),
            localidade=cand_data.get("localidade", ""),
            nacionalidade=cand_data.get("nacionalidade", ""),
        )

        experiencias = [
            Experiencia(
                cargo=e.get("cargo", ""),
                periodo=e.get("periodo", ""),
                empresa=e.get("empresa", ""),
                descricao=e.get("descricao", ""),
                atividades=e.get("atividades", []),
            )
            for e in data.get("experiencias", [])
        ]

        educacao = [
            Educacao(
                curso=ed.get("curso", ""),
                periodo=ed.get("periodo", ""),
                instituicao=ed.get("instituicao", ""),
            )
            for ed in data.get("educacao", [])
        ]

        cursos_certificados = [
            CursoCertificado(
                titulo=c.get("titulo", ""),
                periodo=c.get("periodo", ""),
                instituicao=c.get("instituicao", ""),
                descricao=c.get("descricao", ""),
            )
            for c in data.get("cursos_certificados", [])
        ]

        return cls(
            candidato=candidato,
            objetivo=data.get("objetivo", ""),
            experiencias=experiencias,
            educacao=educacao,
            cursos_certificados=cursos_certificados,
            habilidades=data.get("habilidades", []),
        )

    @classmethod
    def from_json(cls, caminho_json: str) -> "Curriculo":
        try:
            with open(caminho_json, "r", encoding="utf-8") as f:
                data = json.load(f)
            return cls.from_dict(data)
        except FileNotFoundError:
            print(f"❌ Erro: Arquivo JSON não encontrado em '{caminho_json}'")
            sys.exit(1)
        except json.JSONDecodeError as e:
            print(f"❌ Erro ao decodificar JSON: {e}")
            sys.exit(1)


# ==========================================================
# 2. HELPER OPENXML (ESTILIZAÇÃO DE BAIXO NÍVEL)
# ==========================================================
class DocxStyleHelper:
    """Utilitário estático para manipulação de estilos e nós XML do Word."""

    @staticmethod
    def set_cell_background(cell, hex_color: str) -> None:
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
        cell._tc.get_or_add_tcPr().append(shading)

    @staticmethod
    def set_cell_margins(cell, top: int = 120, bottom: int = 120, left: int = 150, right: int = 150) -> None:
        tcPr = cell._tc.get_or_add_tcPr()
        tcMar = OxmlElement("w:tcMar")
        for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
            node = OxmlElement(f"w:{m}")
            node.set(qn("w:w"), str(val))
            node.set(qn("w:type"), "dxa")
            tcMar.append(node)
        tcPr.append(tcMar)

    @staticmethod
    def set_cell_borders(cell, top=None, bottom=None, left=None, right=None) -> None:
        def border_tag(name, spec):
            if not spec or spec.get("val") == "none":
                return f'<w:{name} w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
            return f'<w:{name} w:val="{spec.get("val", "single")}" w:sz="{spec.get("sz", "4")}" w:space="0" w:color="{spec.get("color", "auto")}"/>'

        borders_xml = f"""
            <w:tcBorders {nsdecls("w")}>
                {border_tag("top", top)}
                {border_tag("left", left)}
                {border_tag("bottom", bottom)}
                {border_tag("right", right)}
            </w:tcBorders>
        """
        cell._tc.get_or_add_tcPr().append(parse_xml(borders_xml))

    @staticmethod
    def remove_table_borders(table) -> None:
        tblPr = table._tbl.tblPr
        tblBorders = parse_xml(f"""
            <w:tblBorders {nsdecls("w")}>
                <w:top w:val="none" w:sz="0" w:space="0" w:color="auto"/>
                <w:left w:val="none" w:sz="0" w:space="0" w:color="auto"/>
                <w:bottom w:val="none" w:sz="0" w:space="0" w:color="auto"/>
                <w:right w:val="none" w:sz="0" w:space="0" w:color="auto"/>
                <w:insideH w:val="none" w:sz="0" w:space="0" w:color="auto"/>
                <w:insideV w:val="none" w:sz="0" w:space="0" w:color="auto"/>
            </w:tblBorders>
        """)
        tblPr.append(tblBorders)

    @staticmethod
    def add_bottom_paragraph_border(paragraph, color_hex: str, size: str = "18", style: str = "single") -> None:
        pPr = paragraph._element.get_or_add_pPr()
        pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="{style}" w:sz="{size}" w:space="2" w:color="{color_hex}"/></w:pBdr>')
        pPr.append(pBdr)

    @staticmethod
    def add_top_paragraph_border(paragraph, color_hex: str, size: str = "24") -> None:
        pPr = paragraph._element.get_or_add_pPr()
        pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:top w:val="single" w:sz="{size}" w:space="2" w:color="{color_hex}"/></w:pBdr>')
        pPr.append(pBdr)


# ==========================================================
# 3. CLASSE BASE ABSTRATA (TEMPLATE METHOD PATTERN)
# ==========================================================
class AbstractCurriculoGenerator(ABC):
    """Classe base abstrata para renderização de currículos no Word."""

    def __init__(self, curriculo: Curriculo):
        self.curriculo = curriculo
        self.doc = Document()

    def generate(self, output_path: str) -> None:
        """Executa o pipeline de montagem do documento."""
        self._setup_page()
        self._build_header()
        if self.curriculo.objetivo:
            self._build_objetivo()
        if self.curriculo.experiencias:
            self._build_experiencias()
        if self.curriculo.educacao or self.curriculo.cursos_certificados:
            self._build_educacao_certificados()
        if self.curriculo.habilidades:
            self._build_habilidades()
        self._save(output_path)

    @abstractmethod
    def _setup_page(self) -> None:
        """Configura margens da página."""
        pass

    @abstractmethod
    def _build_header(self) -> None:
        """Renderiza o cabeçalho e contatos."""
        pass

    @abstractmethod
    def _build_objetivo(self) -> None:
        """Renderiza o objetivo profissional."""
        pass

    @abstractmethod
    def _build_experiencias(self) -> None:
        """Renderiza as experiências profissionais."""
        pass

    @abstractmethod
    def _build_educacao_certificados(self) -> None:
        """Renderiza educação e certificados."""
        pass

    @abstractmethod
    def _build_habilidades(self) -> None:
        """Renderiza as habilidades e competências."""
        pass

    def _save(self, output_path: str) -> None:
        self.doc.save(output_path)
        print(f"✅ [{self.__class__.__name__}] salvo em: {output_path}")


# ==========================================================
# 4. IMPLEMENTAÇÕES CONCRETAS DOS MODELOS (STRATEGIES)
# ==========================================================

class CurriculoClassicoGenerator(AbstractCurriculoGenerator):
    """Modelo 01: Clássico Corporativo (Navy & Coral Red)."""

    def __init__(self, curriculo: Curriculo):
        super().__init__(curriculo)
        self.c_navy = RGBColor(44, 62, 80)
        self.c_coral = RGBColor(231, 76, 60)
        self.c_gray = RGBColor(127, 140, 141)
        self.c_dark = RGBColor(51, 51, 51)

    def _setup_page(self) -> None:
        for s in self.doc.sections:
            s.top_margin = Inches(0.4)
            s.bottom_margin = Inches(0.4)
            s.left_margin = Inches(0.6)
            s.right_margin = Inches(0.6)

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
        cell.width = Inches(7.3)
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

    def _build_objetivo(self) -> None:
        self._add_section_title("Objetivo")
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = tbl.cell(0, 0)
        c.width = Inches(7.3)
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
        for exp in self.curriculo.experiencias:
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

            for act in exp.atividades:
                pa = self.doc.add_paragraph(f"▸  {act}")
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
                    cell.width = Inches(3.6)
                    DocxStyleHelper.set_cell_background(cell, "F9F9F9")
                    DocxStyleHelper.set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
                    DocxStyleHelper.set_cell_borders(cell, left={"val": "single", "sz": "18", "color": "E74C3C"})
                    p = cell.paragraphs[0]
                    r = p.add_run(f"✓  {habs[i + col_idx]}")
                    r.font.size = Pt(9)
                    r.font.bold = True
                    r.font.color.rgb = self.c_navy


class CurriculoExecutivoGenerator(AbstractCurriculoGenerator):
    """Modelo 02: Executivo Elegante (Deep Blue & Amber)."""

    def __init__(self, curriculo: Curriculo):
        super().__init__(curriculo)
        self.c_blue = RGBColor(26, 54, 93)
        self.c_amber = RGBColor(192, 86, 33)
        self.c_dark = RGBColor(45, 55, 72)
        self.c_gray = RGBColor(113, 128, 150)

    def _setup_page(self) -> None:
        for s in self.doc.sections:
            s.top_margin = Inches(0.5)
            s.bottom_margin = Inches(0.5)
            s.left_margin = Inches(0.65)
            s.right_margin = Inches(0.65)

    def _add_section_title(self, titulo: str) -> None:
        p = self.doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        DocxStyleHelper.add_bottom_paragraph_border(p, "C05621", size="12")
        r = p.add_run(titulo.upper())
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
        r_name.font.size = Pt(22)
        r_name.font.bold = True
        r_name.font.color.rgb = self.c_blue

        p_sub = self.doc.add_paragraph("PROFISSIONAL DE OPERAÇÕES & SEGURANÇA")
        p_sub.paragraph_format.space_after = Pt(6)
        p_sub.runs[0].font.size = Pt(10)
        p_sub.runs[0].font.bold = True
        p_sub.runs[0].font.color.rgb = self.c_amber

        cand = self.curriculo.candidato
        info = [
            f"✉ {cand.email}" if cand.email else None,
            f"☎ {cand.telefone}" if cand.telefone else None,
            f"📍 {cand.localidade}" if cand.localidade else None,
            f"🏳 {cand.nacionalidade}" if cand.nacionalidade else None,
        ]
        p_ct = self.doc.add_paragraph("   ".join(filter(None, info)))
        p_ct.paragraph_format.space_after = Pt(10)
        p_ct.runs[0].font.size = Pt(9.5)
        p_ct.runs[0].font.color.rgb = self.c_gray
        DocxStyleHelper.add_bottom_paragraph_border(p_ct, "CBD5E0", size="6", style="dashed")

    def _build_objetivo(self) -> None:
        self._add_section_title("Objetivo Profissional")
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = tbl.cell(0, 0)
        c.width = Inches(7.2)
        DocxStyleHelper.set_cell_background(c, "F7FAFC")
        DocxStyleHelper.set_cell_margins(c, top=140, bottom=140, left=160, right=160)
        DocxStyleHelper.set_cell_borders(c, left={"val": "single", "sz": "24", "color": "1A365D"})
        p = c.paragraphs[0]
        r = p.add_run(self.curriculo.objetivo)
        r.font.size = Pt(9.5)
        r.font.color.rgb = self.c_dark

    def _build_experiencias(self) -> None:
        self._add_section_title("Experiência Profissional")
        for exp in self.curriculo.experiencias:
            p = self.doc.add_paragraph()
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(1)
            rc = p.add_run(f"●  {exp.cargo}")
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

            for act in exp.atividades:
                pa = self.doc.add_paragraph(f"■  {act}")
                pa.paragraph_format.left_indent = Inches(0.35)
                pa.paragraph_format.space_after = Pt(2)
                pa.runs[0].font.size = Pt(9)

    def _build_educacao_certificados(self) -> None:
        self._add_section_title("Formação Acadêmica & Cursos")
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
                    cell.width = Inches(3.55)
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
        for s in self.doc.sections:
            s.top_margin = Inches(0.5)
            s.bottom_margin = Inches(0.5)
            s.left_margin = Inches(0.65)
            s.right_margin = Inches(0.65)

    def _create_asymmetric_section(self, label: str):
        tbl = self.doc.add_table(rows=1, cols=2)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        DocxStyleHelper.remove_table_borders(tbl)
        c_left = tbl.cell(0, 0)
        c_right = tbl.cell(0, 1)
        c_left.width = Inches(1.5)
        c_right.width = Inches(5.7)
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

        p_tag = self.doc.add_paragraph("AUXILIAR DE PRODUÇÃO & OPERAÇÕES")
        p_tag.runs[0].font.size = Pt(10)
        p_tag.runs[0].font.bold = True
        p_tag.runs[0].font.color.rgb = self.c_green

        contato_str = self.curriculo.candidato.obter_contato_formatado("   /   ")
        p_ct = self.doc.add_paragraph(contato_str)
        p_ct.paragraph_format.space_after = Pt(12)
        p_ct.runs[0].font.size = Pt(9.5)
        p_ct.runs[0].font.color.rgb = self.c_gray
        DocxStyleHelper.add_bottom_paragraph_border(p_ct, "E5E7EB", size="6")

    def _build_objetivo(self) -> None:
        c_r = self._create_asymmetric_section("Objetivo")
        p = c_r.paragraphs[0]
        r = p.add_run(self.curriculo.objetivo)
        r.font.size = Pt(9.5)
        r.font.color.rgb = self.c_dark

    def _build_experiencias(self) -> None:
        c_r = self._create_asymmetric_section("Experiência")
        for i, exp in enumerate(self.curriculo.experiencias):
            p = c_r.paragraphs[0] if i == 0 else c_r.add_paragraph()
            p.paragraph_format.space_before = Pt(0 if i == 0 else 6)
            rc = p.add_run(exp.cargo)
            rc.font.bold = True
            rc.font.size = Pt(10.5)
            rc.font.color.rgb = self.c_black
            if exp.periodo:
                p.add_run(f"   –   {exp.periodo}").font.color.rgb = self.c_gray
            if exp.empresa:
                pe = c_r.add_paragraph(exp.empresa)
                pe.runs[0].font.size = Pt(9.5)
                pe.runs[0].font.color.rgb = self.c_green
            if exp.descricao:
                pd = c_r.add_paragraph(exp.descricao)
                pd.runs[0].font.size = Pt(9)
            for act in exp.atividades:
                pa = c_r.add_paragraph(f"–  {act}")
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
        r = p.add_run("   •   ".join(self.curriculo.habilidades))
        r.font.size = Pt(9)
        r.font.color.rgb = self.c_dark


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
        for s in self.doc.sections:
            s.top_margin = Inches(0.3)
            s.bottom_margin = Inches(0.3)
            s.left_margin = Inches(0.35)
            s.right_margin = Inches(0.35)

    def generate(self, output_path: str) -> None:
        """Sobrescreve generate para preencher as duas colunas estruturais da tabela Word."""
        self._setup_page()
        table = self.doc.add_table(rows=1, cols=2)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        DocxStyleHelper.remove_table_borders(table)

        cell_left = table.cell(0, 0)
        cell_right = table.cell(0, 1)

        cell_left.width = Inches(2.6)
        cell_right.width = Inches(4.9)

        DocxStyleHelper.set_cell_background(cell_left, "1E293B")
        DocxStyleHelper.set_cell_margins(cell_left, top=200, bottom=200, left=180, right=180)
        DocxStyleHelper.set_cell_margins(cell_right, top=200, bottom=200, left=220, right=180)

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

        p_sub = cell.add_paragraph("OPERAÇÕES INDUSTRIAIS & SEGURANÇA")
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

        if self.curriculo.objetivo:
            add_main_title("Objetivo")
            po = cell.add_paragraph(self.curriculo.objetivo)
            po.runs[0].font.size = Pt(9.5)
            po.runs[0].font.color.rgb = RGBColor(71, 85, 105)

        if self.curriculo.experiencias:
            add_main_title("Experiência Profissional")
            for exp in self.curriculo.experiencias:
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
        for s in self.doc.sections:
            s.top_margin = Inches(0.4)
            s.bottom_margin = Inches(0.4)
            s.left_margin = Inches(0.55)
            s.right_margin = Inches(0.55)

    def _add_tech_header(self, emoji: str, titulo: str) -> None:
        p = self.doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(f"{emoji}  {titulo.upper()}")
        r.font.size = Pt(11.5)
        r.font.bold = True
        r.font.color.rgb = self.c_indigo

    def _build_header(self) -> None:
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = tbl.cell(0, 0)
        c.width = Inches(7.4)
        DocxStyleHelper.set_cell_background(c, "4F46E5")
        DocxStyleHelper.set_cell_margins(c, top=240, bottom=220, left=240, right=240)
        DocxStyleHelper.set_cell_borders(c)

        p_h = c.paragraphs[0]
        hr = p_h.add_run(self.curriculo.candidato.nome.upper())
        hr.font.size = Pt(22)
        hr.font.bold = True
        hr.font.color.rgb = self.c_white

        p_tag = c.add_paragraph("AUXILIAR DE PRODUÇÃO • OPERAÇÕES INDUSTRIAIS & LOGÍSTICA")
        p_tag.runs[0].font.size = Pt(10)
        p_tag.runs[0].font.color.rgb = RGBColor(224, 231, 255)

        cand = self.curriculo.candidato
        info = [
            f"📧 {cand.email}" if cand.email else None,
            f"📱 {cand.telefone}" if cand.telefone else None,
            f"📍 {cand.localidade}" if cand.localidade else None,
            f"🌐 {cand.nacionalidade}" if cand.nacionalidade else None,
        ]
        p_ct = c.add_paragraph("    ".join(filter(None, info)))
        p_ct.runs[0].font.size = Pt(9)
        p_ct.runs[0].font.bold = True
        p_ct.runs[0].font.color.rgb = self.c_white

    def _build_objetivo(self) -> None:
        self._add_tech_header("🎯", "Objetivo Profissional")
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = tbl.cell(0, 0)
        c.width = Inches(7.4)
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
        self._add_tech_header("💼", "Experiência Profissional")
        for exp in self.curriculo.experiencias:
            tbl = self.doc.add_table(rows=1, cols=1)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            c = tbl.cell(0, 0)
            c.width = Inches(7.4)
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
            for act in exp.atividades:
                pa = c.add_paragraph(f"✓  {act}")
                pa.paragraph_format.left_indent = Inches(0.15)
                pa.runs[0].font.size = Pt(8.5)

            # Separador entre cards
            p_sep = self.doc.add_paragraph()
            p_sep.paragraph_format.space_before = Pt(0)
            p_sep.paragraph_format.space_after = Pt(2)

    def _build_educacao_certificados(self) -> None:
        self._add_tech_header("🎓", "Formação & Certificações")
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
                    cell.width = Inches(3.65)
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
                        p_dt.runs[0].font.size = Pt(8.5)
                        p_dt.runs[0].font.bold = True
                        p_dt.runs[0].font.color.rgb = self.c_indigo
                    if inst:
                        p_in = cell.add_paragraph(inst)
                        p_in.runs[0].font.size = Pt(9)
                        p_in.runs[0].font.color.rgb = self.c_gray
                    if desc:
                        p_de = cell.add_paragraph(desc)
                        p_de.runs[0].font.size = Pt(8.5)
                        p_de.runs[0].font.color.rgb = self.c_slate

    def _build_habilidades(self) -> None:
        self._add_tech_header("⚡", "Habilidades & Competências")
        tbl = self.doc.add_table(rows=0, cols=2)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        DocxStyleHelper.remove_table_borders(tbl)

        emojis = ["✨", "🚀", "💡", "🤝", "🔍", "🛡️"]
        habs = self.curriculo.habilidades
        for i in range(0, len(habs), 2):
            row = tbl.add_row()
            for col_idx in range(2):
                if i + col_idx < len(habs):
                    idx = i + col_idx
                    emoji = emojis[idx % len(emojis)]
                    cell = row.cells[col_idx]
                    cell.width = Inches(3.65)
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
                    r = p.add_run(f"{emoji}  {habs[idx]}")
                    r.font.size = Pt(9)
                    r.font.bold = True
                    r.font.color.rgb = RGBColor(67, 56, 202)


# ==========================================================
# 5. FACTORY & ORCHESTRATOR / MANAGER
# ==========================================================
class CurriculoGeneratorFactory:
    """Fábrica para instanciar geradores a partir de identificadores."""

    _GENERATORS: Dict[str, Type[AbstractCurriculoGenerator]] = {
        "classico": CurriculoClassicoGenerator,
        "executivo": CurriculoExecutivoGenerator,
        "minimalista": CurriculoMinimalistaGenerator,
        "sidebar": CurriculoSidebarGenerator,
        "tech": CurriculoTechGenerator,
    }

    @classmethod
    def get_generator(cls, modelo_id: str, curriculo: Curriculo) -> AbstractCurriculoGenerator:
        gen_class = cls._GENERATORS.get(modelo_id.lower())
        if not gen_class:
            raise ValueError(f"Modelo desconhecido: '{modelo_id}'. Opções válidas: {list(cls._GENERATORS.keys())}")
        return gen_class(curriculo)

    @classmethod
    def get_all_models(cls) -> Dict[str, str]:
        return {
            "classico": "CV_Modelo_01_Classico.docx",
            "executivo": "CV_Modelo_02_Executivo.docx",
            "minimalista": "CV_Modelo_03_Minimalista.docx",
            "sidebar": "CV_Modelo_04_Sidebar.docx",
            "tech": "CV_Modelo_05_Tech.docx",
        }


class CurriculoManager:
    """Serviço de orquestração para carregamento e geração em lote ou individual."""

    def __init__(self, caminho_json: str, diretorio_saida: str):
        self.caminho_json = caminho_json
        self.diretorio_saida = diretorio_saida
        self.curriculo = Curriculo.from_json(caminho_json)

    def gerar_modelo(self, modelo_id: str) -> str:
        modelos_arquivos = CurriculoGeneratorFactory.get_all_models()
        nome_arquivo = modelos_arquivos.get(modelo_id, f"CV_{modelo_id.capitalize()}.docx")
        caminho_saida = os.path.join(self.diretorio_saida, nome_arquivo)

        generator = CurriculoGeneratorFactory.get_generator(modelo_id, self.curriculo)
        generator.generate(caminho_saida)
        return caminho_saida

    def gerar_todos(self) -> List[str]:
        print("\n🚀 [POO] Gerando todos os modelos de currículo via Strategy & Factory...\n")
        saidas = []
        for modelo_id in CurriculoGeneratorFactory.get_all_models().keys():
            caminho = self.gerar_modelo(modelo_id)
            saidas.append(caminho)
        print("\n🎉 Todos os 5 modelos foram gerados com sucesso utilizando arquitetura POO!\n")
        return saidas


# ==========================================================
# 6. PONTO DE ENTRADA (CLI)
# ==========================================================
if __name__ == "__main__":
    diretorio_atual = os.path.dirname(os.path.abspath(__file__))
    caminho_json_default = os.path.join(diretorio_atual, "dados_cv.json")

    manager = CurriculoManager(
        caminho_json=caminho_json_default,
        diretorio_saida=diretorio_atual
    )
    manager.gerar_todos()
