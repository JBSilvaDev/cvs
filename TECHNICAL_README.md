# 🛠️ Documentação Técnica - Gerador Multi-Modelo de Currículos

Documentação voltada para desenvolvedores sobre a arquitetura modular, padrões de projeto, estrutura de templates, fontes de dados e opções de execução via CLI.

---

## 🏗️ Arquitetura e Estrutura de Diretórios

O projeto adota uma arquitetura em camadas modular com separação clara de responsabilidades (Single Responsibility Principle):

```text
 cvs/
 ├── README.md                          # Documentação funcional para o usuário final
 ├── TECHNICAL_README.md                # Documentação técnica e guia de desenvolvimento
 ├── index.html                         # Aplicação Web SPA (Editor, Live Preview e Pyodide WASM)
 ├── dados_cv.json                      # Fonte de dados centralizada do currículo (JSON Schema)
 ├── main.py                            # Ponto de entrada CLI (Interativo e via Argumentos)
 │
 ├── js/                                # Módulos JavaScript da Aplicação Web
 │   └── previews.js                    # CurriculoPreviews (Renderizadores visuais A4 em HTML/CSS)
 │
 ├── src/                               # Módulos do Core POO (Python)
 │   ├── __init__.py                    # Exportação pública dos componentes do pacote
 │   ├── models.py                      # Entidades de Domínio e Dataclasses
 │   ├── helpers.py                     # DocxStyleHelper (Manipulação de OpenXML)
 │   ├── factory.py                     # CurriculoGeneratorFactory (Factory Pattern)
 │   ├── manager.py                     # CurriculoManager (Orchestrator / Facade)
 │   ├── ai_enhancer.py                 # AIEnhancer (Integração e Prompts com Google Gemini API)
 │   └── generators/                    # Estratégias de Renderização (.docx)
 │       ├── __init__.py
 │       ├── base.py                    # AbstractCurriculoGenerator (Template Method)
 │       ├── classico.py                # CurriculoClassicoGenerator (Modelo 01)
 │       ├── executivo.py               # CurriculoExecutivoGenerator (Modelo 02)
 │       ├── minimalista.py             # CurriculoMinimalistaGenerator (Modelo 03)
 │       ├── sidebar.py                 # CurriculoSidebarGenerator (Modelo 04)
 │       ├── tech.py                    # CurriculoTechGenerator (Modelo 05)
 │       ├── moderno.py                 # CurriculoModernoGenerator (Modelo 06)
 │       ├── tech_midnight.py           # CurriculoTechMidnightGenerator (Modelo 07)
 │       ├── operacoes.py               # CurriculoOperacoesGenerator (Modelo 08)
 │       ├── timeline.py                # CurriculoTimelineGenerator (Modelo 09)
 │       └── compacto.py                # CurriculoCompactoGenerator (Modelo 10)
```

---

## 📦 Dependências

O projeto utiliza **Python 3.8+** e a biblioteca `python-docx`:

```bash
pip install python-docx google-genai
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
  "sobre_mim": "string (opcional - breve resumo do perfil profissional)",
  "objetivo": "string",
  "sem_experiencia_texto": "string (opcional - texto de apresentação caso não possua experiências)",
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

## 🏛️ Padrões de Projeto (Design Patterns)

### 1. Entidades de Domínio ([`src/models.py`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/models.py))
- [`Candidato`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/models.py): Representação tipada do candidato e métodos auxiliares de formatação de contato.
- [`Experiencia`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/models.py): Registros profissionais com listas de realizações (suporta de 1 a 3 experiências).
- [`Educacao`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/models.py): Formação acadêmica regular (curso, instituição, período).
- [`CursoCertificado`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/models.py): Certificações e cursos complementares (com campo opcional de descrição).
- [`Curriculo`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/models.py): Raiz agregadora (`Curriculo.from_json("dados_cv.json")`), com suporte nativo aos atributos opcionais `sobre_mim` e `sem_experiencia_texto`.

### 2. Template Method Pattern ([`src/generators/base.py`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/generators/base.py))
A classe [`AbstractCurriculoGenerator`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/generators/base.py) define o algoritmo esqueleto de geração:
- `generate()` -> `_setup_page()` -> `_build_header()` -> `_build_sobre_mim()` (se preenchido) -> `_build_objetivo()` -> `_build_experiencias()` -> `_build_educacao_certificados()` -> `_build_habilidades()` -> `_save()`.

### 3. Strategy Pattern (Geradores Concretos em [`src/generators/`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/generators/))
Cada estilo visual é isolado em seu próprio módulo:
- [`CurriculoClassicoGenerator`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/generators/classico.py): Clássico Corporativo (Navy & Coral).
- [`CurriculoExecutivoGenerator`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/generators/executivo.py): Executivo Elegante (Deep Blue & Amber).
- [`CurriculoMinimalistaGenerator`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/generators/minimalista.py): Minimalista Clean (Charcoal & Forest Green).
- [`CurriculoSidebarGenerator`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/generators/sidebar.py): Duas Colunas com Dark Sidebar via XML Shading.
- [`CurriculoTechGenerator`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/generators/tech.py): Modern Tech Indigo com cards e badges.
- [`CurriculoModernoGenerator`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/generators/moderno.py): Moderno Esmeralda (Emerald & Mint) com visual contemporâneo.
- [`CurriculoTechMidnightGenerator`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/generators/tech_midnight.py): Tech Midnight (Midnight `#1A1A2E`, Indigo `#6366F1`, Sidebar Cinza `#F4F4F5` e QR Code de Contato).
- [`CurriculoOperacoesGenerator`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/generators/operacoes.py): Engenharia & Operações (Graphite & Orange) com marcadores técnicos.
- [`CurriculoTimelineGenerator`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/generators/timeline.py): Linha do Tempo (Teal & Cyan) com nós cronológicos.
- [`CurriculoCompactoGenerator`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/generators/compacto.py): Compacto ATS Friendly (Black & White) 100% linear.

### 4. Factory Pattern ([`src/factory.py`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/factory.py))
A classe [`CurriculoGeneratorFactory`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/factory.py) mapeia chaves, números (1 a 10) e slugs para suas respectivas classes e metadados.

### 5. Facade / Orchestrator ([`src/manager.py`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/manager.py))
A classe [`CurriculoManager`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/manager.py) encapsula todo o fluxo de ingestão de dados e disparo individual ou em lote.

### 6. XML Style Helper ([`src/helpers.py`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/helpers.py))
A classe [`DocxStyleHelper`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/helpers.py) provê utilitários estáticos para manipulação da árvore OpenXML (`w:shd`, `w:tcBorders`, `w:pBdr`, `w:tcMar`).

### 7. AI Enhancer Module ([`src/ai_enhancer.py`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/ai_enhancer.py))
A classe [`AIEnhancer`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/ai_enhancer.py) implementa a integração direta via biblioteca oficial `google-genai` (`client = genai.Client(api_key=key)`), suportando o novo esquema de chaves de API (`AQ.***`) e roteamento exclusivo pelos modelos da série Gemini 3.x:
- `gemini-3.6-flash`
- `gemini-3.5-flash-lite`
- `gemini-3.1-flash-lite`
- `gemini-3.1-pro-preview`
- `gemini-3-flash-preview`

Otimizações contextuais suportadas:
- `sobre_mim`: Síntese de perfil com foco em maturidade e postura profissional.
- `objetivo`: Objetivos alinhados a vagas com concisão.
- `sem_experiencia`: Apresentação focada em potencial e primeira oportunidade.
- `resumo_experiencia` e `atividades_experiencia`: Verbos de ação e impacto para conquistas.
- `curso_descricao`: Resumos técnicos de aprendizado e competências desenvolvidas.
- `habilidades`: Otimização e expansão de competências comportamentais e técnicas.

---

## 🚀 Opções de Execução da CLI (`main.py`)

O arquivo [`main.py`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/main.py) suporta tanto modo interativo quanto parâmetros de linha de comando:

### 1. Modo Interativo (Menu no Terminal):
```bash
python main.py
```

### 2. Gerar Modelo Específico via Argumento:
```bash
# Pelo número do modelo (1 a 10):
python main.py -m 1
python main.py --model 10

# Pelo nome/slug:
python main.py -m tech
python main.py -m moderno
python main.py -m tech_midnight
```

### 3. Gerar Todos os Modelos:
```bash
python main.py --all
```

---

## ⚡ Aplicação Web Client-Side (Python no Navegador via WebAssembly)

O arquivo [`index.html`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/index.html) é uma aplicação **Single-Page Application (SPA)** 100% estática que executa o código Python diretamente dentro do navegador do usuário, **sem necessidade de nenhum servidor backend**:

- **Runtime WebAssembly:** Utiliza o [Pyodide](https://pyodide.org/) para executar CPython em WebAssembly no navegador.
- **Gerenciador de Pacotes no Browser:** O `micropip` instala a biblioteca `python-docx` em memória virtual durante a inicialização.
- **Carregamento Paralelo & Cache Storage Inteligente (`src/`):** Todos os módulos Python do pacote [`src/`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/src/) são carregados de forma simultânea e assíncrona (`Promise.all`), sendo persistidos no **Cache Storage** do navegador (`cv_python_modules_cache_v1`). Em recargas subsequentes ou offline, a aplicação consulta o cache e revalida na rede apenas se houver alterações, eliminando downloads redundantes e acelerando a inicialização da VM.
- **Módulo Modular de Previews (`js/previews.js`):** As funções de template HTML dos 10 modelos de folha A4 foram desacopladas do [`index.html`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/index.html) e centralizadas no objeto [`CurriculoPreviews`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/js/previews.js), simplificando a manutenção visual de cada design.
- **Bridge JS-Python:** O JavaScript invoca diretamente `CurriculoGeneratorFactory.get_generator(modelo_id, curriculo)` e compila o `.docx` em `/tmp/`.
- **Download Binário sem Servidor:** O Pyodide exporta os bytes gerados via `toJs()` e o JavaScript cria um `Blob` com `URL.createObjectURL` para disparar o download imediato no navegador.

---

## 🔒 Arquitetura de Privacidade, LGPD e Persistência Local

A aplicação adota o princípio de **Privacy by Design** e **Zero-Backend Architecture**:

- **Armazenamento de Dados & API Keys:** Os dados digitados pelo usuário persistem exclusivamente na chave `cv_dados_usuario` do `localStorage` do navegador do cliente. O modelo selecionado é persistido em `cv_modelo_selecionado`, o aceite dos termos em `cv_termo_aceito` e a chave de API do Gemini em `cv_gemini_api_key`.
- **Persistência e Exclusão de Credenciais de IA:** Ao acionar a limpeza dos dados do formulário (`restaurarDadosExemplo`), a chave `cv_gemini_api_key` é propositalmente preservada no `localStorage` por comodidade. O usuário pode excluir a chave a qualquer momento através do botão "Excluir Chave" (`removerChaveIA()`) dentro do modal de configuração de IA.
- **Isolamento Total:** Nenhuma requisição HTTP envia dados de formulário, currículo ou telemetria para servidores terceiros (exceto chamadas diretas client-side do navegador para a API do Google Gemini quando o recurso de IA é explicitamente acionado pelo usuário).
- **Gerenciamento de Estado e Reset:**
  - `restaurarDadosExemplo()`: reinicia o formulário para campos limpos em branco (`DADOS_VAZIOS`), mantendo a chave da IA intacta.
  - `carregarExemploJson()`: carrega os dados completos de demonstração (`DADOS_DEFAULT`).
  - `removerChaveIA()`: apaga permanentemente a chave de API do Gemini do `localStorage` e redefine os indicadores visuais de IA.
- **Modal de Conformidade LGPD (Gate Obrigatório):** Exibido automaticamente como barreira inicial no primeiro acesso (`obrigatorio = true`). O acesso à interface de edição e geração de currículos é condicionado ao aceite explícito dos termos pelo usuário. Em caso de recusa, uma tela de bloqueio orientativa é apresentada até que os termos sejam revisados e aceitos.

---

## 🚀 Deploy & Publicação (Firebase Hosting)

O projeto está configurado para deploy contínuo em hospedagem estática via Firebase Hosting:

- **URL de Produção:** [https://geradorcv.web.app](https://geradorcv.web.app) / [https://geradorcv.firebaseapp.com](https://geradorcv.firebaseapp.com)
- **Configuração:** Gerenciada através dos arquivos [`firebase.json`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/firebase.json) e [`.firebaserc`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/.firebaserc).
- **Comando de Deploy:**
  ```bash
  firebase deploy --only hosting
  ```


