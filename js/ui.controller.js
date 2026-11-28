// ==========================================================
// MÓDULO UI CONTROLLER — Controles de formulário, tabs e modais
// Depende das variáveis globais declaradas no index.html:
//   dadosCV, modeloSelecionado, DADOS_DEFAULT, DADOS_VAZIOS
// ==========================================================

    
// FUNÇÃO UTILITÁRIA DE DEBOUNCE PARA ALTA PERFORMANCE NA DIGITAÇÃO
function debounce(func, wait = 200) {
  let timeout;
  return function(...args) {
    clearTimeout(timeout);
    timeout = setTimeout(() => func.apply(this, args), wait);
  };
}

const renderizarPreviewDebounced = debounce(() => {
  renderizarPreview();
}, 200);


function obterDadosRenderizacao() {
      const def = window.DADOS_DEFAULT || (typeof DADOS_DEFAULT !== 'undefined' ? DADOS_DEFAULT : {});
      const d = window.dadosCV || (typeof dadosCV !== 'undefined' ? dadosCV : {}) || {};
      const c = d.candidato || {};
      const defC = def.candidato || {};

      const candidatoFinal = {
        nome: (c.nome && c.nome.trim()) ? c.nome : defC.nome,
        email: (c.email && c.email.trim()) ? c.email : defC.email,
        telefone: (c.telefone && c.telefone.trim()) ? c.telefone : defC.telefone,
        localidade: (c.localidade && c.localidade.trim()) ? c.localidade : defC.localidade,
        nacionalidade: (c.nacionalidade && c.nacionalidade.trim()) ? c.nacionalidade : defC.nacionalidade,
      };

      const sobreMimFinal = (d.sobre_mim && d.sobre_mim.trim()) ? d.sobre_mim : (d.sobre_mim === "" && (!c.nome || !c.nome.trim()) ? def.sobre_mim : d.sobre_mim);
      const objetivoFinal = (d.objetivo && d.objetivo.trim()) ? d.objetivo : (d.objetivo === "" && (!c.nome || !c.nome.trim()) ? def.objetivo : d.objetivo);
      const semExpTextoFinal = (d.sem_experiencia_texto && d.sem_experiencia_texto.trim()) ? d.sem_experiencia_texto : def.sem_experiencia_texto;

      let experienciasFinal = [];
      const isSemExpChecked = d.sem_experiencia_ativo === true;

      if (isSemExpChecked) {
        experienciasFinal = [];
      } else if (d.experiencias && d.experiencias.length > 0) {
        experienciasFinal = d.experiencias.map((exp, idx) => {
          const defExp = def.experiencias[idx] || def.experiencias[0] || {};
          return {
            cargo: (exp.cargo && exp.cargo.trim()) ? exp.cargo : defExp.cargo,
            periodo: (exp.periodo && exp.periodo.trim()) ? exp.periodo : defExp.periodo,
            empresa: (exp.empresa && exp.empresa.trim()) ? exp.empresa : defExp.empresa,
            descricao: (exp.descricao && exp.descricao.trim()) ? exp.descricao : defExp.descricao,
            atividades: (exp.atividades && exp.atividades.length > 0 && exp.atividades.some(a => a.trim())) 
              ? exp.atividades.filter(a => a.trim()) 
              : defExp.atividades
          };
        });
      } else {
        experienciasFinal = def.experiencias;
      }

      let educacaoFinal = [];
      if (d.educacao && d.educacao.length > 0) {
        educacaoFinal = d.educacao.map((ed, idx) => {
          const defEd = def.educacao[idx] || def.educacao[0] || {};
          return {
            curso: (ed.curso && ed.curso.trim()) ? ed.curso : defEd.curso,
            instituicao: (ed.instituicao && ed.instituicao.trim()) ? ed.instituicao : defEd.instituicao,
            periodo: (ed.periodo && ed.periodo.trim()) ? ed.periodo : defEd.periodo
          };
        });
      } else {
        educacaoFinal = def.educacao;
      }

      let cursosFinal = [];
      if (d.cursos_certificados && d.cursos_certificados.length > 0) {
        cursosFinal = d.cursos_certificados.map((cr, idx) => {
          const defCr = def.cursos_certificados[idx] || def.cursos_certificados[0] || {};
          return {
            titulo: (cr.titulo && cr.titulo.trim()) ? cr.titulo : defCr.titulo,
            instituicao: (cr.instituicao && cr.instituicao.trim()) ? cr.instituicao : defCr.instituicao,
            periodo: (cr.periodo && cr.periodo.trim()) ? cr.periodo : defCr.periodo,
            descricao: (cr.descricao && cr.descricao.trim()) ? cr.descricao : defCr.descricao
          };
        });
      } else {
        cursosFinal = def.cursos_certificados;
      }

      let habilidadesFinal = [];
      if (d.habilidades && d.habilidades.length > 0 && d.habilidades.some(h => h.trim())) {
        habilidadesFinal = d.habilidades.filter(h => h.trim());
      } else {
        habilidadesFinal = def.habilidades;
      }

      return {
        candidato: candidatoFinal,
        sobre_mim: sobreMimFinal,
        objetivo: objetivoFinal,
        sem_experiencia_texto: semExpTextoFinal,
        experiencias: experienciasFinal,
        educacao: educacaoFinal,
        cursos_certificados: cursosFinal,
        habilidades: habilidadesFinal
      };
    }


// ALTERNAR VISÃO MOBILE (EDITOR vs PREVIEW)
function switchMobileView(view) {
  const panelEditor = document.getElementById('main-panel-editor');
  const panelPreview = document.getElementById('main-panel-preview');
  const btnEditor = document.getElementById('mobile-view-btn-editor');
  const btnPreview = document.getElementById('mobile-view-btn-preview');

  if (view === 'editor') {
    if (panelEditor) panelEditor.classList.remove('hidden');
    if (panelPreview) panelPreview.classList.add('hidden');
    if (btnEditor) btnEditor.className = "py-2 text-xs font-bold rounded-lg bg-white text-indigo-700 shadow-sm flex items-center justify-center gap-1.5 transition";
    if (btnPreview) btnPreview.className = "py-2 text-xs font-bold rounded-lg text-slate-700 hover:text-slate-900 flex items-center justify-center gap-1.5 transition";
  } else {
    if (panelEditor) panelEditor.classList.add('hidden');
    if (panelPreview) panelPreview.classList.remove('hidden');
    if (panelPreview) panelPreview.classList.add('flex');
    if (btnEditor) btnEditor.className = "py-2 text-xs font-bold rounded-lg text-slate-700 hover:text-slate-900 flex items-center justify-center gap-1.5 transition";
    if (btnPreview) btnPreview.className = "py-2 text-xs font-bold rounded-lg bg-white text-indigo-700 shadow-sm flex items-center justify-center gap-1.5 transition";
    ajustarEscalaMobilePreview();
  }
  lucide.createIcons();
}

// AJUSTA ESCALA DO PREVIEW A4 CONFORME LARGURA DA TELA
function ajustarEscalaMobilePreview() {
  const container = document.getElementById('preview-container');
  if (!container) return;
  const cards = container.querySelectorAll('.a4-page-card');
  const screenWidth = window.innerWidth;

  if (screenWidth < 850 && cards.length > 0) {
    // Largura base da folha A4 (210mm ≈ 794px em 96dpi)
    const a4WidthPx = 794;
    const availableWidth = screenWidth - 32; // margens laterais
    const scale = Math.min(1, Math.max(0.42, availableWidth / a4WidthPx));

    cards.forEach(card => {
      card.style.transform = `scale(${scale})`;
      card.style.transformOrigin = 'top center';
      // Ajusta a margem inferior para compensar o espaço visual da escala
      const cardHeight = card.offsetHeight || 1122;
      const scaledHeight = cardHeight * scale;
      const diff = cardHeight - scaledHeight;
      card.style.marginBottom = `-${diff - 16}px`;
    });
  } else {
    cards.forEach(card => {
      card.style.transform = 'none';
      card.style.marginBottom = '24px';
    });
  }
}

window.addEventListener('resize', () => {
  ajustarEscalaMobilePreview();
});

// ALTERNAR ABAS DO EDITOR
function switchTab(tab) {
  ['templates', 'form', 'json'].forEach(t => {
    const btn = document.getElementById(`tab-btn-${t}`);
    const content = document.getElementById(`tab-content-${t}`);
    if (t === tab) {
      btn.className = "px-3.5 py-2 text-xs font-semibold rounded-t-lg border-b-2 border-indigo-600 bg-white text-indigo-700 flex items-center gap-1.5 shadow-sm";
      content.classList.remove('hidden');
    } else {
      btn.className = "px-3.5 py-2 text-xs font-semibold rounded-t-lg border-b-2 border-transparent text-slate-600 hover:text-slate-900 flex items-center gap-1.5";
      content.classList.add('hidden');
    }
  });
  lucide.createIcons();
}

// SELECIONAR MODELO
function selectModel(id) {
  window.modeloSelecionado = id;
  modeloSelecionado = id;
  console.log('%c🖱️ [UI] Modelo selecionado: ' + id, 'color: #6366f1; font-weight: bold;');
  try {
    localStorage.setItem('cv_modelo_selecionado', id);
  } catch (e) {}

  document.querySelectorAll('.model-card').forEach((card, idx) => {
    const cardId = String(idx + 1);
    if (cardId === id) {
      card.className = "model-card border-2 border-indigo-600 bg-indigo-50/40 rounded-xl p-3.5 cursor-pointer transition flex items-start gap-3 shadow-sm";
    } else {
      card.className = "model-card border-2 border-slate-200 hover:border-slate-300 bg-white rounded-xl p-3.5 cursor-pointer transition flex items-start gap-3";
    }
  });

  const badgeNames = {
    '1': 'Modelo 01 - Clássico',
    '2': 'Modelo 02 - Executivo',
    '3': 'Modelo 03 - Minimalista',
    '4': 'Modelo 04 - Sidebar',
    '5': 'Modelo 05 - Tech',
    '6': 'Modelo 06 - Moderno',
    '7': 'Modelo 07 - Portfolio Dev',
    '8': 'Modelo 08 - Operações',
    '9': 'Modelo 09 - Timeline',
    '10': 'Modelo 10 - Compacto'
  };
  document.getElementById('preview-badge').textContent = badgeNames[id] || 'Modelo';

  renderizarPreview();
}

// ATUALIZAR FORMULÁRIO COM DADOS ATUAIS
function atualizarCamposFormulario() {
  const c = dadosCV.candidato || {};
  document.getElementById('form-nome').value = c.nome || '';
  document.getElementById('form-email').value = c.email || '';
  document.getElementById('form-telefone').value = c.telefone || '';
  document.getElementById('form-localidade').value = c.localidade || '';
  document.getElementById('form-nacionalidade').value = c.nacionalidade || '';
  document.getElementById('form-sobre-mim').value = dadosCV.sobre_mim || '';
  document.getElementById('form-objetivo').value = dadosCV.objetivo || '';
  document.getElementById('form-habilidades').value = (dadosCV.habilidades || []).join(', ');

  const sobreMimEl = document.getElementById('form-sobre-mim');
  sobreMimEl.oninput = () => {
    dadosCV.sobre_mim = sobreMimEl.value;
    atualizarEditorJson();
    renderizarPreviewDebounced();
  };

  const semExpCheck = document.getElementById('form-sem-exp-checkbox');
  const containerSemExp = document.getElementById('container-sem-exp');
  const containerComExp = document.getElementById('container-com-exp');
  const textareaSemExp = document.getElementById('form-sem-experiencia-texto');

  const isSemExp = Boolean(dadosCV.sem_experiencia_ativo);
  semExpCheck.checked = isSemExp;
  textareaSemExp.value = dadosCV.sem_experiencia_texto || 'Em busca da primeira oportunidade profissional para aplicar conhecimentos, demonstrar dedicação e aprender novas funções com agilidade e responsabilidade.';

  if (isSemExp) {
    containerSemExp.classList.remove('hidden');
    containerComExp.classList.add('hidden');
  } else {
    containerSemExp.classList.add('hidden');
    containerComExp.classList.remove('hidden');
  }

  semExpCheck.onchange = () => {
    if (semExpCheck.checked) {
      dadosCV.sem_experiencia_ativo = true;
      dadosCV.experiencias = [];
      if (!dadosCV.sem_experiencia_texto) {
        dadosCV.sem_experiencia_texto = textareaSemExp.value || 'Em busca da primeira oportunidade profissional para aplicar conhecimentos, demonstrar dedicação e aprender novas funções com agilidade e responsabilidade.';
      }
      containerSemExp.classList.remove('hidden');
      containerComExp.classList.add('hidden');
    } else {
      dadosCV.sem_experiencia_ativo = false;
      containerSemExp.classList.add('hidden');
      containerComExp.classList.remove('hidden');
    }
    renderizarFormularioExperiencias();
    atualizarEditorJson();
    renderizarPreview();
  };

  textareaSemExp.oninput = () => {
    dadosCV.sem_experiencia_texto = textareaSemExp.value;
    atualizarEditorJson();
    renderizarPreviewDebounced();
  };

  // Listeners para auto-atualizar campos básicos
  ['form-nome', 'form-email', 'form-telefone', 'form-localidade', 'form-nacionalidade', 'form-objetivo', 'form-habilidades'].forEach(id => {
    const el = document.getElementById(id);
    el.oninput = () => {
      dadosCV.candidato.nome = document.getElementById('form-nome').value;
      dadosCV.candidato.email = document.getElementById('form-email').value;
      dadosCV.candidato.telefone = document.getElementById('form-telefone').value;
      dadosCV.candidato.localidade = document.getElementById('form-localidade').value;
      dadosCV.candidato.nacionalidade = document.getElementById('form-nacionalidade').value;
      dadosCV.objetivo = document.getElementById('form-objetivo').value;
      dadosCV.habilidades = document.getElementById('form-habilidades').value.split(',').map(s => s.trim()).filter(Boolean);
      
      atualizarEditorJson();
      renderizarPreview();
    };
  });

  renderizarFormularioExperiencias();
  renderizarFormularioEducacao();
  renderizarFormularioCursos();
}

// RENDERIZAR LISTA DINÂMICA DE EXPERIÊNCIAS NO FORMULÁRIO (1 A 3)
function renderizarFormularioExperiencias() {
  const lista = document.getElementById('lista-experiencias');
  const btnAdd = document.getElementById('btn-add-experiencia');
  lista.innerHTML = '';

  const exps = dadosCV.experiencias || [];

  exps.forEach((exp, idx) => {
    const card = document.createElement('div');
    card.className = "bg-slate-50 border border-slate-200 rounded-lg p-3 space-y-2 relative";
    
    card.innerHTML = `
      <div class="flex items-center justify-between border-b border-slate-200 pb-1.5 mb-2">
        <span class="text-xs font-bold text-slate-700">Experiência #${idx + 1}</span>
        <button type="button" onclick="removerExperienciaFormulario(${idx})" class="text-rose-600 hover:text-rose-800 text-[11px] font-semibold flex items-center gap-1 transition">
          <i data-lucide="trash-2" class="w-3.5 h-3.5"></i>
          <span>Remover</span>
        </button>
      </div>
      <div class="grid grid-cols-2 gap-2">
        <div>
          <label class="block text-[11px] font-semibold text-slate-600 mb-0.5">Cargo</label>
          <input type="text" value="${exp.cargo || ''}" oninput="atualizarItemExperiencia(${idx}, 'cargo', this.value)" class="w-full text-xs p-2 rounded border border-slate-300 focus:ring-1 focus:ring-indigo-500 outline-none" placeholder="Ex: Auxiliar de Produção">
        </div>
        <div>
          <label class="block text-[11px] font-semibold text-slate-600 mb-0.5">Período</label>
          <input type="text" value="${exp.periodo || ''}" oninput="atualizarItemExperiencia(${idx}, 'periodo', this.value)" class="w-full text-xs p-2 rounded border border-slate-300 focus:ring-1 focus:ring-indigo-500 outline-none" placeholder="Ex: Jan 2023 - Abr 2024">
        </div>
      </div>
      <div>
        <label class="block text-[11px] font-semibold text-slate-600 mb-0.5">Empresa / Local</label>
        <input type="text" value="${exp.empresa || ''}" oninput="atualizarItemExperiencia(${idx}, 'empresa', this.value)" class="w-full text-xs p-2 rounded border border-slate-300 focus:ring-1 focus:ring-indigo-500 outline-none" placeholder="Ex: Indústria Alfa Ltda. | São Paulo - SP">
      </div>
      <div>
        <div class="flex items-center justify-between mb-0.5">
          <label class="block text-[11px] font-semibold text-slate-600">Resumo das Atividades</label>
          <button type="button" onclick="melhorarCampoComIA('resumo_experiencia', { index: ${idx} })" class="text-[10px] font-semibold text-indigo-600 hover:text-indigo-800 flex items-center gap-1 transition px-1 py-0.5 rounded hover:bg-indigo-50" title="Melhorar resumo da experiência com IA">
            <i data-lucide="sparkles" class="w-3 h-3 text-indigo-500"></i>
            <span>Aprimorar</span>
          </button>
        </div>
        <input type="text" id="exp-resumo-${idx}" value="${exp.descricao || ''}" oninput="atualizarItemExperiencia(${idx}, 'descricao', this.value)" class="w-full text-xs p-2 rounded border border-slate-300 focus:ring-1 focus:ring-indigo-500 outline-none" placeholder="Ex: Atividades operacionais e apoio à linha de produção">
      </div>
      <div>
        <div class="flex items-center justify-between mb-0.5">
          <label class="block text-[11px] font-semibold text-slate-600">Atividades / Conquistas (1 por linha)</label>
          <button type="button" onclick="melhorarCampoComIA('atividades_experiencia', { index: ${idx} })" class="text-[10px] font-semibold text-indigo-600 hover:text-indigo-800 flex items-center gap-1 transition px-1 py-0.5 rounded hover:bg-indigo-50" title="Aprimorar lista de atividades com IA">
            <i data-lucide="sparkles" class="w-3 h-3 text-indigo-500"></i>
            <span>Aprimorar</span>
          </button>
        </div>
        <textarea id="exp-atividades-${idx}" rows="2" oninput="atualizarItemExperiencia(${idx}, 'atividades', this.value.split('\\n').filter(Boolean))" class="w-full text-xs p-2 rounded border border-slate-300 focus:ring-1 focus:ring-indigo-500 outline-none" placeholder="Embalagem e organização de pallets&#10;Controle de qualidade visual">${(exp.atividades || []).join('\n')}</textarea>
      </div>
    `;
    lista.appendChild(card);
  });

  if (exps.length >= 3) {
    btnAdd.classList.add('hidden');
  } else {
    btnAdd.classList.remove('hidden');
  }

  lucide.createIcons();
}

function atualizarItemExperiencia(idx, campo, valor) {
  if (dadosCV.experiencias && dadosCV.experiencias[idx]) {
    dadosCV.experiencias[idx][campo] = valor;
    atualizarEditorJson();
    renderizarPreview();
  }
}

function adicionarExperienciaFormulario() {
  if (!dadosCV.experiencias) dadosCV.experiencias = [];
  if (dadosCV.experiencias.length >= 3) {
    showToast("Limite máximo de 3 experiências atingido.", "warning");
    return;
  }

  dadosCV.experiencias.push({
    cargo: "",
    periodo: "",
    empresa: "",
    descricao: "",
    atividades: []
  });
  document.getElementById('form-sem-exp-checkbox').checked = false;
  document.getElementById('container-sem-exp').classList.add('hidden');
  document.getElementById('container-com-exp').classList.remove('hidden');
  
  renderizarFormularioExperiencias();
  atualizarEditorJson();
  renderizarPreview();
  showToast("Experiência adicionada!", "success");
}

function removerExperienciaFormulario(idx) {
  if (dadosCV.experiencias && dadosCV.experiencias.length > idx) {
    dadosCV.experiencias.splice(idx, 1);
    if (dadosCV.experiencias.length === 0) {
      document.getElementById('form-sem-exp-checkbox').checked = true;
      document.getElementById('container-sem-exp').classList.remove('hidden');
      document.getElementById('container-com-exp').classList.add('hidden');
      if (!dadosCV.sem_experiencia_texto) {
        dadosCV.sem_experiencia_texto = document.getElementById('form-sem-experiencia-texto').value || 'Em busca da primeira oportunidade profissional...';
      }
    }
    renderizarFormularioExperiencias();
    atualizarEditorJson();
    renderizarPreview();
    showToast("Experiência removida.", "info");
  }
}

// RENDERIZAR FORMAÇÃO ACADÊMICA / EDUCAÇÃO
function renderizarFormularioEducacao() {
  const lista = document.getElementById('lista-educacao');
  if (!lista) return;
  lista.innerHTML = '';
  const edus = dadosCV.educacao || [];

  edus.forEach((ed, idx) => {
    const card = document.createElement('div');
    card.className = "bg-slate-50 border border-slate-200 rounded-lg p-3 space-y-2 relative";
    card.innerHTML = `
      <div class="flex items-center justify-between border-b border-slate-200 pb-1.5 mb-2">
        <span class="text-xs font-bold text-slate-700">Formação #${idx + 1}</span>
        <button type="button" onclick="removerEducacaoFormulario(${idx})" class="text-rose-600 hover:text-rose-800 text-[11px] font-semibold flex items-center gap-1 transition">
          <i data-lucide="trash-2" class="w-3.5 h-3.5"></i>
          <span>Remover</span>
        </button>
      </div>
      <div>
        <label class="block text-[11px] font-semibold text-slate-600 mb-0.5">Curso / Nível</label>
        <input type="text" value="${ed.curso || ''}" oninput="atualizarItemEducacao(${idx}, 'curso', this.value)" class="w-full text-xs p-2 rounded border border-slate-300 focus:ring-1 focus:ring-indigo-500 outline-none" placeholder="Ex: Ensino Médio Completo / Bacharelado">
      </div>
      <div class="grid grid-cols-2 gap-2">
        <div>
          <label class="block text-[11px] font-semibold text-slate-600 mb-0.5">Instituição / Escola</label>
          <input type="text" value="${ed.instituicao || ''}" oninput="atualizarItemEducacao(${idx}, 'instituicao', this.value)" class="w-full text-xs p-2 rounded border border-slate-300 focus:ring-1 focus:ring-indigo-500 outline-none" placeholder="Ex: E.E. Professor Modelo | São Paulo - SP">
        </div>
        <div>
          <label class="block text-[11px] font-semibold text-slate-600 mb-0.5">Período</label>
          <input type="text" value="${ed.periodo || ''}" oninput="atualizarItemEducacao(${idx}, 'periodo', this.value)" class="w-full text-xs p-2 rounded border border-slate-300 focus:ring-1 focus:ring-indigo-500 outline-none" placeholder="Ex: Fev 2020 - Dez 2023">
        </div>
      </div>
    `;
    lista.appendChild(card);
  });
  lucide.createIcons();
}

function atualizarItemEducacao(idx, campo, valor) {
  if (dadosCV.educacao && dadosCV.educacao[idx]) {
    dadosCV.educacao[idx][campo] = valor;
    atualizarEditorJson();
    renderizarPreview();
  }
}

function adicionarEducacaoFormulario() {
  if (!dadosCV.educacao) dadosCV.educacao = [];
  dadosCV.educacao.push({
    curso: "",
    instituicao: "",
    periodo: ""
  });
  renderizarFormularioEducacao();
  atualizarEditorJson();
  renderizarPreview();
  showToast("Formação adicionada!", "success");
}

function removerEducacaoFormulario(idx) {
  if (dadosCV.educacao && dadosCV.educacao.length > idx) {
    dadosCV.educacao.splice(idx, 1);
    renderizarFormularioEducacao();
    atualizarEditorJson();
    renderizarPreview();
    showToast("Formação removida.", "info");
  }
}

// RENDERIZAR CURSOS E CERTIFICAÇÕES
function renderizarFormularioCursos() {
  const lista = document.getElementById('lista-cursos');
  if (!lista) return;
  lista.innerHTML = '';
  const cursos = dadosCV.cursos_certificados || [];

  cursos.forEach((cr, idx) => {
    const card = document.createElement('div');
    card.className = "bg-slate-50 border border-slate-200 rounded-lg p-3 space-y-2 relative";
    card.innerHTML = `
      <div class="flex items-center justify-between border-b border-slate-200 pb-1.5 mb-2">
        <span class="text-xs font-bold text-slate-700">Curso #${idx + 1}</span>
        <button type="button" onclick="removerCursoFormulario(${idx})" class="text-rose-600 hover:text-rose-800 text-[11px] font-semibold flex items-center gap-1 transition">
          <i data-lucide="trash-2" class="w-3.5 h-3.5"></i>
          <span>Remover</span>
        </button>
      </div>
      <div>
        <label class="block text-[11px] font-semibold text-slate-600 mb-0.5">Título do Curso / Certificação</label>
        <input type="text" value="${cr.titulo || ''}" oninput="atualizarItemCurso(${idx}, 'titulo', this.value)" class="w-full text-xs p-2 rounded border border-slate-300 focus:ring-1 focus:ring-indigo-500 outline-none" placeholder="Ex: Certificação - Vigilante / Pacote Office">
      </div>
      <div class="grid grid-cols-2 gap-2">
        <div>
          <label class="block text-[11px] font-semibold text-slate-600 mb-0.5">Instituição / Escola</label>
          <input type="text" value="${cr.instituicao || ''}" oninput="atualizarItemCurso(${idx}, 'instituicao', this.value)" class="w-full text-xs p-2 rounded border border-slate-300 focus:ring-1 focus:ring-indigo-500 outline-none" placeholder="Ex: Centro de Treinamento Delta | São Paulo - SP">
        </div>
        <div>
          <label class="block text-[11px] font-semibold text-slate-600 mb-0.5">Período</label>
          <input type="text" value="${cr.periodo || ''}" oninput="atualizarItemCurso(${idx}, 'periodo', this.value)" class="w-full text-xs p-2 rounded border border-slate-300 focus:ring-1 focus:ring-indigo-500 outline-none" placeholder="Ex: Jun 2023 - Ago 2023">
        </div>
      </div>
      <div>
        <div class="flex items-center justify-between mb-0.5">
          <label class="block text-[11px] font-semibold text-slate-600">Descrição / Habilidades Desenvolvidas (Opcional)</label>
          <button type="button" onclick="melhorarCampoComIA('curso_descricao', { index: ${idx} })" class="text-[10px] font-semibold text-indigo-600 hover:text-indigo-800 flex items-center gap-1 transition px-1 py-0.5 rounded hover:bg-indigo-50" title="Melhorar descrição do curso com IA">
            <i data-lucide="sparkles" class="w-3 h-3 text-indigo-500"></i>
            <span>Aprimorar</span>
          </button>
        </div>
        <textarea id="curso-descricao-${idx}" rows="2" oninput="atualizarItemCurso(${idx}, 'descricao', this.value)" class="w-full text-xs p-2 rounded border border-slate-300 focus:ring-1 focus:ring-indigo-500 outline-none" placeholder="Resumo do que foi aprendido e praticado...">${cr.descricao || ''}</textarea>
      </div>
    `;
    lista.appendChild(card);
  });
  lucide.createIcons();
}

function atualizarItemCurso(idx, campo, valor) {
  if (dadosCV.cursos_certificados && dadosCV.cursos_certificados[idx]) {
    dadosCV.cursos_certificados[idx][campo] = valor;
    atualizarEditorJson();
    renderizarPreview();
  }
}

function adicionarCursoFormulario() {
  if (!dadosCV.cursos_certificados) dadosCV.cursos_certificados = [];
  dadosCV.cursos_certificados.push({
    titulo: "",
    instituicao: "",
    periodo: "",
    descricao: ""
  });
  renderizarFormularioCursos();
  atualizarEditorJson();
  renderizarPreview();
  showToast("Curso adicionado!", "success");
}

function removerCursoFormulario(idx) {
  if (dadosCV.cursos_certificados && dadosCV.cursos_certificados.length > idx) {
    dadosCV.cursos_certificados.splice(idx, 1);
    renderizarFormularioCursos();
    atualizarEditorJson();
    renderizarPreview();
    showToast("Curso removido.", "info");
  }
}

// SALVAR DADOS NO LOCALSTORAGE
function salvarDadosLocalStorage() {
  try {
    localStorage.setItem('cv_dados_usuario', JSON.stringify(dadosCV));
  } catch (e) {
    console.warn('Erro ao salvar no localStorage:', e);
  }
}

// ATUALIZAR EDITOR JSON
function atualizarEditorJson() {
  const jsonEditorEl = document.getElementById('json-editor');
  if (jsonEditorEl && !jsonEditorEl._hasInputListener) {
    jsonEditorEl._hasInputListener = true;
    jsonEditorEl.oninput = () => validarJsonDebounced(jsonEditorEl.value);
  }
  document.getElementById('json-editor').value = JSON.stringify(dadosCV, null, 2);
  salvarDadosLocalStorage();
}


function validarESincronizarJsonEmTempoReal(valor) {
  const statusEl = document.getElementById('json-syntax-status');
  const editorEl = document.getElementById('json-editor');
  
  try {
    const dados = JSON.parse(valor);
    dadosCV = dados;
    salvarDadosLocalStorage();
    renderizarPreviewDebounced();
    atualizarCamposFormulario();

    if (editorEl) {
      editorEl.classList.remove('border-rose-400', 'bg-rose-50/10');
      editorEl.classList.add('border-slate-300');
    }
    if (statusEl) {
      statusEl.className = "mt-2 text-xs flex items-center gap-1.5 px-3 py-1.5 rounded-lg border border-emerald-200 bg-emerald-50 text-emerald-800";
      statusEl.innerHTML = `<i data-lucide="check-circle-2" class="w-3.5 h-3.5 text-emerald-600"></i><span>JSON válido e sincronizado em tempo real</span>`;
      statusEl.classList.remove('hidden');
      if (window.lucide) lucide.createIcons();
      setTimeout(() => {
        if (statusEl) statusEl.classList.add('hidden');
      }, 2500);
    }
    return true;
  } catch (err) {
    if (editorEl) {
      editorEl.classList.add('border-rose-400', 'bg-rose-50/10');
      editorEl.classList.remove('border-slate-300');
    }
    if (statusEl) {
      statusEl.className = "mt-2 text-xs flex items-center gap-1.5 px-3 py-1.5 rounded-lg border border-rose-200 bg-rose-50 text-rose-800";
      statusEl.innerHTML = `<i data-lucide="alert-triangle" class="w-3.5 h-3.5 text-rose-600 shrink-0"></i><span>Sintaxe JSON inválida: ${err.message}</span>`;
      statusEl.classList.remove('hidden');
      if (window.lucide) lucide.createIcons();
    }
    return false;
  }
}

const validarJsonDebounced = debounce((val) => {
  validarESincronizarJsonEmTempoReal(val);
}, 300);

function sincronizarDados() {
  const val = document.getElementById('json-editor').value;
  const ok = validarESincronizarJsonEmTempoReal(val);
  if (ok) {
    showToast("Dados sincronizados e preview atualizado!", "success");
  } else {
    showToast("JSON inválido: corrija os erros de sintaxe apontados", "error");
  }
}

function carregarExemploJson() {
  dadosCV = JSON.parse(JSON.stringify(DADOS_DEFAULT));
  atualizarCamposFormulario();
  atualizarEditorJson();
  renderizarPreview();
  showToast("Dados padrão restaurados!", "info");
}


    function renderizarPreview() {
      const container = document.getElementById('preview-container');
      if (!container) return;

      if (!window.CurriculoPreviews || typeof window.CurriculoPreviews.render !== 'function') {
        return;
      }

      const dadosParaRender = obterDadosRenderizacao();
      console.log('%c🎨 [Preview] Renderizando Modelo ' + modeloSelecionado + ' (Live Preview A4)...', 'color: #0ea5e9;');
      const rawHtml = window.CurriculoPreviews.render(modeloSelecionado, dadosParaRender);
      
      // Criamos um elemento de medição no DOM com dimensões reais A4
      const measureHost = document.createElement('div');
      measureHost.style.position = 'fixed';
      measureHost.style.left = '-9999px';
      measureHost.style.top = '0';
      measureHost.style.width = '210mm';
      measureHost.style.padding = '12mm 14mm';
      measureHost.style.boxSizing = 'border-box';
      measureHost.style.visibility = 'hidden';
      measureHost.style.pointerEvents = 'none';
      measureHost.innerHTML = rawHtml;
      document.body.appendChild(measureHost);

      const rootNode = measureHost.firstElementChild;
      if (!rootNode) {
        document.body.removeChild(measureHost);
        container.innerHTML = rawHtml;
        return;
      }

      // Altura máxima segura de conteúdo para 1 folha A4 (297mm - 24mm margens = 273mm ≈ 1030px; margem de segurança = 940px)
      const maxInnerHeight = 940;
      const rootStyle = rootNode.getAttribute('style') || '';

      // Verifica se tudo cabe em 1 página
      if (rootNode.offsetHeight <= maxInnerHeight + 10) {
        document.body.removeChild(measureHost);
        container.innerHTML = `
          <div class="a4-page-card">
            <div class="a4-page text-slate-800">
              <div style="${rootStyle}">
                ${rootNode.innerHTML}
              </div>
              <div class="a4-page-footer-border no-print"></div>
            </div>
          </div>
        `;
        atualizarBadgePaginas(1);
        ajustarEscalaMobilePreview();
        return;
      }

      // Distribuição inteligente em múltiplas páginas
      const pages = [];
      let currentPage = [];
      let currentHeight = 0;

      // Se for modelo com layout de 2 colunas (Sidebar modelo 4)
      if (modeloSelecionado === '4' || modeloSelecionado === 'sidebar') {
        const sidebar = rootNode.children[0];
        const rightCol = rootNode.children[1];
        if (sidebar && rightCol) {
          const rightBlocks = Array.from(rightCol.children);
          rightBlocks.forEach(block => {
            const bHeight = block.offsetHeight;
            if (currentHeight + bHeight <= maxInnerHeight || currentPage.length === 0) {
              currentPage.push(block.outerHTML);
              currentHeight += bHeight;
            } else {
              pages.push(currentPage);
              currentPage = [block.outerHTML];
              currentHeight = bHeight;
            }
          });
          if (currentPage.length > 0) pages.push(currentPage);

          document.body.removeChild(measureHost);

          let htmlFinal = '';
          const totalPaginas = pages.length;
          pages.forEach((pBlocks, idx) => {
            const numPagina = idx + 1;
            const sidebarHtml = idx === 0 
              ? sidebar.outerHTML 
              : `<div style="${sidebar.getAttribute('style') || ''}"><div style="text-align: center; color: #94A3B8; font-size: 11px; padding-top: 10px;">(Continuação)</div></div>`;
            
            htmlFinal += `
              <div class="a4-page-card">
                <div class="a4-page-header-tag no-print">
                  <i data-lucide="file-text" class="w-3.5 h-3.5 text-indigo-600"></i>
                  <span>Página ${numPagina} de ${totalPaginas}</span>
                </div>
                <div class="a4-page text-slate-800">
                  <div style="${rootStyle}">
                    ${sidebarHtml}
                    <div style="${rightCol.getAttribute('style') || ''}">
                      ${pBlocks.join('')}
                    </div>
                  </div>
                  <div class="a4-page-footer-border no-print"></div>
                </div>
              </div>
            `;
          });

          container.innerHTML = htmlFinal;
          atualizarBadgePaginas(totalPaginas);
          ajustarEscalaMobilePreview();
          return;
        }
      }

      // Se for modelo Tech Midnight (Modelo 7: header + grade de 2 colunas)
      if (['7', 'tech_midnight', 'midnight', 'portfolio', 'dev'].includes(String(modeloSelecionado))) {
        const headerNode = rootNode.children[0];
        const gridNode = rootNode.children[1];
        if (headerNode && gridNode && gridNode.children.length >= 2) {
          const mainCol = gridNode.children[0];
          const sideCol = gridNode.children[1];
          const headerHeight = headerNode.offsetHeight + 16;
          const firstPageLimit = Math.max(200, maxInnerHeight - headerHeight);

          const paginateColumnBlocks = (blocks) => {
            const colPages = [];
            let cur = [];
            let curH = 0;
            blocks.forEach(block => {
              const bH = block.offsetHeight + 12;
              const limit = colPages.length === 0 ? firstPageLimit : maxInnerHeight;
              if (curH + bH <= limit || cur.length === 0) {
                cur.push(block.outerHTML);
                curH += bH;
              } else {
                colPages.push(cur);
                cur = [block.outerHTML];
                curH = bH;
              }
            });
            if (cur.length > 0) colPages.push(cur);
            return colPages;
          };

          const mainBlocks = Array.from(mainCol.children);
          const sideTopBlocks = sideCol.children[0] ? Array.from(sideCol.children[0].children) : [];
          const sideBottomBlock = sideCol.children[1] ? [sideCol.children[1]] : [];
          const sideBlocks = [...sideTopBlocks, ...sideBottomBlock];

          const mainPages = paginateColumnBlocks(mainBlocks);
          const sidePages = paginateColumnBlocks(sideBlocks);
          const totalPaginas = Math.max(mainPages.length, sidePages.length, 1);

          const gridStyle = gridNode.getAttribute('style') || '';
          const mainStyle = mainCol.getAttribute('style') || '';
          const sideStyle = sideCol.getAttribute('style') || '';

          document.body.removeChild(measureHost);

          let htmlFinal = '';
          for (let idx = 0; idx < totalPaginas; idx++) {
            const numPagina = idx + 1;
            const mainHtml = (mainPages[idx] || []).join('');
            const sideHtml = (sidePages[idx] || []).join('');
            const headerHtml = idx === 0 ? headerNode.outerHTML : '';

            htmlFinal += `
              <div class="a4-page-card">
                <div class="a4-page-header-tag no-print">
                  <i data-lucide="file-text" class="w-3.5 h-3.5 text-indigo-600"></i>
                  <span>Página ${numPagina} de ${totalPaginas}</span>
                </div>
                <div class="a4-page text-slate-800">
                  <div style="${rootStyle}">
                    ${headerHtml}
                    <div style="${gridStyle}">
                      <div style="${mainStyle}">${mainHtml}</div>
                      <div style="${sideStyle}">${sideHtml}</div>
                    </div>
                  </div>
                  <div class="a4-page-footer-border no-print"></div>
                </div>
              </div>
            `;
          }

          container.innerHTML = htmlFinal;
          atualizarBadgePaginas(totalPaginas);
          ajustarEscalaMobilePreview();
          return;
        }
      }

      // Modelos padrão (1, 2, 3, 5)
      const blocks = Array.from(rootNode.children);

      blocks.forEach(block => {
        const bHeight = block.offsetHeight;

        // Se cabe na página atual
        if (currentHeight + bHeight <= maxInnerHeight) {
          currentPage.push(block.outerHTML);
          currentHeight += bHeight;
        } else {
          // Se não cabe, verifica se o bloco tem sub-itens que podem ser divididos (ex: experiências)
          const subChildren = Array.from(block.children);
          if (subChildren.length >= 2 && currentHeight + 120 <= maxInnerHeight) {
            const heading = subChildren[0];
            let fitSubItems = [];
            let remainingSubItems = [];
            let tempH = heading.offsetHeight;

            for (let i = 1; i < subChildren.length; i++) {
              const subH = subChildren[i].offsetHeight;
              if (currentHeight + tempH + subH <= maxInnerHeight && remainingSubItems.length === 0) {
                fitSubItems.push(subChildren[i].outerHTML);
                tempH += subH;
              } else {
                remainingSubItems.push(subChildren[i].outerHTML);
              }
            }

            if (fitSubItems.length > 0) {
              const blockStyle = block.getAttribute('style') || '';
              currentPage.push(`
                <div style="${blockStyle}">
                  ${heading.outerHTML}
                  ${fitSubItems.join('')}
                </div>
              `);
              pages.push(currentPage);
              currentPage = [];
              currentHeight = 0;

              if (remainingSubItems.length > 0) {
                currentPage.push(`
                  <div style="${blockStyle}">
                    ${remainingSubItems.join('')}
                  </div>
                `);
                currentHeight = remainingSubItems.reduce((acc, _, idx) => acc + (subChildren[idx + 1 + fitSubItems.length]?.offsetHeight || 40), 0);
              }
              return;
            }
          }

          // Se a página atual já possui conteúdo, encerra e abre uma nova página
          if (currentPage.length > 0) {
            pages.push(currentPage);
            currentPage = [];
            currentHeight = 0;
          }

          currentPage.push(block.outerHTML);
          currentHeight += bHeight;
        }
      });

      if (currentPage.length > 0) {
        pages.push(currentPage);
      }

      document.body.removeChild(measureHost);

      const totalPaginas = pages.length;
      let htmlFinal = '';

      pages.forEach((pBlocks, idx) => {
        const numPagina = idx + 1;
        htmlFinal += `
          <div class="a4-page-card">
            <div class="a4-page-header-tag no-print">
              <i data-lucide="file-text" class="w-3.5 h-3.5 text-indigo-600"></i>
              <span>Página ${numPagina} de ${totalPaginas}</span>
            </div>
            <div class="a4-page text-slate-800">
              <div style="${rootStyle}">
                ${pBlocks.join('')}
              </div>
              <div class="a4-page-footer-border no-print"></div>
            </div>
          </div>
        `;
      });

      container.innerHTML = htmlFinal;
      atualizarBadgePaginas(totalPaginas);
      ajustarEscalaMobilePreview();
    }

    function atualizarBadgePaginas(numPaginas) {
      const pageInfo = document.getElementById('preview-page-info');
      if (!pageInfo) return;
      if (numPaginas > 1) {
        pageInfo.innerHTML = `
          <i data-lucide="files" class="w-3.5 h-3.5 text-amber-600"></i>
          <span class="text-amber-700 font-semibold">${numPaginas} Páginas</span>
        `;
      } else {
        pageInfo.innerHTML = `
          <i data-lucide="file" class="w-3.5 h-3.5 text-indigo-600"></i>
          <span>1 Página</span>
        `;
      }
      lucide.createIcons();
    }


// MODAL DE TERMOS DE USO & LGPD
function abrirModalTermos(obrigatorio = false) {
  termosObrigatorio = obrigatorio;
  const modal = document.getElementById('modal-termos');
  const btnFecharTopo = document.getElementById('btn-termos-fechar-topo');
  const btnFecharRodape = document.getElementById('btn-termos-fechar-rodape');
  const btnRecusar = document.getElementById('btn-termos-recusar');
  const avisoBloqueio = document.getElementById('termos-aviso-bloqueio');
  const conteudoTermos = document.getElementById('termos-conteudo-principal');
  const tagObrigatorio = document.getElementById('termos-tag-obrigatorio');

  if (modal) {
    modal.classList.remove('hidden');
    if (avisoBloqueio) avisoBloqueio.classList.add('hidden');
    if (conteudoTermos) conteudoTermos.classList.remove('hidden');

    if (obrigatorio) {
      if (btnFecharTopo) btnFecharTopo.classList.add('hidden');
      if (btnFecharRodape) btnFecharRodape.classList.add('hidden');
      if (btnRecusar) btnRecusar.classList.remove('hidden');
      if (tagObrigatorio) tagObrigatorio.classList.remove('hidden');
    } else {
      if (btnFecharTopo) btnFecharTopo.classList.remove('hidden');
      if (btnFecharRodape) btnFecharRodape.classList.remove('hidden');
      if (btnRecusar) btnRecusar.classList.add('hidden');
      if (tagObrigatorio) tagObrigatorio.classList.add('hidden');
    }
    lucide.createIcons();
  }
}

function fecharModalTermos() {
  const termoAceito = localStorage.getItem('cv_termo_aceito');
  if (termosObrigatorio && termoAceito !== 'true') {
    recusarTermos();
    return;
  }
  const modal = document.getElementById('modal-termos');
  if (modal) modal.classList.add('hidden');
}

function recusarTermos() {
  const avisoBloqueio = document.getElementById('termos-aviso-bloqueio');
  const conteudoTermos = document.getElementById('termos-conteudo-principal');
  if (conteudoTermos) conteudoTermos.classList.add('hidden');
  if (avisoBloqueio) {
    avisoBloqueio.classList.remove('hidden');
    lucide.createIcons();
  }
}

function voltarAosTermos() {
  const avisoBloqueio = document.getElementById('termos-aviso-bloqueio');
  const conteudoTermos = document.getElementById('termos-conteudo-principal');
  if (avisoBloqueio) avisoBloqueio.classList.add('hidden');
  if (conteudoTermos) {
    conteudoTermos.classList.remove('hidden');
    lucide.createIcons();
  }
}

function aceitarTermos() {
  try {
    localStorage.setItem('cv_termo_aceito', 'true');
  } catch (e) {}
  termosObrigatorio = false;
  const modal = document.getElementById('modal-termos');
  if (modal) modal.classList.add('hidden');
  showToast("Termos aceitos! Acesso liberado ao gerador de currículos.", "success");
}

// RESTAURAR / LIMPAR DADOS DO FORMULÁRIO (PRESERVANDO API KEY DA IA)
function restaurarDadosExemplo() {
  dadosCV = JSON.parse(JSON.stringify(DADOS_VAZIOS));
  try {
    localStorage.removeItem('cv_dados_usuario');
  } catch (e) {}
  atualizarCamposFormulario();
  atualizarEditorJson();
  renderizarPreview();
  showToast("Dados limpos! Campos prontos para digitação direta.", "info");
}

// TOAST HELPER
function showToast(msg, type = 'info') {
  const container = document.getElementById('toast-container');
  const toast = document.createElement('div');
  
  const colors = {
    success: 'bg-emerald-600 text-white',
    error: 'bg-rose-600 text-white',
    warning: 'bg-amber-600 text-white',
    info: 'bg-slate-800 text-white'
  };

  toast.className = `${colors[type] || colors.info} px-4 py-2.5 rounded-lg shadow-lg text-xs font-semibold flex items-center gap-2 transform transition-all duration-300 opacity-0 translate-y-2`;
  toast.innerHTML = `<span>${msg}</span>`;
  container.appendChild(toast);

  setTimeout(() => {
    toast.classList.remove('opacity-0', 'translate-y-2');
  }, 10);

  setTimeout(() => {
    toast.classList.add('opacity-0', 'translate-y-2');
    setTimeout(() => toast.remove(), 300);
  }, 3500);
}

/**
 * Toggle "Sem Cor de Fundo"
 * Adiciona/remove a classe .no-bg-mode no #preview-container.
 * O CSS em app.css intercepta [data-cv-header] e [data-cv-sidebar]
 * para remover backgrounds escuros e ajustar cores de texto.
 * O estado persiste via localStorage.
 */
function toggleNoBgMode() {
  const container = document.getElementById('preview-container');
  const btn       = document.getElementById('btn-toggle-no-bg');
  const icon      = document.getElementById('btn-no-bg-icon');
  const label     = document.getElementById('btn-no-bg-label');

  if (!container || !btn) return;

  const isActive = container.classList.toggle('no-bg-mode');

  // Persiste preferência
  localStorage.setItem('cv_no_bg_mode', isActive ? '1' : '0');

  // Atualiza visual do botão
  if (isActive) {
    btn.classList.add('bg-indigo-50', 'border-indigo-300', 'text-indigo-700');
    btn.classList.remove('bg-white', 'text-slate-700');
    icon.setAttribute('data-lucide', 'droplet-off');
    if (label) label.textContent = 'Com Fundo';
  } else {
    btn.classList.remove('bg-indigo-50', 'border-indigo-300', 'text-indigo-700');
    btn.classList.add('bg-white', 'text-slate-700');
    icon.setAttribute('data-lucide', 'droplet');
    if (label) label.textContent = 'Sem Fundo';
  }

  // Re-renderiza ícone Lucide atualizado
  if (typeof lucide !== 'undefined' && lucide.createIcons) {
    lucide.createIcons();
  }
}

/**
 * Restaura o estado do toggle de fundo na inicialização da página.
 * Chamado pelo DOMContentLoaded em index.html.
 */
function initNoBgMode() {
  const saved = localStorage.getItem('cv_no_bg_mode');
  if (saved === '1') {
    // Simula o clique para aplicar estado ativo de forma consistente
    const container = document.getElementById('preview-container');
    if (container) {
      container.classList.add('no-bg-mode');
      // Atualiza visual do botão sem chamar o toggle (evita flip)
      const btn   = document.getElementById('btn-toggle-no-bg');
      const icon  = document.getElementById('btn-no-bg-icon');
      const label = document.getElementById('btn-no-bg-label');
      if (btn) {
        btn.classList.add('bg-indigo-50', 'border-indigo-300', 'text-indigo-700');
        btn.classList.remove('bg-white', 'text-slate-700');
      }
      if (icon) icon.setAttribute('data-lucide', 'droplet-off');
      if (label) label.textContent = 'Com Fundo';
    }
  }
}
