// ==========================================================
// MÓDULO GEMINI CLIENT — Integração com a API do Google Gemini
// Responsável por validação de credenciais, requisições de IA,
// modais de configuração, overlay de carregamento e logs
// ==========================================================

// ==========================================
    // INTEGRAÇÃO INTELIGENTE: GOOGLE GEMINI IA
    // ==========================================
    function obterChaveGemini() {
      try {
        return localStorage.getItem('cv_gemini_api_key') || '';
      } catch (e) {
        return '';
      }
    }

    function atualizarStatusIA() {
      const dot = document.getElementById('ia-status-dot');
      const txt = document.getElementById('ia-status-text');
      const chave = obterChaveGemini();

      if (chave && chave.trim().length > 10) {
        if (dot) dot.className = "w-2 h-2 rounded-full bg-emerald-500 shadow-[0_0_8px_rgba(16,185,129,0.8)]";
        if (txt) txt.textContent = "IA Ativa";
      } else {
        if (dot) dot.className = "w-2 h-2 rounded-full bg-slate-400";
        if (txt) txt.textContent = "Gemini IA";
      }
    }

    function abrirModalIA() {
      const modal = document.getElementById('modal-gemini-ia');
      const input = document.getElementById('gemini-api-key-input');
      const statusBox = document.getElementById('gemini-test-status');
      const btnRemover = document.getElementById('btn-remover-chave-ia');
      const chaveAtual = obterChaveGemini();

      if (input) input.value = chaveAtual;
      if (statusBox) statusBox.classList.add('hidden');

      if (btnRemover) {
        if (chaveAtual && chaveAtual.trim().length > 0) {
          btnRemover.classList.remove('hidden');
        } else {
          btnRemover.classList.add('hidden');
        }
      }

      if (modal) {
        modal.classList.remove('hidden');
        lucide.createIcons();
      }
    }

    function fecharModalIA() {
      const modal = document.getElementById('modal-gemini-ia');
      if (modal) modal.classList.add('hidden');
    }

    function removerChaveIA() {
      try {
        localStorage.removeItem('cv_gemini_api_key');
      } catch (e) {}

      const input = document.getElementById('gemini-api-key-input');
      if (input) input.value = '';

      const btnRemover = document.getElementById('btn-remover-chave-ia');
      if (btnRemover) btnRemover.classList.add('hidden');

      const statusBox = document.getElementById('gemini-test-status');
      if (statusBox) {
        statusBox.className = "p-3 rounded-xl bg-slate-100 border border-slate-200 text-slate-700 text-xs flex items-center gap-2";
        statusBox.innerHTML = `<i data-lucide="info" class="w-4 h-4 text-slate-500 shrink-0"></i> <span>Chave de API excluída do seu navegador.</span>`;
        statusBox.classList.remove('hidden');
      }

      atualizarStatusIA();
      showToast("Chave de API excluída com sucesso!", "info");
      lucide.createIcons();

      setTimeout(() => {
        fecharModalIA();
      }, 1000);
    }

// HELPERS VISUAIS: OVERLAY DE LOADING DA IA
    function mostrarLoadingIA(titulo = "Aprimorando com IA...", subtitulo = "Analisando contexto e reescrevendo com padrão executivo ATS.") {
      const overlay = document.getElementById('ia-loading-overlay');
      const titleEl = document.getElementById('ia-loading-title');
      const descEl = document.getElementById('ia-loading-desc');
      const stepEl = document.getElementById('ia-loading-step');
      if (titleEl) titleEl.textContent = titulo;
      if (descEl) descEl.textContent = subtitulo;
      if (stepEl) stepEl.textContent = "Conectando ao Google Gemini 3.x...";
      if (overlay) {
        overlay.classList.remove('hidden');
        overlay.classList.add('flex');
      }
      if (window.lucide) lucide.createIcons();
    }

    function atualizarPassoLoadingIA(passo) {
      const stepEl = document.getElementById('ia-loading-step');
      if (stepEl) stepEl.textContent = passo;
    }

    function esconderLoadingIA() {
      const overlay = document.getElementById('ia-loading-overlay');
      if (overlay) {
        overlay.classList.add('hidden');
        overlay.classList.remove('flex');
      }
    }

    async function testarESalvarChaveIA() {
      const input = document.getElementById('gemini-api-key-input');
      const btn = document.getElementById('btn-testar-salvar-ia');
      const statusBox = document.getElementById('gemini-test-status');
      const key = (input ? input.value : '').trim();

      if (!key) {
        showToast("Digite uma chave de API do Gemini válida.", "warning");
        return;
      }

      console.log('%c🔑 [IA Gemini] 1/3 - Iniciando validação de chave de API...', 'color: #6366f1; font-weight: bold;');
      const oldText = btn.innerHTML;
      btn.disabled = true;
      btn.innerHTML = `<i data-lucide="loader-2" class="w-4 h-4 animate-spin"></i> <span>Validando Chave...</span>`;
      lucide.createIcons();

      try {
        const modelsToTry = [
          'gemini-3.6-flash',
          'gemini-3.5-flash-lite',
          'gemini-3.1-flash-lite',
          'gemini-3.1-pro-preview',
          'gemini-3-flash-preview'
        ];
        let validated = false;
        let lastErrMsg = '';
        let modeloValidado = '';

        for (const model of modelsToTry) {
          console.log(`%c🌐 [IA Gemini] 2/3 - Testando conexão com modelo '${model}'...`, 'color: #3b82f6;');
          try {
            const testUrl = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent?key=${encodeURIComponent(key)}`;
            const resp = await fetch(testUrl, {
              method: 'POST',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify({
                contents: [{ parts: [{ text: "Responda apenas 'OK'." }] }]
              })
            });

            if (resp.ok) {
              validated = true;
              modeloValidado = model;
              console.log(`%c✓ [IA Gemini] Resposta 200 OK obtida do modelo '${model}'!`, 'color: #10b981;');
              break;
            } else {
              const errData = await resp.json().catch(() => ({}));
              lastErrMsg = errData.error?.message || `Erro HTTP ${resp.status}`;
              console.warn(`[IA Gemini] Modelo '${model}' retornou HTTP ${resp.status}: ${lastErrMsg}`);
            }
          } catch (err) {
            lastErrMsg = err.message;
            console.warn(`[IA Gemini] Falha de rede no modelo '${model}': ${lastErrMsg}`);
          }
        }

        if (!validated) {
          throw new Error(lastErrMsg || "Não foi possível validar a chave de API.");
        }

        // Salva com segurança no LocalStorage
        try {
          localStorage.setItem('cv_gemini_api_key', key);
        } catch (e) {}

        console.log(`%c✨ [IA Gemini] 3/3 - Chave ativada e salva com sucesso! Modelo ativo: ${modeloValidado}`, 'color: #10b981; font-weight: bold;');

        const btnRemover = document.getElementById('btn-remover-chave-ia');
        if (btnRemover) btnRemover.classList.remove('hidden');

        atualizarStatusIA();
        if (statusBox) {
          statusBox.className = "p-3 rounded-xl bg-emerald-50 border border-emerald-200 text-emerald-800 text-xs flex items-center gap-2";
          statusBox.innerHTML = `<i data-lucide="check-circle-2" class="w-4 h-4 text-emerald-600 shrink-0"></i> <span>Chave validada via ${modeloValidado}! Os recursos de IA estão ativos.</span>`;
          statusBox.classList.remove('hidden');
        }
        showToast("Chave Gemini API conectada com sucesso!", "success");
        lucide.createIcons();

        setTimeout(() => {
          fecharModalIA();
        }, 1200);

      } catch (err) {
        console.error("❌ [IA Gemini] Erro ao validar chave de API:", err);
        if (statusBox) {
          statusBox.className = "p-3 rounded-xl bg-rose-50 border border-rose-200 text-rose-800 text-xs flex items-center gap-2";
          statusBox.innerHTML = `<i data-lucide="alert-circle" class="w-4 h-4 text-rose-600 shrink-0"></i> <span>Falha ao validar chave: ${err.message}</span>`;
          statusBox.classList.remove('hidden');
        }
        showToast("Falha na validação da chave Gemini.", "error");
        lucide.createIcons();
      } finally {
        btn.disabled = false;
        btn.innerHTML = oldText;
        lucide.createIcons();
      }
    }

    // DISPATCHER DE MELHORIA COM IA NOS CAMPOS DO FORMULÁRIO
    async function melhorarCampoComIA(tipo, params = {}) {
      const key = obterChaveGemini();
      if (!key) {
        abrirModalIA();
        showToast("Conecte sua chave de API gratuita do Google Gemini para aprimorar com IA.", "warning");
        return;
      }

      // Identifica o botão disparador para dar feedback visual no elemento clicado
      const btnDisparador = (window.event && window.event.currentTarget) ? window.event.currentTarget : null;
      let btnOriginalHtml = "";
      if (btnDisparador) {
        btnOriginalHtml = btnDisparador.innerHTML;
        btnDisparador.disabled = true;
        btnDisparador.innerHTML = `<i data-lucide="loader-2" class="w-3 h-3 animate-spin text-indigo-600"></i><span class="text-indigo-600 font-semibold text-[10px]">Aprimorando...</span>`;
        if (window.lucide) lucide.createIcons();
      }

      // Nomes amigáveis para exibição no overlay
      const nomesCampos = {
        'sobre_mim': 'Sobre Mim',
        'objetivo': 'Objetivo Profissional',
        'sem_experiencia': 'Apresentação Inicial',
        'resumo_experiencia': 'Resumo da Experiência',
        'atividades_experiencia': 'Atividades e Conquistas',
        'curso_descricao': 'Competências do Curso',
        'habilidades': 'Habilidades e Competências'
      };
      const nomeAmigavel = nomesCampos[tipo] || 'Campo do Currículo';

      // Dispara o overlay de loading visual na tela
      mostrarLoadingIA(`Aprimorando ${nomeAmigavel}...`, "O Gemini está analisando o contexto e reescrevendo o texto.");

      console.group(`%c🤖 [Gemini IA] 1/5 - Solicitação de Aprimoramento: ${nomeAmigavel.toUpperCase()}`, 'color: #6366f1; font-weight: bold; font-size: 13px; padding: 2px 4px;');
      console.log(`%c👉 Campo acionado:`, 'color: #3b82f6; font-weight: bold;', tipo, params);

      const objetivoGeral = (document.getElementById('form-objetivo')?.value || dadosCV.objetivo || '').trim();
      const sobreMimGeral = (document.getElementById('form-sobre-mim')?.value || dadosCV.sobre_mim || '').trim();
      const cargosRecentes = (dadosCV.experiencias || [])
        .map(e => e.cargo)
        .filter(Boolean)
        .slice(0, 2)
        .join(' / ');
      const formacaoPrincipal = (dadosCV.educacao || [])
        .map(e => e.curso)
        .filter(Boolean)
        .slice(0, 1)
        .join('');

      let elementoAlvo = null;
      let textoOriginal = "";
      let contextoCargo = "";
      let contextoEmpresa = "";
      let userPrompt = "";

      const systemPrompt = `Você é um especialista sênior em recrutamento, RH corporativo e otimização de currículos para sistemas ATS e recrutadores humanos.
REGRA FUNDAMENTAL E ABSOLUTA: O candidato redigiu o texto com base nas suas experiências, atividades, vivências e intenções REAIS.
Você DEVE ler com atenção o que ele escreveu, entender as tarefas, o cargo, a empresa e o objetivo, e MELHORAR o texto preservando a essência e os fatos informados.
NÃO descarte o que o usuário escreveu e NÃO invente uma história ou experiência fictícia aleatória do zero.
Sua missão é aperfeiçoar o vocabulário, aplicar verbos de ação fortes, eliminar repetições, corrigir pontuação/gramática e estruturar o texto para um padrão executivo de alto impacto.

FORMATO OBRIGATÓRIO DE RESPOSTA:
Estruture sua resposta estritamente nas seguintes seções:
---RACIOCINIO---
Explique de forma objetiva em 2 ou 3 tópicos o que você identificou no texto original e quais melhorias estruturais foram aplicadas.

---JUSTIFICATIVA---
Explique de forma resumida o impacto dessa reformulação para recrutadores humanos e filtros de triagem ATS.

---TEXTO_FINAL---
Retorne exclusivamente o texto aprimorado final pronto para o currículo.`;

      if (tipo === 'sobre_mim') {
        elementoAlvo = document.getElementById('form-sobre-mim');
        textoOriginal = (elementoAlvo ? elementoAlvo.value : (dadosCV.sobre_mim || '')).trim();
        contextoCargo = cargosRecentes || objetivoGeral || 'Geral';
        contextoEmpresa = 'Perfil Profissional';

        if (textoOriginal) {
          userPrompt = `Aprimore o texto 'Sobre Mim' redigido pelo candidato, interpretando o que ele escreveu sobre sua trajetória e diferenciais:

` +
            `TEXTO DIGITADO PELO CANDIDATO:
"${textoOriginal}"

` +
            `CONTEXTO DO CANDIDATO:
` +
            `- Objetivo pretendido: ${objetivoGeral || 'Não informado'}
` +
            `- Cargos exercidos: ${cargosRecentes || 'Não informado'}
` +
            `- Formação: ${formacaoPrincipal || 'Não informada'}

` +
            `INSTRUÇÕES DE ESCRITA:
` +
            `1. Mantenha os diferenciais, experiências e características reais descritos pelo candidato.
` +
            `2. Reescreva em 1 ou 2 parágrafos concisos e fluidos (3 a 5 linhas), com tom profissional, confiante e colaborativo no bloco TEXTO_FINAL.`;
        } else {
          userPrompt = `Crie um resumo profissional 'Sobre Mim' atrativo (1 a 2 parágrafos curtos) no bloco TEXTO_FINAL com base no perfil:
` +
            `- Objetivo: ${objetivoGeral || 'Área profissional'}
` +
            `- Experiência em: ${cargosRecentes || 'Diversas áreas'}
` +
            `- Formação: ${formacaoPrincipal || 'Ensino'}`;
        }

      } else if (tipo === 'objetivo') {
        elementoAlvo = document.getElementById('form-objetivo');
        textoOriginal = (elementoAlvo ? elementoAlvo.value : (dadosCV.objetivo || '')).trim();
        contextoCargo = cargosRecentes || 'Profissional';
        contextoEmpresa = 'Geral';

        if (textoOriginal) {
          userPrompt = `Aprimore o 'Objetivo Profissional' redigido pelo candidato:

` +
            `TEXTO DIGITADO PELO CANDIDATO:
"${textoOriginal}"

` +
            `CONTEXTO:
- Perfil / Área de atuação: ${cargosRecentes || 'Geral'}

` +
            `INSTRUÇÕES:
` +
            `1. Mantenha a área ou cargo que o candidato especificou.
` +
            `2. Reescreva em 1 parágrafo conciso (2 a 3 frases) com foco na contribuição para a empresa no bloco TEXTO_FINAL.`;
        } else {
          userPrompt = `Elabore um Objetivo Profissional direto e atrativo (1 parágrafo conciso, 2 a 3 frases) no bloco TEXTO_FINAL focado no cargo: ${cargosRecentes || 'sua área de atuação'}.`;
        }

      } else if (tipo === 'sem_experiencia') {
        elementoAlvo = document.getElementById('form-sem-experiencia-texto');
        textoOriginal = (elementoAlvo ? elementoAlvo.value : (dadosCV.sem_experiencia_texto || '')).trim();
        contextoCargo = objetivoGeral || 'Primeira Oportunidade';
        contextoEmpresa = 'Início de Carreira';

        if (textoOriginal) {
          userPrompt = `Aprimore o texto de apresentação do candidato que está em busca da primeira oportunidade ou transição:

` +
            `TEXTO DIGITADO PELO CANDIDATO:
"${textoOriginal}"

` +
            `CONTEXTO:
- Objetivo pretendido: ${objetivoGeral || 'Primeiro Emprego'}
` +
            `- Formação: ${formacaoPrincipal || 'Ensino Médio / Graduação'}

` +
            `INSTRUÇÕES:
` +
            `Reescreva em 1 parágrafo motivado, pontuando dedicação, facilidade de aprendizado e responsabilidade no bloco TEXTO_FINAL.`;
        } else {
          userPrompt = `Elabore um texto formal e motivado de apresentação para primeira oportunidade profissional (1 parágrafo de 2 a 3 frases) no bloco TEXTO_FINAL.`;
        }

      } else if (tipo === 'resumo_experiencia') {
        const idx = params.index;
        elementoAlvo = document.getElementById(`exp-resumo-${idx}`);
        const cargoEl = document.getElementById(`exp-cargo-${idx}`);
        const empresaEl = document.getElementById(`exp-empresa-${idx}`);

        const cargo = (cargoEl ? cargoEl.value : (dadosCV.experiencias?.[idx]?.cargo || '')).trim();
        const empresa = (empresaEl ? empresaEl.value : (dadosCV.experiencias?.[idx]?.empresa || '')).trim();
        textoOriginal = (elementoAlvo ? elementoAlvo.value : (dadosCV.experiencias?.[idx]?.descricao || '')).trim();
        contextoCargo = cargo || 'Cargo da Experiência';
        contextoEmpresa = empresa || 'Empresa';

        if (textoOriginal) {
          userPrompt = `Aprimore a síntese/resumo das responsabilidades da experiência profissional:

` +
            `CARGO: ${cargo || 'Profissional'}
` +
            `EMPRESA: ${empresa || 'Empresa'}
` +
            `TEXTO DIGITADO PELO CANDIDATO:
"${textoOriginal}"

` +
            `INSTRUÇÕES:
` +
            `1. Analise exatamente o que o candidato escreveu que fazia nesta empresa.
` +
            `2. Reescreva em 1 frase formal, técnica e concisa no bloco TEXTO_FINAL destacando o escopo e relevância da atuação.`;
        } else {
          userPrompt = `Gere 1 frase formal e objetiva que sintetize as principais responsabilidades para a função de '${cargo}' na empresa '${empresa}' no bloco TEXTO_FINAL.`;
        }

      } else if (tipo === 'atividades_experiencia') {
        const idx = params.index;
        elementoAlvo = document.getElementById(`exp-atividades-${idx}`);
        const cargoEl = document.getElementById(`exp-cargo-${idx}`);
        const empresaEl = document.getElementById(`exp-empresa-${idx}`);
        const resumoEl = document.getElementById(`exp-resumo-${idx}`);

        const cargo = (cargoEl ? cargoEl.value : (dadosCV.experiencias?.[idx]?.cargo || '')).trim();
        const empresa = (empresaEl ? empresaEl.value : (dadosCV.experiencias?.[idx]?.empresa || '')).trim();
        const resumo = (resumoEl ? resumoEl.value : (dadosCV.experiencias?.[idx]?.descricao || '')).trim();
        textoOriginal = (elementoAlvo ? elementoAlvo.value : ((dadosCV.experiencias?.[idx]?.atividades || []).join('\n'))).trim();
        contextoCargo = cargo || 'Cargo da Experiência';
        contextoEmpresa = empresa || 'Empresa';

        if (textoOriginal) {
          userPrompt = `Aprimore a lista de atividades e conquistas profissionais para a seguinte experiência:

` +
            `CARGO: ${cargo || 'Função'}
` +
            `EMPRESA: ${empresa || 'Empresa'}
` +
            `RESUMO DA FUNÇÃO: ${resumo || 'Atuação no setor'}

` +
            `ATIVIDADES DIGITADAS PELO CANDIDATO:
${textoOriginal}

` +
            `INSTRUÇÕES OBRIGATÓRIAS:
` +
            `1. Leia atentamente CADA atividade/tarefa que o usuário digitou.
` +
            `2. Transforme e reescreva CADA item em um tópico profissional de alto impacto para recrutadores, PRESERVANDO o que ele realmente executava.
` +
            `3. Inicie cada item com verbos de ação fortes no infinitivo ou pretérito (ex: Desenvolver, Coordenar, Realizar, Otimizar, Apoiar, Monitorar, Executar).
` +
            `4. Retorne APENAS as frases aprimoradas, UMA POR LINHA no bloco TEXTO_FINAL, sem marcadores (sem -, *, • ou números no início).`;
        } else {
          userPrompt = `Gere de 3 a 5 principais atividades e conquistas de alto impacto para a função de '${cargo}' na empresa '${empresa}' (Resumo: ${resumo}). Inicie cada item com verbo de ação. Retorne cada atividade em uma nova linha no bloco TEXTO_FINAL, sem marcadores ou números.`;
        }

      } else if (tipo === 'curso_descricao') {
        const idx = params.index;
        elementoAlvo = document.getElementById(`curso-descricao-${idx}`);
        const titEl = document.getElementById(`curso-titulo-${idx}`);
        const instEl = document.getElementById(`curso-instituicao-${idx}`);

        const titulo = (titEl ? titEl.value : (dadosCV.cursos_certificados?.[idx]?.titulo || '')).trim();
        const instituicao = (instEl ? instEl.value : (dadosCV.cursos_certificados?.[idx]?.instituicao || '')).trim();
        textoOriginal = (elementoAlvo ? elementoAlvo.value : (dadosCV.cursos_certificados?.[idx]?.descricao || '')).trim();
        contextoCargo = titulo || 'Curso/Certificação';
        contextoEmpresa = instituicao || 'Instituição';

        if (textoOriginal) {
          userPrompt = `Aprimore a descrição das competências e aprendizados do curso:

` +
            `CURSO: ${titulo || 'Curso'}
` +
            `INSTITUIÇÃO: ${instituicao || 'Instituição'}
` +
            `TEXTO DIGITADO PELO CANDIDATO:
"${textoOriginal}"

` +
            `INSTRUÇÕES:
` +
            `1. Entenda os conhecimentos e ferramentas que o candidato relatou ter aprendido.
` +
            `2. Reescreva em 1 ou 2 frases profissionais valorizando a aplicação prática dessas competências no ambiente de trabalho no bloco TEXTO_FINAL.`;
        } else {
          userPrompt = `Descreva em 1 ou 2 frases profissionais as principais competências e conhecimentos práticos adquiridos no curso '${titulo}' (${instituicao}) no bloco TEXTO_FINAL.`;
        }

      } else if (tipo === 'habilidades') {
        elementoAlvo = document.getElementById('form-habilidades');
        textoOriginal = (elementoAlvo ? elementoAlvo.value : ((dadosCV.habilidades || []).join(', '))).trim();
        contextoCargo = cargosRecentes || objetivoGeral || 'Geral';
        contextoEmpresa = 'Competências';

        if (textoOriginal) {
          userPrompt = `Aprimore e padronize a lista de competências e habilidades do candidato:

` +
            `HABILIDADES DIGITADAS PELO CANDIDATO:
"${textoOriginal}"

` +
            `CONTEXTO DO PERFIL:
` +
            `- Objetivo / Área: ${objetivoGeral || 'Geral'}
` +
            `- Cargos exercidos: ${cargosRecentes || 'Diversos'}

` +
            `INSTRUÇÕES:
` +
            `1. Mantenha as habilidades informadas pelo candidato, corrigindo nomenclaturas para os termos técnicos e comportamentais mais valorizados pelo mercado e filtros ATS.
` +
            `2. Retorne APENAS os nomes das habilidades separados por vírgula no bloco TEXTO_FINAL.`;
        } else {
          userPrompt = `Sugira de 4 a 6 habilidades técnicas e comportamentais de alto valor no mercado para o perfil de ${cargosRecentes || objetivoGeral || 'profissional qualificado'}. Retorne apenas os nomes separados por vírgula no bloco TEXTO_FINAL.`;
        }
      }

      console.log('%c📋 2/5 - Contexto e entrada original:', 'color: #3b82f6; font-weight: bold;', {
        campo: tipo,
        textoDigitado: textoOriginal || "(vazio)",
        cargoContexto: contextoCargo,
        empresaContexto: contextoEmpresa
      });

      console.log('%c🧠 3/5 - Prompt executivo estruturado com diretrizes de RH:', 'color: #8b5cf6; font-weight: bold;', {
        instrucaoSistema: systemPrompt.slice(0, 120) + "...",
        promptUsuario: userPrompt
      });

      showToast(`Aprimorando ${nomeAmigavel} com IA...`, "info");
      const tInicio = performance.now();

      try {
        let rawResponse = "";
        let modeloEscolhido = "";
        const promptCompleto = `${systemPrompt}\n\n${userPrompt}`;
        const models = [
          'gemini-3.6-flash',
          'gemini-3.5-flash-lite',
          'gemini-3.1-flash-lite',
          'gemini-3.1-pro-preview',
          'gemini-3-flash-preview'
        ];
        let success = false;
        let lastErr = null;

        for (const model of models) {
          atualizarPassoLoadingIA(`Consultando modelo ${model}...`);
          console.log(`%c🌐 4/5 - Enviando requisição para API Gemini (${model})...`, 'color: #f59e0b; font-weight: bold;');
          try {
            const apiUrl = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent?key=${encodeURIComponent(key)}`;
            const resp = await fetch(apiUrl, {
              method: 'POST',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify({
                contents: [{ parts: [{ text: promptCompleto }] }]
              })
            });

            if (resp.ok) {
              const resData = await resp.json();
              rawResponse = resData.candidates?.[0]?.content?.parts?.[0]?.text?.trim() || "";
              if (rawResponse) {
                modeloEscolhido = model;
                success = true;
                console.log(`%c✓ [Gemini IA] Resposta recebida com sucesso do modelo '${model}'!`, 'color: #10b981;');
                break;
              }
            } else {
              const errData = await resp.json().catch(() => ({}));
              lastErr = new Error(errData.error?.message || `HTTP ${resp.status}`);
              console.warn(`[Gemini IA] Modelo ${model} falhou: ${lastErr.message}`);
            }
          } catch (e) {
            lastErr = e;
            console.warn(`[Gemini IA] Erro de rede no modelo ${model}: ${e.message}`);
          }
        }

        if (!success && lastErr) {
          throw lastErr;
        }

        if (!rawResponse) {
          throw new Error("A IA retornou uma resposta vazia.");
        }

        const tFim = performance.now();
        const tempoTotalMs = Math.round(tFim - tInicio);

        // EXTRAÇÃO DAS ETAPAS DE RACIOCÍNIO, JUSTIFICATIVA E TEXTO FINAL
        let raciocinio = "";
        let justificativa = "";
        let resultadoTexto = rawResponse;

        if (rawResponse.includes('---TEXTO_FINAL---')) {
          if (rawResponse.includes('---JUSTIFICATIVA---')) {
            const p1 = rawResponse.split('---JUSTIFICATIVA---');
            raciocinio = p1[0].replace('---RACIOCINIO---', '').trim();
            const p2 = p1[1].split('---TEXTO_FINAL---');
            justificativa = p2[0].trim();
            resultadoTexto = p2[1].trim();
          } else {
            const pDireta = rawResponse.split('---TEXTO_FINAL---');
            raciocinio = pDireta[0].replace('---RACIOCINIO---', '').trim();
            resultadoTexto = pDireta[1].trim();
          }
        } else if (rawResponse.includes('---RACIOCINIO---')) {
          raciocinio = rawResponse.replace('---RACIOCINIO---', '').trim();
        }

        // Limpeza básica de markdown quotes no texto final
        if (resultadoTexto.startsWith('```') && resultadoTexto.endsWith('```')) {
          resultadoTexto = resultadoTexto.replace(/^```[a-z]*\n?/i, '').replace(/\n?```$/i, '').trim();
        }

        // EMISSÃO DE LOGS DETALHADOS NO DEVTOOLS DO NAVEGADOR
        console.log('%c🧠 [RACIOCÍNIO DO AGENTE]:', 'color: #7c3aed; font-weight: bold;', '\n' + (raciocinio || 'Otimização com foco em competências e clareza ATS.'));
        console.log('%c🎯 [JUSTIFICATIVA DA ESCOLHA]:', 'color: #d97706; font-weight: bold;', '\n' + (justificativa || 'Elevação do tom executivo e eliminação de termos vagos.'));
        console.log(`%c✨ 5/5 - TEXTO FINAL APLICADO (${tempoTotalMs}ms via ${modeloEscolhido}):`, 'color: #059669; font-weight: bold; font-size: 12px;', '\n' + resultadoTexto);

        // Aplica o texto no formulário e no estado
        if (tipo === 'sobre_mim') {
          dadosCV.sobre_mim = resultadoTexto;
          if (elementoAlvo) elementoAlvo.value = resultadoTexto;
        } else if (tipo === 'objetivo') {
          dadosCV.objetivo = resultadoTexto;
          if (elementoAlvo) elementoAlvo.value = resultadoTexto;
        } else if (tipo === 'sem_experiencia') {
          dadosCV.sem_experiencia_texto = resultadoTexto;
          if (elementoAlvo) elementoAlvo.value = resultadoTexto;
        } else if (tipo === 'resumo_experiencia') {
          const idx = params.index;
          if (dadosCV.experiencias && dadosCV.experiencias[idx]) {
            dadosCV.experiencias[idx].descricao = resultadoTexto;
            if (elementoAlvo) elementoAlvo.value = resultadoTexto;
          }
        } else if (tipo === 'atividades_experiencia') {
          const idx = params.index;
          const items = resultadoTexto.split('\n').map(s => s.replace(/^[•\-\*]\s*/, '').trim()).filter(Boolean);
          if (dadosCV.experiencias && dadosCV.experiencias[idx]) {
            dadosCV.experiencias[idx].atividades = items;
            if (elementoAlvo) elementoAlvo.value = items.join('\n');
          }
        } else if (tipo === 'curso_descricao') {
          const idx = params.index;
          if (dadosCV.cursos_certificados && dadosCV.cursos_certificados[idx]) {
            dadosCV.cursos_certificados[idx].descricao = resultadoTexto;
            if (elementoAlvo) elementoAlvo.value = resultadoTexto;
          }
        } else if (tipo === 'habilidades') {
          const habs = resultadoTexto.split(',').map(s => s.replace(/^[•\-\*]\s*/, '').trim()).filter(Boolean);
          dadosCV.habilidades = habs;
          if (elementoAlvo) elementoAlvo.value = habs.join(', ');
        }

        atualizarEditorJson();
        renderizarPreview();
        showToast(`${nomeAmigavel} aprimorado com sucesso!`, "success");

      } catch (err) {
        console.error("❌ [Gemini IA] Erro ao aprimorar com IA:", err);
        showToast("Erro ao chamar IA: " + err.message, "error");
      } finally {
        esconderLoadingIA();
        if (btnDisparador) {
          btnDisparador.disabled = false;
          btnDisparador.innerHTML = btnOriginalHtml;
        }
        if (window.lucide) lucide.createIcons();
        console.groupEnd();
      }
    }
