from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# Criar documento
doc = Document()

# Configurar margens
sections = doc.sections
for section in sections:
    section.top_margin = Inches(0.5)
    section.bottom_margin = Inches(0.5)
    section.left_margin = Inches(0.75)
    section.right_margin = Inches(0.75)

# Cores
cor_primaria = RGBColor(44, 62, 80)      # #2c3e50
cor_destaque = RGBColor(231, 76, 60)     # #e74c3c
cor_secundaria = RGBColor(127, 140, 141) # #7f8c8d

# ===== HEADER =====
header = doc.add_paragraph()
header.alignment = WD_ALIGN_PARAGRAPH.CENTER
header_run = header.add_run("CARLOS EDUARDO DA SILVA")
header_run.font.size = Pt(24)
header_run.font.bold = True
header_run.font.color.rgb = cor_primaria

# Contato
contato = doc.add_paragraph()
contato.alignment = WD_ALIGN_PARAGRAPH.CENTER
contato_run = contato.add_run("carlos.silva@email.com | (11) 98765-4321 | São Paulo - SP | Brasileiro")
contato_run.font.size = Pt(10)
contato_run.font.color.rgb = cor_secundaria

# Linha separadora
separador = doc.add_paragraph()
separador_format = separador.paragraph_format
separador_format.space_before = Pt(6)
separador_format.space_after = Pt(6)
pPr = separador._element.get_or_add_pPr()
pBdr = OxmlElement('w:pBdr')
bottom = OxmlElement('w:bottom')
bottom.set(qn('w:val'), 'single')
bottom.set(qn('w:sz'), '24')
bottom.set(qn('w:space'), '1')
bottom.set(qn('w:color'), 'E74C3C')
pBdr.append(bottom)
pPr.append(pBdr)

# ===== OBJETIVO =====
titulo_objetivo = doc.add_paragraph()
titulo_objetivo_run = titulo_objetivo.add_run("OBJETIVO")
titulo_objetivo_run.font.size = Pt(12)
titulo_objetivo_run.font.bold = True
titulo_objetivo_run.font.color.rgb = cor_primaria

objetivo = doc.add_paragraph(
    "Posição como Auxiliar de Produção, aplicando habilidades de trabalho em equipe e atenção aos detalhes "
    "para contribuir com eficiência e qualidade dos processos produtivos. Comprometido em aprender e crescer "
    "profissionalmente, priorizando segurança e um ambiente de trabalho positivo."
)
objetivo.paragraph_format.space_after = Pt(12)
objetivo.paragraph_format.left_indent = Inches(0.25)

# ===== EXPERIÊNCIA PROFISSIONAL =====
titulo_exp = doc.add_paragraph()
titulo_exp_run = titulo_exp.add_run("EXPERIÊNCIA PROFISSIONAL")
titulo_exp_run.font.size = Pt(12)
titulo_exp_run.font.bold = True
titulo_exp_run.font.color.rgb = cor_primaria

# Experiência 1
exp1_titulo = doc.add_paragraph()
exp1_titulo.paragraph_format.space_before = Pt(6)
exp1_titulo.paragraph_format.space_after = Pt(0)
exp1_titulo_run = exp1_titulo.add_run("Auxiliar de Produção")
exp1_titulo_run.font.bold = True
exp1_titulo_run.font.size = Pt(11)
exp1_titulo_run.font.color.rgb = cor_primaria

exp1_data = doc.add_paragraph()
exp1_data.paragraph_format.space_after = Pt(0)
exp1_data_run = exp1_data.add_run("Janeiro 2024 - Abril 2025")
exp1_data_run.font.italic = True
exp1_data_run.font.color.rgb = cor_destaque
exp1_data_run.font.size = Pt(10)

exp1_empresa = doc.add_paragraph()
exp1_empresa.paragraph_format.space_after = Pt(6)
exp1_empresa_run = exp1_empresa.add_run("Indústria Alfa Ltda. | São Paulo - SP")
exp1_empresa_run.font.size = Pt(10)
exp1_empresa_run.font.color.rgb = cor_secundaria

exp1_desc = doc.add_paragraph(
    "Atuava na mesa de produção, executando diversas atividades operacionais com precisão e agilidade."
)
exp1_desc.paragraph_format.space_after = Pt(6)
exp1_desc.paragraph_format.left_indent = Inches(0.25)

# Bullet points experiência 1
bullets1 = [
    "Embalagem e organização de pallets",
    "Remoção de etiquetas e identificação de produtos",
    "Finalização de documentação e registro de ordens de produção",
    "Operação da máquina encartuchadeira modelo C130"
]

for bullet in bullets1:
    p = doc.add_paragraph(bullet, style='List Bullet')
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.space_after = Pt(3)

# Experiência 2
exp2_titulo = doc.add_paragraph()
exp2_titulo.paragraph_format.space_before = Pt(12)
exp2_titulo.paragraph_format.space_after = Pt(0)
exp2_titulo_run = exp2_titulo.add_run("Porteiro")
exp2_titulo_run.font.bold = True
exp2_titulo_run.font.size = Pt(11)
exp2_titulo_run.font.color.rgb = cor_primaria

exp2_data = doc.add_paragraph()
exp2_data.paragraph_format.space_after = Pt(0)
exp2_data_run = exp2_data.add_run("Abril 2018 - Janeiro 2024")
exp2_data_run.font.italic = True
exp2_data_run.font.color.rgb = cor_destaque
exp2_data_run.font.size = Pt(10)

exp2_empresa = doc.add_paragraph()
exp2_empresa.paragraph_format.space_after = Pt(6)
exp2_empresa_run = exp2_empresa.add_run("Serviços Beta Segurança | São Paulo - SP")
exp2_empresa_run.font.size = Pt(10)
exp2_empresa_run.font.color.rgb = cor_secundaria

exp2_desc = doc.add_paragraph(
    "Responsável pela segurança e controle de acesso em prédio residencial, exercendo funções de monitoramento, atendimento e fiscalização de normas."
)
exp2_desc.paragraph_format.space_after = Pt(6)
exp2_desc.paragraph_format.left_indent = Inches(0.25)

# Bullet points experiência 2
bullets2 = [
    "Controle de acesso de visitantes e prestadores de serviços",
    "Monitoramento de câmeras de segurança e sistemas de proteção",
    "Registro de entradas e saídas com rigor e precisão",
    "Atendimento cordial aos moradores e manutenção da ordem",
    "Prevenção de incidentes e fiscalização de normas internas"
]

for bullet in bullets2:
    p = doc.add_paragraph(bullet, style='List Bullet')
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.space_after = Pt(3)

# ===== EDUCAÇÃO =====
titulo_edu = doc.add_paragraph()
titulo_edu.paragraph_format.space_before = Pt(12)
titulo_edu_run = titulo_edu.add_run("EDUCAÇÃO")
titulo_edu_run.font.size = Pt(12)
titulo_edu_run.font.bold = True
titulo_edu_run.font.color.rgb = cor_primaria

edu_titulo = doc.add_paragraph()
edu_titulo.paragraph_format.space_before = Pt(6)
edu_titulo.paragraph_format.space_after = Pt(0)
edu_titulo_run = edu_titulo.add_run("Ensino Médio Completo")
edu_titulo_run.font.bold = True
edu_titulo_run.font.size = Pt(11)
edu_titulo_run.font.color.rgb = cor_primaria

edu_data = doc.add_paragraph()
edu_data.paragraph_format.space_after = Pt(0)
edu_data_run = edu_data.add_run("Fevereiro 2007 - Dezembro 2009")
edu_data_run.font.italic = True
edu_data_run.font.color.rgb = cor_destaque
edu_data_run.font.size = Pt(10)

edu_escola = doc.add_paragraph()
edu_escola_run = edu_escola.add_run("E.E. Professor Modelo | São Paulo - SP")
edu_escola_run.font.size = Pt(10)
edu_escola_run.font.color.rgb = cor_secundaria

# ===== CURSOS E CERTIFICADOS =====
titulo_cert = doc.add_paragraph()
titulo_cert.paragraph_format.space_before = Pt(12)
titulo_cert_run = titulo_cert.add_run("CURSOS E CERTIFICADOS")
titulo_cert_run.font.size = Pt(12)
titulo_cert_run.font.bold = True
titulo_cert_run.font.color.rgb = cor_primaria

# Certificado 1
cert1_titulo = doc.add_paragraph()
cert1_titulo.paragraph_format.space_before = Pt(6)
cert1_titulo.paragraph_format.space_after = Pt(0)
cert1_titulo_run = cert1_titulo.add_run("Certificação - Vigilante")
cert1_titulo_run.font.bold = True
cert1_titulo_run.font.size = Pt(11)
cert1_titulo_run.font.color.rgb = cor_primaria

cert1_data = doc.add_paragraph()
cert1_data.paragraph_format.space_after = Pt(0)
cert1_data_run = cert1_data.add_run("Junho 2023 - Agosto 2023")
cert1_data_run.font.italic = True
cert1_data_run.font.color.rgb = cor_destaque
cert1_data_run.font.size = Pt(10)

cert1_local = doc.add_paragraph()
cert1_local.paragraph_format.space_after = Pt(6)
cert1_local_run = cert1_local.add_run("Centro de Capacitação Delta | São Paulo - SP")
cert1_local_run.font.size = Pt(10)
cert1_local_run.font.color.rgb = cor_secundaria

cert1_desc = doc.add_paragraph(
    "Formação completa em vigilância com ênfase em segurança patrimonial e pessoal. Desenvolvimento de habilidades em monitoramento, "
    "prevenção de situações de risco, técnicas de aproximação e atendimento ao público. Conhecimento em legislação de segurança, "
    "procedimentos operacionais e primeiros socorros."
)
cert1_desc.paragraph_format.space_after = Pt(12)
cert1_desc.paragraph_format.left_indent = Inches(0.25)

# Certificado 2
cert2_titulo = doc.add_paragraph()
cert2_titulo.paragraph_format.space_before = Pt(6)
cert2_titulo.paragraph_format.space_after = Pt(0)
cert2_titulo_run = cert2_titulo.add_run("Informática Básica")
cert2_titulo_run.font.bold = True
cert2_titulo_run.font.size = Pt(11)
cert2_titulo_run.font.color.rgb = cor_primaria

cert2_data = doc.add_paragraph()
cert2_data.paragraph_format.space_after = Pt(0)
cert2_data_run = cert2_data.add_run("Agosto 2008 - Dezembro 2008")
cert2_data_run.font.italic = True
cert2_data_run.font.color.rgb = cor_destaque
cert2_data_run.font.size = Pt(10)

cert2_local = doc.add_paragraph()
cert2_local.paragraph_format.space_after = Pt(6)
cert2_local_run = cert2_local.add_run("Instituto TecInfo | São Paulo - SP")
cert2_local_run.font.size = Pt(10)
cert2_local_run.font.color.rgb = cor_secundaria

cert2_desc = doc.add_paragraph(
    "Curso em Informática Básica, com desenvolvimento de habilidades em sistemas operacionais, editores de texto, planilhas eletrônicas "
    "e navegação na internet. Aprendizado no uso de ferramentas digitais, gestão de dados e comunicação virtual para ambiente profissional."
)
cert2_desc.paragraph_format.space_after = Pt(12)
cert2_desc.paragraph_format.left_indent = Inches(0.25)

# ===== HABILIDADES =====
titulo_hab = doc.add_paragraph()
titulo_hab.paragraph_format.space_before = Pt(12)
titulo_hab_run = titulo_hab.add_run("HABILIDADES")
titulo_hab_run.font.size = Pt(12)
titulo_hab_run.font.bold = True
titulo_hab_run.font.color.rgb = cor_primaria

habilidades = [
    "Excelente relacionamento interpessoal",
    "Agilidade e organização",
    "Proatividade",
    "Trabalho em equipe",
    "Atenção aos detalhes",
    "Responsabilidade e comprometimento"
]

for hab in habilidades:
    p = doc.add_paragraph(hab, style='List Bullet')
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.space_after = Pt(4)

# Salvar documento
output_path = r"c:\Users\julianobs\OneDrive - Suzano S A\Area Dev\GitHub\cvs\CV_Modelo_Exemplo.docx"
doc.save(output_path)
print(f"✅ Arquivo Word gerado com sucesso: {output_path}")
