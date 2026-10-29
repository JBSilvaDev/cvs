// ==========================================================
// MÓDULO PYODIDE — Carregamento Python WASM e Geração Word
// ==========================================================

const CACHE_PYTHON_NAME = 'cv_python_modules_cache_v3';

async function obterConteudoModuloPython(filePath) {
  const tStart = performance.now();

  if ('caches' in window) {
    try {
      const cache = await caches.open(CACHE_PYTHON_NAME);
      const urlRelativa = './' + filePath;
      const cachedResp = await cache.match(urlRelativa);

      try {
        // Tenta obter da rede para garantir atualização
        const netResp = await fetch(urlRelativa, { cache: 'no-cache' });
        if (netResp.ok) {
          await cache.put(urlRelativa, netResp.clone());
          const text = await netResp.text();
          const ms = Math.round(performance.now() - tStart);
          console.log(`%c  ↳ [Python Module] ${filePath} (${text.length} bytes, ${ms}ms via rede)`, 'color: #64748b;');
          return text;
        }
      } catch (netErr) {
        // Se offline ou rede falhar, utiliza o cache local
        if (cachedResp) {
          const text = await cachedResp.text();
          const ms = Math.round(performance.now() - tStart);
          console.log(`%c  ↳ [Python Module] ${filePath} (${text.length} bytes, ${ms}ms via cache local)`, 'color: #0284c7;');
          return text;
        }
        throw netErr;
      }

      if (cachedResp) {
        const text = await cachedResp.text();
        const ms = Math.round(performance.now() - tStart);
        console.log(`%c  ↳ [Python Module] ${filePath} (${text.length} bytes, ${ms}ms via cache local)`, 'color: #0284c7;');
        return text;
      }
    } catch (e) {
      console.warn(`[Cache API] Fallback para fetch direto de ${filePath}:`, e);
    }
  }

  // Fallback sem Cache API
  const resp = await fetch('./' + filePath);
  if (!resp.ok) {
    throw new Error(`HTTP ${resp.status} ao carregar ${filePath}`);
  }
  const text = await resp.text();
  const ms = Math.round(performance.now() - tStart);
  console.log(`%c  ↳ [Python Module] ${filePath} (${text.length} bytes, ${ms}ms via fetch direto)`, 'color: #64748b;');
  return text;
}

// INICIALIZADOR DO PYODIDE (PYTHON NO NAVEGADOR VIA WASM COM CACHE E PARALELISMO)
async function inicializarPyodide() {
  const statusEl = document.getElementById('pyodide-status');
  const btnDownload = document.getElementById('btn-download-docx');
  const t0 = performance.now();
  
  console.log('%c🐍 [Pyodide WASM] 1/4 - Iniciando runtime CPython WebAssembly...', 'color: #f59e0b; font-weight: bold;');

  try {
    if (statusEl) {
      statusEl.innerHTML = `
        <div class="w-2 h-2 rounded-full bg-amber-500 animate-pulse"></div>
        <span>Iniciando WebAssembly Python...</span>
      `;
    }

    if (typeof loadPyodide !== 'function') {
      throw new Error("A função global loadPyodide() não foi encontrada. Verifique se o script pyodide.js foi carregado no CDN.");
    }

    pyodideInstance = await loadPyodide();
    window.pyodideInstance = pyodideInstance;
    console.log('%c🐍 [Pyodide WASM] Runtime Pyodide carregado com sucesso!', 'color: #10b981;');

    if (statusEl) {
      statusEl.innerHTML = `
        <div class="w-2 h-2 rounded-full bg-blue-500 animate-pulse"></div>
        <span>Instalando python-docx no browser...</span>
      `;
    }

    console.log('%c📦 [Pyodide WASM] 2/4 - Instalando pacote python-docx==1.1.2 via micropip...', 'color: #3b82f6; font-weight: bold;');
    await pyodideInstance.loadPackage("micropip");
    const micropip = pyodideInstance.pyimport("micropip");
    await micropip.install("python-docx==1.1.2");
    console.log('%c📦 [Pyodide WASM] python-docx instalado e disponível no ambiente!', 'color: #10b981;');

    if (statusEl) {
      statusEl.innerHTML = `
        <div class="w-2 h-2 rounded-full bg-indigo-500 animate-pulse"></div>
        <span>Carregando módulos Python (src)...</span>
      `;
    }

    // Lista de arquivos modulares do projeto em src/
    const modulosPython = [
      'src/__init__.py',
      'src/models.py',
      'src/helpers.py',
      'src/factory.py',
      'src/manager.py',
      'src/generators/__init__.py',
      'src/generators/base.py',
      'src/generators/classico.py',
      'src/generators/executivo.py',
      'src/generators/minimalista.py',
      'src/generators/sidebar.py',
      'src/generators/tech.py',
      'src/generators/moderno.py',
      'src/generators/criativo.py',
      'src/generators/operacoes.py',
      'src/generators/timeline.py',
      'src/generators/compacto.py',
      'src/generators/tech_midnight.py',
      'src/ai_enhancer.py'
    ];

    console.log(`%c📂 [Pyodide WASM] 3/4 - Carregando ${modulosPython.length} arquivos modulares de src/...`, 'color: #6366f1; font-weight: bold;');

    // Cria a árvore de pastas no Pyodide FS de forma segura
    try {
      pyodideInstance.FS.mkdirTree('/home/pyodide/src/generators');
    } catch (fsErr) {
      // Ignora se o diretório já existe
    }

    // Carregamento de todos os módulos EM PARALELO com cache inteligente
    const resultadosModulos = await Promise.all(
      modulosPython.map(async (filePath) => {
        const conteudo = await obterConteudoModuloPython(filePath);
        return { filePath, conteudo };
      })
    );

    // Grava no virtual filesystem do Pyodide
    for (const item of resultadosModulos) {
      pyodideInstance.FS.writeFile('/home/pyodide/' + item.filePath, item.conteudo);
    }
    console.log('%c📂 [Pyodide WASM] Todos os 19 arquivos gravados no filesystem virtual (/home/pyodide/src)', 'color: #10b981;');

    // Bridge em Python para orquestrar a geração com os módulos de src/
    console.log('%c⚙️ [Pyodide WASM] 4/4 - Compilando bridge Python e registrando geradores...', 'color: #8b5cf6; font-weight: bold;');
    await pyodideInstance.runPythonAsync(`
import sys
if '/home/pyodide' not in sys.path:
    sys.path.insert(0, '/home/pyodide')

import json
from src.models import Curriculo, CurriculoLoadError
from src.factory import CurriculoGeneratorFactory

def python_gerar_docx(json_str: str, modelo_id: str) -> bytes:
    data = json.loads(json_str)
    curriculo = Curriculo.from_dict(data)
    generator = CurriculoGeneratorFactory.get_generator(modelo_id, curriculo)
    
    out_path = f"/tmp/cv_gerado_{modelo_id}.docx"
    generator.generate(out_path)
    
    with open(out_path, "rb") as f:
        return f.read()

# Validação do ambiente: testa se a Factory consegue carregar todos os geradores
print("✓ [Pyodide Python] Factory carregada com modelos:", list(CurriculoGeneratorFactory.listar_modelos().keys()))
`);

    pyodideReady = true;
    window.pyodideReady = true;
    if (btnDownload) btnDownload.disabled = false;

    const deltaTotal = Math.round(performance.now() - t0);
    console.log(`%c✨ [Pyodide WASM] 100% OPERACIONAL! Todos os módulos prontos para compilar Word (.docx) em ${deltaTotal}ms`, 'color: #10b981; font-weight: bold; font-size: 13px;');

    if (statusEl) {
      statusEl.className = "flex items-center gap-2 px-3 py-1.5 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-800 text-xs font-semibold";
      statusEl.innerHTML = `
        <div class="w-2 h-2 rounded-full bg-emerald-500"></div>
        <span>Python Ativo</span>
      `;
    }
  } catch (err) {
    console.error("❌ [Pyodide WASM] Erro ao inicializar Python no navegador:", err);
    if (statusEl) {
      statusEl.className = "flex items-center gap-2 px-3 py-1.5 rounded-lg bg-rose-50 border border-rose-200 text-rose-800 text-xs font-medium";
      statusEl.innerHTML = `
        <div class="w-2 h-2 rounded-full bg-rose-500"></div>
        <span>Falha no Python</span>
      `;
    }
    if (typeof showToast === 'function') {
      showToast("Falha ao inicializar módulos Python: " + err.message, "error");
    }
  }
}

async function gerarWordClientSide() {
  console.log(`%c📄 [Word .docx] Iniciando compilação do Modelo ${modeloSelecionado}...`, 'color: #6366f1; font-weight: bold;');
  if (!pyodideReady || !pyodideInstance) {
    if (pyodideInitPromise) {
      if (typeof showToast === 'function') showToast("Aguardando carregamento dos módulos Python...", "info");
      await pyodideInitPromise;
    }
    if (!pyodideReady || !pyodideInstance) {
      if (typeof showToast === 'function') showToast("Falha na inicialização do Python no navegador. Recarregue a página.", "error");
      return;
    }
  }

  const btn = document.getElementById('btn-download-docx');
  const oldHtml = btn ? btn.innerHTML : '';
  if (btn) {
    btn.disabled = true;
    btn.innerHTML = `<i data-lucide="loader-2" class="w-4 h-4 animate-spin"></i> <span>Compilando .docx...</span>`;
  }
  if (window.lucide) lucide.createIcons();

  try {
    const dadosParaGerar = (typeof obterDadosRenderizacao === 'function') ? obterDadosRenderizacao() : (window.dadosCV || {});
    const jsonStr = JSON.stringify(dadosParaGerar);
    
    // Se for o Modelo 07 (Tech Midnight), busca a imagem do QR Code para disponibilizar no Pyodide FS
    if (String(modeloSelecionado) === '7' || modeloSelecionado === 'tech_midnight') {
      try {
        const cand = dadosParaGerar.candidato || {};
        let qrData = '';
        if (cand.telefone) {
          const cleanTel = cand.telefone.replace(/\D/g, '');
          qrData = cleanTel ? `https://wa.me/55${cleanTel}` : cand.telefone;
        } else if (cand.email) {
          qrData = `mailto:${cand.email}`;
        } else {
          qrData = 'https://github.com/JBSilvaDev';
        }
        const qrUrl = `https://api.qrserver.com/v1/create-qr-code/?size=150x150&data=${encodeURIComponent(qrData)}`;
        console.log('📱 [QR Code] Pré-carregando QR Code para o modelo Tech Midnight:', qrUrl);
        const qrResp = await fetch(qrUrl);
        if (qrResp.ok) {
          const qrBuf = await qrResp.arrayBuffer();
          pyodideInstance.FS.writeFile('/tmp/qr_contact.png', new Uint8Array(qrBuf));
          console.log('✓ [QR Code] Imagem salva em /tmp/qr_contact.png');
        }
      } catch (qrErr) {
        console.warn('Aviso: Não foi possível obter QR Code via fetch:', qrErr);
      }
    }

    // Passa os parâmetros para a função Python
    pyodideInstance.globals.set("temp_json_str", jsonStr);
    pyodideInstance.globals.set("temp_model_id", String(modeloSelecionado));

    const tDocxStart = performance.now();
    const pyResult = await pyodideInstance.runPythonAsync(`
      python_gerar_docx(temp_json_str, temp_model_id)
    `);
    const docxMs = Math.round(performance.now() - tDocxStart);
    console.log(`%c✓ [Word .docx] Documento compilado em Python com sucesso (${docxMs}ms)!`, 'color: #10b981; font-weight: bold;');

    // Converte o retorno Python (bytes) para Uint8Array do JavaScript
    const docxBytes = pyResult.toJs();
    const blob = new Blob([docxBytes], { 
      type: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document' 
    });

    // Trigger download
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    const nomesModelos = { 
      '1': 'Classico', 
      '2': 'Executivo', 
      '3': 'Minimalista', 
      '4': 'Sidebar', 
      '5': 'Tech',
      '6': 'Moderno',
      '7': 'Tech_Midnight',
      '8': 'Operacoes',
      '9': 'Timeline',
      '10': 'Compacto'
    };
    a.href = url;
    const numMod = String(modeloSelecionado).padStart(2, '0');
    a.download = `CV_Modelo_${numMod}_${nomesModelos[modeloSelecionado] || 'Curriculo'}.docx`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);

    if (typeof showToast === 'function') {
      showToast("Currículo Word (.docx) gerado com sucesso!", "success");
    }
  } catch (err) {
    console.error("❌ [Word .docx] Erro na compilação do Word:", err);
    if (typeof showToast === 'function') {
      showToast("Erro ao compilar documento Word: " + err.message, "error");
    }
  } finally {
    if (btn) {
      btn.disabled = false;
      btn.innerHTML = oldHtml;
    }
    if (window.lucide) lucide.createIcons();
  }
}
