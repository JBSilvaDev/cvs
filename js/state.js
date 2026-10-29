// ==========================================================
// ESTADO GLOBAL E DADOS PADRÃO DA APLICAÇÃO
// ==========================================================

console.log('%c🚀 [Init] Inicializando estado global e estruturas de dados...', 'color: #6366f1; font-weight: bold;');

// Variáveis de Estado Global
var dadosCV = null;
var modeloSelecionado = '1';
var pyodideInstance = null;
var pyodideReady = false;
var pyodideInitPromise = null;
var termosObrigatorio = false;

// DADOS PADRÃO (FICTÍCIOS PARA DEMONSTRAÇÃO / FALLBACK)
var DADOS_DEFAULT = {
  "candidato": {
    "nome": "CARLOS EDUARDO DA SILVA",
    "email": "carlos.silva@email.com",
    "telefone": "(11) 98765-4321",
    "localidade": "São Paulo - SP",
    "nacionalidade": "Brasileiro"
  },
  "objetivo": "Posição como Auxiliar de Produção, aplicando habilidades de trabalho em equipe e atenção aos detalhes para contribuir com eficiência e qualidade dos processos produtivos. Comprometido em aprender e crescer profissionalmente, priorizando segurança e um ambiente de trabalho positivo.",
  "sobre_mim": "Profissional proativo e pontual, com facilidade de adaptação a rotinas industriais e operacionais. Focado em manter a qualidade, organização e segurança do ambiente de trabalho.",
  "sem_experiencia_texto": "Em busca da primeira oportunidade profissional para aplicar conhecimentos, demonstrar dedicação e aprender novas funções com agilidade e responsabilidade.",
  "experiencias": [
    {
      "cargo": "Auxiliar de Produção",
      "periodo": "Janeiro 2024 - Abril 2025",
      "empresa": "Indústria Alfa Ltda. | São Paulo - SP",
      "descricao": "Atuava na mesa de produção, executando diversas atividades operacionais com precisão e agilidade.",
      "atividades": [
        "Embalagem e organização de pallets",
        "Remoção de etiquetas e identificação de produtos",
        "Finalização de documentação e registro de ordens de produção",
        "Operação da máquina encartuchadeira modelo C130"
      ]
    }
  ],
  "educacao": [
    {
      "curso": "Ensino Médio Completo",
      "periodo": "Fevereiro 2007 - Dezembro 2009",
      "instituicao": "E.E. Professor Modelo | São Paulo - SP"
    }
  ],
  "cursos_certificados": [
    {
      "titulo": "Certificação - Vigilante",
      "periodo": "Junho 2023 - Agosto 2023",
      "instituicao": "Centro de Capacitação Delta | São Paulo - SP",
      "descricao": "Formação completa em vigilância com ênfase em segurança patrimonial e pessoal. Desenvolvimento de habilidades em monitoramento, prevenção de situações de risco e atendimento ao público."
    },
    {
      "titulo": "Informática Básica",
      "periodo": "Agosto 2008 - Dezembro 2008",
      "instituicao": "Instituto TecInfo | São Paulo - SP",
      "descricao": "Curso em Informática Básica, com desenvolvimento de habilidades em sistemas operacionais, editores de texto, planilhas eletrônicas e navegação na internet."
    }
  ],
  "habilidades": [
    "Excelente relacionamento interpessoal",
    "Agilidade e organização",
    "Proatividade",
    "Trabalho em equipe",
    "Atenção aos detalhes",
    "Responsabilidade e comprometimento"
  ]
};

// DADOS VAZIOS PARA INÍCIO LIMPO
var DADOS_VAZIOS = {
  "candidato": {
    "nome": "",
    "email": "",
    "telefone": "",
    "localidade": "",
    "nacionalidade": ""
  },
  "sobre_mim": "",
  "objetivo": "",
  "sem_experiencia_ativo": false,
  "sem_experiencia_texto": "Em busca da primeira oportunidade profissional para aplicar conhecimentos, demonstrar dedicação e aprender novas funções com agilidade e responsabilidade.",
  "experiencias": [],
  "educacao": [],
  "cursos_certificados": [],
  "habilidades": []
};

// Expor explicitamente no objeto window para máxima compatibilidade
window.DADOS_DEFAULT = DADOS_DEFAULT;
window.DADOS_VAZIOS = DADOS_VAZIOS;
window.dadosCV = dadosCV;
window.modeloSelecionado = modeloSelecionado;

console.log('%c✅ [State] Estruturas DADOS_DEFAULT e DADOS_VAZIOS prontas.', 'color: #10b981;');

