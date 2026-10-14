# 📄 Gerador de Currículos Profissionais

> 🌐 **Acesse a aplicação online:** [geradorcv.web.app](https://geradorcv.web.app/)

Solução prática e automatizada para criação e personalização de currículos profissionais elegantes, garantindo uma apresentação moderna, atrativa e padronizada para processos seletivos.

---

## 🌟 O que este projeto faz?

Este projeto permite que você mantenha suas informações profissionais organizadas em um único lugar (`dados_cv.json`) e gere instantaneamente versões atualizadas do seu currículo em **5 estilos visuais modernos e exclusivos**, tanto em formato Word (`.docx`) quanto em páginas web (`.html`).

Agora com suporte completo e interativo para:
- **Sobre Mim (Opcional):** Espaço para uma introdução profissional personalizada, destacando perfil e diferenciais.
- **1 a 3 experiências profissionais:** Adicione, edite ou remova experiências de forma dinâmica.
- **Primeira Oportunidade / Sem Experiência:** Caso não possua experiências anteriores, o sistema permite incluir uma mensagem de apresentação personalizada (ex: *"Em busca da primeira oportunidade profissional..."*), mantendo a harmonia visual e o design do currículo.
- **Educação / Formação Acadêmica:** Gerenciamento dinâmico de cursos, escolas/universidades e períodos.
- **Cursos & Certificações:** Seção dedicada para cursos livres, capacitações técnicas, certificações e descrições de competências.

---

## 🎨 5 Modelos Visuais Disponíveis

| Modelo | Estilo / Identidade Visual | Recomendado para |
|---|---|---|
| **01. Clássico Corporativo** | Marinho & Coral (`#2c3e50` / `#e74c3c`), cabeçalho linear e divisores discretos. | Vagas corporativas gerais, administração, logística e indústria. |
| **02. Executivo Elegante** | Azul Petróleo Real & Dourado Âmbar (`#1A365D` / `#C05621`), tipografia nobre e seções em caixas. | Cargos de liderança, supervisão, coordenação e gestão. |
| **03. Minimalista Clean** | Grafite & Verde Floresta (`#111827` / `#059669`), grade assimétrica e design nórdico limpo. | Perfis analíticos, processos, qualidade e busca por objetividade. |
| **04. Sidebar Duas Colunas** | Barra lateral escura (`#1E293B`) com destaque em Ciano e coluna principal clara. | Destacar competências visuais, perfil técnico e organização compacta. |
| **05. Tech & Inovação** | Cartões em Índigo & Roxo Moderno (`#4F46E5` / `#7C3AED`), chips de habilidades e ícones. | Setor de tecnologia, startups, operações modernas e logística 4.0. |

---

## 🚀 Como usar e personalizar

### Opção 1: No Navegador (Online ou Local - Sem Instalar Nada)
1. Acesse diretamente [geradorcv.web.app](https://geradorcv.web.app/) ou abra o arquivo [`index.html`](file:///c:/Users/julianobs/OneDrive%20-%20Suzano%20S%20A/Area%20Dev/GitHub/cvs/index.html) no seu navegador.
2. Personalize seus dados pelo formulário dinâmico (com campos para Dados Pessoais, Sobre Mim, Objetivo, Experiências, Educação, Cursos e Habilidades) ou pelo editor JSON.
3. Alterne entre os 5 modelos com visualização instantânea em folha A4 e clique em **"Baixar .docx"** (o documento é compilado localmente no seu navegador via Python WebAssembly) ou **"Imprimir / PDF"**.

### Opção 2: Pelo Terminal / Linha de Comando (Python)
1. **Preencha seus dados:** Abra o arquivo `dados_cv.json` e personalize suas informações.
2. **Execute o gerador:**
   ```bash
   python main.py
   ```
   *Escolha o modelo desejado pelo menu interativo ou gere todos os 5 modelos de uma só vez.*

---

## 🎯 Vantagens

- **Privacidade & LGPD Total:** Nenhum dado é enviado para a nuvem ou banco de dados externo. Tudo fica armazenado apenas no seu próprio navegador (`localStorage`).
- **Controle dos Seus Dados:** Botão de **Limpar / Resetar Dados** para restaurar o modelo de exemplo ou limpar todo o formulário a qualquer momento.
- **100% Client-Side:** Funciona direto no navegador sem necessidade de servidor ou backend.
- **Flexível para todos os perfis:** Adaptado tanto para profissionais com histórico de atuação (1 a 3 experiências) quanto para quem busca a primeira oportunidade.
- **Formulário Completo e Interativo:** Adicione dinamicamente experiências, formações e certificados com sincronização em tempo real.
- **Sem retrabalho:** Uma única fonte de dados atualiza todos os modelos de uma só vez.
- **Diversidade de escolha:** 5 identidades visuais exclusivas para cada perfil e vaga.
- **Design Profissional:** Tipografia e espaçamentos calibrados para leitura e impressão perfeita.