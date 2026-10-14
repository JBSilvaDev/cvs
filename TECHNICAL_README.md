# 🛠️ Documentação Técnica - Gerador de Currículos

Documentação voltada para desenvolvedores sobre a arquitetura, estrutura de dados e execução dos scripts do repositório.

---

## 🏗️ Arquitetura e Estrutura de Arquivos

```text
cvs/
├── README.md               # Documentação funcional para o usuário final
├── TECHNICAL_README.md     # Documentação técnica e guia de desenvolvimento
├── dados_cv.json           # Fonte de dados centralizada do currículo (JSON Schema)
├── gerar_word.py           # Script Python para geração dinâmica do documento Word (.docx)
└── modelo_01.html          # Template HTML5/CSS3 responsivo para visualização e impressão
```

---

## 📦 Dependências

O projeto utiliza **Python 3.8+** e a biblioteca de manipulação de documentos OpenXML:

```bash
pip install python-docx
```

---

## ⚙️ Esquema de Dados (`dados_cv.json`)

O arquivo `dados_cv.json` serve como *Single Source of Truth* para os dados do candidato:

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

## 🚀 Execução do Script

Para gerar o documento `.docx` com base nos dados do JSON:

```bash
python gerar_word.py
```

### Fluxo de Execução:
1. `carregar_dados_json()`: Lê e valida o arquivo `dados_cv.json` localizado no mesmo diretório do script, com tratamento de exceções (`FileNotFoundError`, `JSONDecodeError`).
2. `gerar_curriculo_word()`:
   - Inicializa a instância `Document()`.
   - Ajusta margens e paleta de cores (`#2c3e50`, `#e74c3c`, `#7f8c8d`).
   - Insere cabeçalho e divisor XML customizado via `w:pBdr`.
   - Itera dinamicamente sobre as coleções (`experiencias`, `educacao`, `cursos_certificados`, `habilidades`).
   - Salva o arquivo de saída `CV_Modelo_Exemplo.docx`.

