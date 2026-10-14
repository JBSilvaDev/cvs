"""
Helper utilitário para manipulação estilística de baixo nível (OpenXML) no python-docx.
"""

from docx.shared import Pt
from docx.oxml.ns import qn, nsdecls
from docx.oxml import OxmlElement, parse_xml


class DocxStyleHelper:
    """Utilitário estático para manipulação de estilos e nós XML do Word."""

    @staticmethod
    def set_document_default_font(doc, font_name: str = "Segoe UI", font_size_pt: float = 10.0) -> None:
        """Define a fonte e tamanho padrão de todo o documento no OpenXML."""
        style = doc.styles['Normal']
        font = style.font
        font.name = font_name
        font.size = Pt(font_size_pt)
        if hasattr(style.element, 'rPr') and style.element.rPr is not None:
            rFonts = style.element.rPr.get_or_add_rFonts()
            rFonts.set(qn('w:ascii'), font_name)
            rFonts.set(qn('w:hAnsi'), font_name)
            rFonts.set(qn('w:cs'), font_name)

    @staticmethod
    def set_cell_background(cell, hex_color: str) -> None:
        """Aplica cor de fundo (shading) a uma célula de tabela."""
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
        cell._tc.get_or_add_tcPr().append(shading)

    @staticmethod
    def set_cell_margins(cell, top: int = 120, bottom: int = 120, left: int = 150, right: int = 150) -> None:
        """Aplica paddings internos em uma célula (unidade: dxa)."""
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
        """Define bordas personalizadas para uma célula."""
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
        """Remove todas as bordas padrão de uma tabela."""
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
        """Adiciona uma linha inferior decorativa a um parágrafo."""
        pPr = paragraph._element.get_or_add_pPr()
        pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="{style}" w:sz="{size}" w:space="2" w:color="{color_hex}"/></w:pBdr>')
        pPr.append(pBdr)

    @staticmethod
    def add_top_paragraph_border(paragraph, color_hex: str, size: str = "24") -> None:
        """Adiciona uma linha superior decorativa a um parágrafo."""
        pPr = paragraph._element.get_or_add_pPr()
        pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:top w:val="single" w:sz="{size}" w:space="2" w:color="{color_hex}"/></w:pBdr>')
        pPr.append(pBdr)

