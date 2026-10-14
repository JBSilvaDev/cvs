# 🛠️ Documentação Técnica - Gerador Multi-Modelo de Currículos

Documentação voltada para desenvolvedores sobre a arquitetura, estrutura de templates, fontes de dados e execução do gerador.

---

## 🏗️ Arquitetura e Estrutura de Arquivos

```text
cvs/
├── README.md                     # Documentação funcional para o usuário final
├── TECHNICAL_README.md           # Documentação técnica e guia de desenvolvimento
├── dados_cv.json                 # Fonte de dados centralizada do currículo (JSON Schema)
├── gerar_word.py                 # Engine Python para geração dinâmica dos 5 modelos Word (.docx)
│
├── modelo_01_classico.html       # Template HTML 01: Clássico Corporativo (Navy & Red)
├── modelo_02_executivo.html      # Template HTML 02: Executivo Elegante (Deep Blue & Amber)
├── modelo_03_minimalista.html    # Template HTML 03: Minimalista Clean (Charcoal & Emerald)
├── modelo_04_sidebar.html        # Template HTML 04: Sidebar 2 Colunas (Dark Slate Sidebar)
└── modelo_05_tech.html           # Template HTML 05: Tech & Inovação (Indigo & Modern Violet)
```

---

## 📦 Dependências

O projeto utiliza **Python 3.8+** e a biblioteca `python-docx`:

```bash
pip install python-docx
```

---

## ⚙️ Esquema de Dados (`dados_cv.json`)

```json
{
  "candidato": {
    "nome": "string",
    "email": "string",
    "telefone": "string",
    "localidade": "string",
    "nacionalidade": "string"
  },
  "objetivo": "string",
  "experiencias": [
    {
      "cargo": "string",
      "periodo": "string",
      "empresa": "string",
      "descricao": "string",
      "atividades": ["string"]
    }
  ],
  "educacao": [
    {
      "curso": "string",
      "periodo": "string",
      "instituicao": "string"
    }
  ],
  "cursos_certificados": [
    {
      "titulo": "string",
      "periodo": "string",
      "instituicao": "string",
      "descricao": "string"
    }
  ],
  "habilidades": ["string"]
}
```

---

## 🏛️ Arquitetura Orientada a Objetos (POO)

O script [`gerar_word.py`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/gerar_word.py) foi estruturado seguindo princípios de **Clean Code**, **SOLID** e padrões de projeto consolidados:

### 1. Entidades de Domínio (Dataclasses)
Tipagem estrita e imutabilidade dos dados carregados do JSON:
- [`Candidato`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/gerar_word.py): Dados pessoais e contato.
- [`Experiencia`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/gerar_word.py): Histórico profissional e realizações.
- [`Educacao`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/gerar_word.py): Formação acadêmica.
- [`CursoCertificado`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/gerar_word.py): Cursos livres e certificações.
- [`Curriculo`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/gerar_word.py): Agregador raiz de dados com método fábrica `from_json()`.

### 2. Design Patterns Aplicados
- **Template Method Pattern (`AbstractCurriculoGenerator`)**: Define o ciclo de vida e a ordem de montagem do documento (`gerar()` orquestra setup, cabeçalho, objetivo, experiência, educação, cursos e habilidades).
- **Strategy Pattern (Concrete Generators)**:
  - [`CurriculoClassicoGenerator`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/gerar_word.py): Modelo 01 (Corporativo Navy & Coral).
  - [`CurriculoExecutivoGenerator`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/gerar_word.py): Modelo 02 (Deep Blue & Linhas Amber).
  - [`CurriculoMinimalistaGenerator`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/gerar_word.py): Modelo 03 (Nordic Clean & Charcoal).
  - [`CurriculoSidebarGenerator`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/gerar_word.py): Modelo 04 (Tabela com Shading XML para Sidebar).
  - [`CurriculoTechGenerator`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/gerar_word.py): Modelo 05 (Modern Tech Indigo & Cards).
- **Factory Pattern (`CurriculoGeneratorFactory`)**: Cria instâncias de geradores com base no identificador do modelo.
- **Orchestrator / Facade (`CurriculoManager`)**: Ponto de entrada que carrega os dados e orquestra a exportação de todos os modelos em lote.
- **Helper OpenXML (`DocxStyleHelper`)**: Encapsula a manipulação de baixo nível da árvore XML (`parse_xml`, `w:shd`, `w:tcBorders`, `w:pBdr`, `w:tcMar`).

---

## 🚀 Execução do Script Python

Para gerar simultaneamente todos os 5 modelos em `.docx`:

```bash
python gerar_word.py
```

### Arquivos gerados na saída:
1. `CV_Modelo_01_Classico.docx`
2. `CV_Modelo_02_Executivo.docx`
3. `CV_Modelo_03_Minimalista.docx`
4. `CV_Modelo_04_Sidebar.docx` *(construído via tabela Word estilizada com shading XML)*
5. `CV_Modelo_05_Tech.docx`
