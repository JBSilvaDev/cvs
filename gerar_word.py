import json
import os
import sys
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


def carregar_dados_json(caminho_json: str) -> dict:
    """Carrega os dados do currículo a partir de um arquivo JSON."""
    try:
        with open(caminho_json, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"❌ Erro: Arquivo JSON não encontrado em '{caminho_json}'")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"❌ Erro ao decodificar JSON: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Erro inesperado ao ler o JSON: {e}")
        sys.exit(1)


def adicionar_divisor(doc: Document) -> None:
    """Adiciona uma linha horizontal divisora estilizada."""
    separador = doc.add_paragraph()
    separador_format = separador.paragraph_format
    separador_format.space_before = Pt(6)
    separador_format.space_after = Pt(6)
    pPr = separador._element.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "24")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "E74C3C")
    pBdr.append(bottom)
    pPr.append(pBdr)


def adicionar_titulo_secao(doc: Document, titulo: str, cor: RGBColor, espaco_antes: int = 12) -> None:
    """Adiciona um título padronizado para as seções do documento."""
    p = doc.add_paragraph()
    if espaco_antes > 0:
        p.paragraph_format.space_before = Pt(espaco_antes)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(titulo.upper())
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.color.rgb = cor


def gerar_curriculo_word(dados: dict, caminho_saida: str) -> None:
    """Gera o arquivo .docx formatado dinamicamente com base no dicionário de dados."""
    doc = Document()

    # Configuração das margens da página
    for section in doc.sections:
        section.top_margin = Inches(0.5)
        section.bottom_margin = Inches(0.5)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)

    # Definição da paleta de cores
    cor_primaria = RGBColor(44, 62, 80)       # #2c3e50
    cor_destaque = RGBColor(231, 76, 60)      # #e74c3c
    cor_secundaria = RGBColor(127, 140, 141)  # #7f8c8d

    # ===== HEADER / CABEÇALHO =====
    candidato = dados.get("candidato", {})
    nome = candidato.get("nome", "NOME DO CANDIDATO")
    
    header = doc.add_paragraph()
    header.alignment = WD_ALIGN_PARAGRAPH.CENTER
    header_run = header.add_run(nome.upper())
    header_run.font.size = Pt(24)
    header_run.font.bold = True
    header_run.font.color.rgb = cor_primaria

    # Dados de contato
    info_contato = [
        candidato.get("email"),
        candidato.get("telefone"),
        candidato.get("localidade"),
        candidato.get("nacionalidade")
    ]
    contato_str = " | ".join(filter(None, info_contato))
    if contato_str:
        contato = doc.add_paragraph()
        contato.alignment = WD_ALIGN_PARAGRAPH.CENTER
        contato_run = contato.add_run(contato_str)
        contato_run.font.size = Pt(10)
        contato_run.font.color.rgb = cor_secundaria

    adicionar_divisor(doc)

    # ===== OBJETIVO =====
    objetivo_texto = dados.get("objetivo")
    if objetivo_texto:
        adicionar_titulo_secao(doc, "OBJETIVO", cor_primaria, espaco_antes=6)
        p_obj = doc.add_paragraph(objetivo_texto)
        p_obj.paragraph_format.space_after = Pt(12)
        p_obj.paragraph_format.left_indent = Inches(0.25)

    # ===== EXPERIÊNCIA PROFISSIONAL =====
    experiencias = dados.get("experiencias", [])
    if experiencias:
        adicionar_titulo_secao(doc, "EXPERIÊNCIA PROFISSIONAL", cor_primaria)
        for i, exp in enumerate(experiencias):
            # Cargo
            p_cargo = doc.add_paragraph()
            p_cargo.paragraph_format.space_before = Pt(6 if i == 0 else 12)
            p_cargo.paragraph_format.space_after = Pt(0)
            run_cargo = p_cargo.add_run(exp.get("cargo", ""))
            run_cargo.font.bold = True
            run_cargo.font.size = Pt(11)
            run_cargo.font.color.rgb = cor_primaria

            # Período
            if exp.get("periodo"):
                p_periodo = doc.add_paragraph()
                p_periodo.paragraph_format.space_after = Pt(0)
                run_periodo = p_periodo.add_run(exp.get("periodo"))
                run_periodo.font.italic = True
                run_periodo.font.color.rgb = cor_destaque
                run_periodo.font.size = Pt(10)

            # Empresa e Localidade
            if exp.get("empresa"):
                p_empresa = doc.add_paragraph()
                p_empresa.paragraph_format.space_after = Pt(6)
                run_empresa = p_empresa.add_run(exp.get("empresa"))
                run_empresa.font.size = Pt(10)
                run_empresa.font.color.rgb = cor_secundaria

            # Descrição geral
            if exp.get("descricao"):
                p_desc = doc.add_paragraph(exp.get("descricao"))
                p_desc.paragraph_format.space_after = Pt(6)
                p_desc.paragraph_format.left_indent = Inches(0.25)

            # Atividades / Bullets
            for bullet in exp.get("atividades", []):
                p_bullet = doc.add_paragraph(bullet, style="List Bullet")
                p_bullet.paragraph_format.left_indent = Inches(0.5)
                p_bullet.paragraph_format.space_after = Pt(3)

    # ===== EDUCAÇÃO =====
    educacoes = dados.get("educacao", [])
    if educacoes:
        adicionar_titulo_secao(doc, "EDUCAÇÃO", cor_primaria)
        for i, edu in enumerate(educacoes):
            p_curso = doc.add_paragraph()
            p_curso.paragraph_format.space_before = Pt(6 if i == 0 else 10)
            p_curso.paragraph_format.space_after = Pt(0)
            run_curso = p_curso.add_run(edu.get("curso", ""))
            run_curso.font.bold = True
            run_curso.font.size = Pt(11)
            run_curso.font.color.rgb = cor_primaria

            if edu.get("periodo"):
                p_periodo = doc.add_paragraph()
                p_periodo.paragraph_format.space_after = Pt(0)
                run_periodo = p_periodo.add_run(edu.get("periodo"))
                run_periodo.font.italic = True
                run_periodo.font.color.rgb = cor_destaque
                run_periodo.font.size = Pt(10)

            if edu.get("instituicao"):
                p_escola = doc.add_paragraph()
                p_escola.paragraph_format.space_after = Pt(6)
                run_escola = p_escola.add_run(edu.get("instituicao"))
                run_escola.font.size = Pt(10)
                run_escola.font.color.rgb = cor_secundaria

    # ===== CURSOS E CERTIFICADOS =====
    certificados = dados.get("cursos_certificados", [])
    if certificados:
        adicionar_titulo_secao(doc, "CURSOS E CERTIFICADOS", cor_primaria)
        for i, cert in enumerate(certificados):
            p_cert = doc.add_paragraph()
            p_cert.paragraph_format.space_before = Pt(6 if i == 0 else 10)
            p_cert.paragraph_format.space_after = Pt(0)
            run_cert = p_cert.add_run(cert.get("titulo", ""))
            run_cert.font.bold = True
            run_cert.font.size = Pt(11)
            run_cert.font.color.rgb = cor_primaria

            if cert.get("periodo"):
                p_periodo = doc.add_paragraph()
                p_periodo.paragraph_format.space_after = Pt(0)
                run_periodo = p_periodo.add_run(cert.get("periodo"))
                run_periodo.font.italic = True
                run_periodo.font.color.rgb = cor_destaque
                run_periodo.font.size = Pt(10)

            if cert.get("instituicao"):
                p_local = doc.add_paragraph()
                p_local.paragraph_format.space_after = Pt(6)
                run_local = p_local.add_run(cert.get("instituicao"))
                run_local.font.size = Pt(10)
                run_local.font.color.rgb = cor_secundaria

            if cert.get("descricao"):
                p_desc = doc.add_paragraph(cert.get("descricao"))
                p_desc.paragraph_format.space_after = Pt(10)
                p_desc.paragraph_format.left_indent = Inches(0.25)

    # ===== HABILIDADES =====
    habilidades = dados.get("habilidades", [])
    if habilidades:
        adicionar_titulo_secao(doc, "HABILIDADES", cor_primaria)
        for hab in habilidades:
            p_hab = doc.add_paragraph(hab, style="List Bullet")
            p_hab.paragraph_format.left_indent = Inches(0.25)
            p_hab.paragraph_format.space_after = Pt(4)

    # Salva o arquivo gerado
    doc.save(caminho_saida)
    print(f"✅ Currículo Word gerado com sucesso: {caminho_saida}")


if __name__ == "__main__":
    diretorio_atual = os.path.dirname(os.path.abspath(__file__))
    caminho_json = os.path.join(diretorio_atual, "dados_cv.json")
    caminho_saida = os.path.join(diretorio_atual, "CV_Modelo_Exemplo.docx")

    dados_cv = carregar_dados_json(caminho_json)
    gerar_curriculo_word(dados_cv, caminho_saida)
