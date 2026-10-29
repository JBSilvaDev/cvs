# -*- coding: utf-8 -*-
with open("index.html", "r", encoding="utf-8") as f:
    text = f.read()

# 1. Overlay de Carregamento da IA
overlay_html = """
  <!-- OVERLAY DE CARREGAMENTO IA GEMINI -->
  <div id="ia-loading-overlay" class="fixed inset-0 z-50 bg-slate-950/60 backdrop-blur-sm flex items-center justify-center p-4 hidden transition-all duration-300">
    <div class="bg-white rounded-2xl p-6 shadow-2xl border border-indigo-100 max-w-sm w-full flex flex-col items-center text-center space-y-4 animate-in fade-in zoom-in-95 duration-200">
      <div class="w-14 h-14 rounded-2xl bg-indigo-50 border border-indigo-100 text-indigo-600 flex items-center justify-center relative shadow-sm">
        <i data-lucide="sparkles" class="w-7 h-7 text-indigo-600 animate-pulse"></i>
        <div class="absolute -top-1 -right-1 w-3.5 h-3.5 rounded-full bg-emerald-500 border-2 border-white animate-ping"></div>
      </div>
      <div class="space-y-1">
        <h4 id="ia-loading-title" class="text-sm font-bold text-slate-800">Aprimorando com Gemini IA...</h4>
        <p id="ia-loading-desc" class="text-xs text-slate-500 leading-relaxed">Analisando o contexto e reescrevendo com padrão executivo ATS.</p>
      </div>
      <div class="w-full bg-slate-100 h-1.5 rounded-full overflow-hidden">
        <div class="bg-gradient-to-r from-indigo-500 via-purple-500 to-indigo-600 h-full w-full rounded-full animate-pulse"></div>
      </div>
      <div class="flex items-center gap-2 text-[11px] font-medium text-indigo-600 bg-indigo-50/80 px-3 py-1.5 rounded-lg border border-indigo-100">
        <i data-lucide="loader-2" class="w-3.5 h-3.5 animate-spin"></i>
        <span id="ia-loading-step">Conectando aos modelos Gemini 3.x...</span>
      </div>
    </div>
  </div>
"""

if 'id="ia-loading-overlay"' not in text:
    text = text.replace(
        '  <!-- MODAL: CONFIGURAÇÃO IA GEMINI -->',
        overlay_html + '\n  <!-- MODAL: CONFIGURAÇÃO IA GEMINI -->',
        1
    )
    print("Overlay de loading inserido no HTML!")

# 2. Inserir helpers de loading e aprimorar testarESalvarChaveIA e melhorarCampoComIA
helpers_and_ai = """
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
"""

import re

# Substituir o antigo testarESalvarChaveIA
pattern_test_save = re.compile(
    r"[ \t]*async function testarESalvarChaveIA\(\) \{[\s\S]*?btn\.disabled = false;\s*btn\.innerHTML = oldText;\s*lucide\.createIcons\(\);\s*\}\s*\}",
    re.DOTALL
)

if pattern_test_save.search(text):
    text = pattern_test_save.sub(helpers_and_ai.strip(), text, count=1)
    print("testarESalvarChaveIA e helpers visuais atualizados!")
else:
    print("AVISO: pattern_test_save nao encontrou match exato, tentando bloco simplificado...")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(text)

print("Etapa 1 salva no index.html")

