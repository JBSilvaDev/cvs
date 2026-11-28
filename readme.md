# 📄 Gerador de Currículos Profissionais

> 🌐 **Acesse a aplicação online:** [geradorcv.web.app](https://geradorcv.web.app/)  
> 💻 **Repositório GitHub:** [cv's](https://github.com/JBSilvaDev/cvs)

Solução prática e automatizada para criação e personalização de currículos profissionais elegantes, garantindo uma apresentação moderna, atrativa e padronizada para processos seletivos.

---

## 🌟 O que este projeto faz?

Este projeto permite que você mantenha suas informações profissionais organizadas e gere instantaneamente versões atualizadas do seu currículo em **10 estilos visuais modernos e exclusivos**, com pré-visualização interativa em folha A4, impressão direta/salvamento em PDF e exportação para Word (`.docx`).

Agora com suporte completo e interativo para:
- **Aprimoramento Inteligente com IA (Google Gemini):** Botões dedicados para reescrever e otimizar com um clique textos de Sobre Mim, Objetivo Profissional, Resumo e Conquistas de Experiências, Descrições de Cursos e Habilidades.
- **Sobre Mim (Opcional):** Espaço para uma introdução profissional personalizada, destacando perfil e diferenciais.
- **1 a 3 experiências profissionais:** Adicione, edite ou remova experiências de forma dinâmica.
- **Primeira Oportunidade / Sem Experiência:** Caso não possua experiências anteriores, o sistema permite incluir uma mensagem de apresentação personalizada (ex: *"Em busca da primeira oportunidade profissional..."*), mantendo a harmonia visual e o design do currículo.
- **Educação / Formação Acadêmica:** Gerenciamento dinâmico de cursos, escolas/universidades e períodos.
- **Cursos & Certificações:** Seção dedicada para cursos livres, capacitações técnicas, certificações e descrições de competências.

---

## 🎨 10 Modelos Visuais Disponíveis

| Modelo | Estilo / Identidade Visual | Recomendado para |
|---|---|---|
| **01. Clássico Corporativo** | Marinho & Coral (`#2c3e50` / `#e74c3c`), cabeçalho linear e divisores discretos. | Vagas corporativas gerais, administração, logística e indústria. |
| **02. Executivo Elegante** | Azul Petróleo Real & Dourado Âmbar (`#1A365D` / `#C05621`), tipografia nobre e seções em caixas. | Cargos de liderança, supervisão, coordenação e gestão. |
| **03. Minimalista Clean** | Grafite & Verde Floresta (`#111827` / `#059669`), grade assimétrica e design nórdico limpo. | Perfis analíticos, processos, qualidade e busca por objetividade. |
| **04. Sidebar Duas Colunas** | Barra lateral escura (`#1E293B`) com destaque em Ciano e coluna principal clara. | Destacar competências visuais, perfil técnico e organização compacta. |
| **05. Tech & Inovação** | Cartões em Índigo & Roxo Moderno (`#4F46E5` / `#7C3AED`), chips de habilidades e ícones. | Setor de tecnologia, startups, operações modernas e logística 4.0. |
| **06. Moderno Esmeralda** | Verde Esmeralda & Menta (`#064E3B` / `#10B981`), cabeçalho em destaque e badges suaves. | Negócios sustentáveis, consultoria, finanças e posições estratégicas. |
| **07. Tech Midnight** | Midnight & Indigo (`#1A1A2E` / `#6366F1`), header escuro marcante, barra lateral de apoio e tags de skills. | Desenvolvedores de software, engenheiros de dados, RPA e profissionais de tecnologia. |
| **08. Engenharia & Operações** | Grafite Industrial & Laranja Aço (`#0F172A` / `#EA580C`), marcadores técnicos `[01 // ...]`. | Engenharia, manufatura, logística pesada, infraestrutura e obras. |
| **09. Linha do Tempo** | Azul Petróleo & Ciano (`#0E7490` / `#0284C7`), linha do tempo cronológica com nós visuais. | Carreiras com forte evolução e trajetória contínua de crescimento. |
| **10. Compacto ATS Friendly** | Preto & Grafite puro (`#18181B`), leitura linear 100% otimizada para robôs ATS e triagens. | Grandes portais de vagas (Gupy, Workday, Taleo), candidaturas em massa e máxima legibilidade. |

---

## 🚀 Como usar e personalizar

### Opção 1: No Navegador (Online ou Local - Sem Instalar Nada)
1. Acesse diretamente [geradorcv.web.app](https://geradorcv.web.app/) ou abra o arquivo [`index.html`](index.html) no seu navegador.
2. Personalize seus dados pelo formulário dinâmico (com campos para Dados Pessoais, Sobre Mim, Objetivo, Experiências, Educação, Cursos e Habilidades) ou pelo editor JSON.
3. Alterne entre os 10 modelos com visualização instantânea em folha A4 e clique em **"Baixar .docx"** (o documento é compilado localmente no seu navegador via Python WebAssembly) ou **"Imprimir / PDF"**.

### Opção 2: Executando Localmente no Computador
1. **Clone o repositório:**
   ```bash
   git clone https://github.com/JBSilvaDev/cvs.git
   cd cvs
   ```
2. **Abra no navegador (opcional):** Basta dar dois cliques no arquivo [`index.html`](index.html) para abrir a aplicação completa no seu navegador sem precisar de servidor.
3. **Ou utilize via linha de comando (Python):**
   - Personalize seus dados no arquivo `dados_cv.json`.
   - Execute o gerador:
     ```bash
     python main.py
     ```
   - Escolha o modelo desejado pelo menu interativo ou gere todos de uma vez.

---

## 🎯 Vantagens

- **Compatibilidade com Sistemas ATS:** Todos os 10 modelos são estruturados sem emojis ou símbolos decorativos, preservando a identidade visual de cada layout e garantindo leitura limpa por robôs de recrutamento (Gupy, Workday, Taleo, Kenoby, etc.).
- **Privacidade & LGPD Total:** Nenhum dado é enviado para a nuvem ou banco de dados externo. Tudo fica armazenado apenas no seu próprio navegador (`localStorage`).
- **Otimização Assistida por IA:** Integração direta com a API do Google Gemini para transformar descrições simples em textos de alto impacto para recrutadores e sistemas ATS.
- **Feedback Visual Moderno & Fluido:** Animações elegantes de carregamento durante a abertura da página e no processamento em tempo real da IA, proporcionando uma experiência contínua e interativa.
- **Formulário Completo e Interativo:** Campos limpos com exemplos em *placeholders* para digitação direta e sem necessidade de apagar textos pré-existentes, sincronizando em tempo real com o preview.
- **Controle dos Seus Dados:** Botão de **Limpar Dados** para resetar os campos e recomeçar a qualquer momento com preview de exemplo, mantendo sua chave de IA salva com segurança.
- **Sem retrabalho:** Uma única fonte de dados atualiza todos os modelos de uma só vez.
- **Diversidade de escolha:** 10 identidades visuais exclusivas para cada perfil e vaga.
- **Design Profissional:** Tipografia e espaçamentos calibrados para leitura e impressão perfeita.