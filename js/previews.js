/**
 * Renderizadores de Preview HTML para os 5 Modelos de Currículo
 * Módulo desacoplado para facilitar manutenção e customização visual.
 */

const CurriculoPreviews = {
  /**
   * MODELO 01: CLÁSSICO CORPORATIVO (Navy & Coral Red)
   */
  renderClassico(dadosCV) {
    const c = dadosCV.candidato || {};
    const exp = (dadosCV.experiencias || []).slice(0, 3);
    const semExpTxt = dadosCV.sem_experiencia_texto || 'Em busca da primeira oportunidade profissional para aplicar conhecimentos, demonstrar dedicação e aprender novas funções com agilidade e responsabilidade.';
    const edu = dadosCV.educacao || [];
    const cert = dadosCV.cursos_certificados || [];
    const hab = dadosCV.habilidades || [];
    const obj = dadosCV.objetivo || '';
    const sobreMim = dadosCV.sobre_mim || '';

    return `
      <div style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; color: #333; line-height: 1.5; font-size: 13px;">
        <div style="background-color: #2C3E50; color: white; padding: 22px; text-align: center; border-radius: 6px; border-bottom: 4px solid #E74C3C; margin-bottom: 20px;">
          <h1 style="font-size: 24px; font-weight: bold; margin: 0 0 6px 0; letter-spacing: 1px;">${c.nome || ''}</h1>
          <p style="font-size: 11.5px; color: #ECF0F1; margin: 0;">
            ${[c.email, c.telefone, c.localidade, c.nacionalidade].filter(Boolean).join(' &nbsp;•&nbsp; ')}
          </p>
        </div>

        ${sobreMim ? `
          <div style="margin-bottom: 18px;">
            <h2 style="font-size: 13.5px; font-weight: bold; color: #2C3E50; border-bottom: 2px solid #E74C3C; padding-bottom: 4px; margin-bottom: 8px; text-transform: uppercase;">Sobre Mim</h2>
            <p style="font-size: 12px; color: #444; margin: 0; line-height: 1.5;">${sobreMim}</p>
          </div>
        ` : ''}

        ${obj ? `
          <div style="margin-bottom: 18px;">
            <h2 style="font-size: 13.5px; font-weight: bold; color: #2C3E50; border-bottom: 2px solid #E74C3C; padding-bottom: 4px; margin-bottom: 8px; text-transform: uppercase;">Objetivo</h2>
            <div style="background: #F9F9F9; padding: 10px 14px; border-left: 3px solid #E74C3C; font-style: italic; font-size: 12px; color: #444;">${obj}</div>
          </div>
        ` : ''}

        <div style="margin-bottom: 18px;">
          <h2 style="font-size: 13.5px; font-weight: bold; color: #2C3E50; border-bottom: 2px solid #E74C3C; padding-bottom: 4px; margin-bottom: 10px; text-transform: uppercase;">Experiência Profissional</h2>
          ${exp.length ? exp.map(e => `
            <div style="margin-bottom: 12px;">
              <div style="display: flex; justify-content: space-between; align-items: baseline;">
                <span style="font-weight: bold; font-size: 13px; color: #2C3E50;">${e.cargo}</span>
                <span style="font-weight: bold; font-size: 11.5px; color: #E74C3C;">${e.periodo}</span>
              </div>
              <div style="font-size: 12px; color: #7F8C8D; margin-bottom: 4px;">${e.empresa}</div>
              ${e.descricao ? `<p style="font-size: 12px; margin: 0 0 4px 0; color: #444;">${e.descricao}</p>` : ''}
              ${(e.atividades || []).map(a => `<div style="font-size: 11.5px; color: #555; margin-left: 14px;">▸ ${a}</div>`).join('')}
            </div>
          `).join('') : `
            <div style="background: #F9F9F9; padding: 10px 14px; border-left: 3px solid #2C3E50; font-style: italic; font-size: 12px; color: #555;">
              ${semExpTxt}
            </div>
          `}
        </div>

        <div style="margin-bottom: 18px;">
          <h2 style="font-size: 13.5px; font-weight: bold; color: #2C3E50; border-bottom: 2px solid #E74C3C; padding-bottom: 4px; margin-bottom: 10px; text-transform: uppercase;">Educação & Certificados</h2>
          ${edu.map(ed => `
            <div style="margin-bottom: 8px;">
              <div style="font-weight: bold; color: #2C3E50; font-size: 12.5px;">${ed.curso} <span style="color: #E74C3C; font-size: 11.5px;">(${ed.periodo})</span></div>
              <div style="font-size: 12px; color: #7F8C8D;">${ed.instituicao}</div>
            </div>
          `).join('')}
          ${cert.map(cr => `
            <div style="margin-bottom: 8px;">
              <div style="font-weight: bold; color: #2C3E50; font-size: 12.5px;">${cr.titulo} <span style="color: #E74C3C; font-size: 11.5px;">[${cr.periodo}]</span></div>
              <div style="font-size: 12px; color: #7F8C8D;">${cr.instituicao}</div>
              ${cr.descricao ? `<div style="font-size: 11px; color: #555; margin-top: 2px;">${cr.descricao}</div>` : ''}
            </div>
          `).join('')}
        </div>

        ${hab.length ? `
          <div>
            <h2 style="font-size: 13.5px; font-weight: bold; color: #2C3E50; border-bottom: 2px solid #E74C3C; padding-bottom: 4px; margin-bottom: 10px; text-transform: uppercase;">Habilidades</h2>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 8px;">
              ${hab.map(h => `
                <div style="background: #F9F9F9; padding: 6px 10px; border-left: 3px solid #E74C3C; font-size: 11.5px; font-weight: 600; color: #2C3E50;">✓ ${h}</div>
              `).join('')}
            </div>
          </div>
        ` : ''}
      </div>
    `;
  },

  /**
   * MODELO 02: EXECUTIVO ELEGANTE (Deep Blue & Amber)
   */
  renderExecutivo(dadosCV) {
    const c = dadosCV.candidato || {};
    const exp = (dadosCV.experiencias || []).slice(0, 3);
    const semExpTxt = dadosCV.sem_experiencia_texto || 'Em busca da primeira oportunidade profissional para aplicar conhecimentos, demonstrar dedicação e aprender novas funções com agilidade e responsabilidade.';
    const edu = dadosCV.educacao || [];
    const cert = dadosCV.cursos_certificados || [];
    const hab = dadosCV.habilidades || [];
    const obj = dadosCV.objetivo || '';
    const sobreMim = dadosCV.sobre_mim || '';

    return `
      <div style="font-family: Georgia, serif; color: #2D3748; line-height: 1.5; font-size: 13px;">
        <div style="border-top: 5px solid #1A365D; padding-top: 10px; margin-bottom: 18px;">
          <h1 style="font-size: 26px; font-weight: bold; color: #1A365D; margin: 0 0 2px 0; letter-spacing: 0.5px;">${c.nome || ''}</h1>
          <div style="font-family: 'Segoe UI', sans-serif; font-size: 11px; font-weight: bold; color: #C05621; margin-bottom: 8px; letter-spacing: 1px;">PROFISSIONAL DE OPERAÇÕES & PRODUÇÃO</div>
          <div style="font-family: 'Segoe UI', sans-serif; font-size: 11.5px; color: #718096; border-bottom: 1px dashed #CBD5E0; padding-bottom: 8px;">
            ${[c.email, c.telefone, c.localidade, c.nacionalidade].filter(Boolean).join(' &nbsp;•&nbsp; ')}
          </div>
        </div>

        ${sobreMim ? `
          <div style="margin-bottom: 18px;">
            <h2 style="font-family: 'Segoe UI', sans-serif; font-size: 13px; font-weight: bold; color: #1A365D; border-bottom: 2px solid #C05621; padding-bottom: 3px; margin-bottom: 8px; text-transform: uppercase;">Sobre Mim</h2>
            <p style="font-size: 12px; color: #4A5568; margin: 0; line-height: 1.5;">${sobreMim}</p>
          </div>
        ` : ''}

        ${obj ? `
          <div style="margin-bottom: 18px;">
            <h2 style="font-family: 'Segoe UI', sans-serif; font-size: 13px; font-weight: bold; color: #1A365D; border-bottom: 2px solid #C05621; padding-bottom: 3px; margin-bottom: 8px; text-transform: uppercase;">Objetivo Profissional</h2>
            <div style="background: #F7FAFC; padding: 10px 14px; border-left: 3px solid #1A365D; font-size: 12px; color: #4A5568;">${obj}</div>
          </div>
        ` : ''}

        <div style="margin-bottom: 18px;">
          <h2 style="font-family: 'Segoe UI', sans-serif; font-size: 13px; font-weight: bold; color: #1A365D; border-bottom: 2px solid #C05621; padding-bottom: 3px; margin-bottom: 10px; text-transform: uppercase;">Experiência Profissional</h2>
          ${exp.length ? exp.map(e => `
            <div style="margin-bottom: 12px;">
              <div style="display: flex; justify-content: space-between; align-items: baseline;">
                <span style="font-weight: bold; font-size: 13px; color: #1A365D;">● ${e.cargo}</span>
                <span style="font-family: 'Segoe UI', sans-serif; font-weight: bold; font-size: 11px; color: #C05621;">[${e.periodo}]</span>
              </div>
              <div style="font-family: 'Segoe UI', sans-serif; font-weight: 600; font-size: 12px; color: #2D3748; margin: 2px 0 4px 12px;">${e.empresa}</div>
              ${e.descricao ? `<p style="font-size: 12px; margin: 0 0 4px 12px; color: #4A5568;">${e.descricao}</p>` : ''}
              ${(e.atividades || []).map(a => `<div style="font-family: 'Segoe UI', sans-serif; font-size: 11.5px; color: #4A5568; margin-left: 20px;">■ ${a}</div>`).join('')}
            </div>
          `).join('') : `
            <div style="background: #F7FAFC; padding: 10px 14px; border-left: 3px solid #1A365D; font-style: italic; font-size: 12px; color: #4A5568;">
              ${semExpTxt}
            </div>
          `}
        </div>

        <div style="margin-bottom: 18px;">
          <h2 style="font-family: 'Segoe UI', sans-serif; font-size: 13px; font-weight: bold; color: #1A365D; border-bottom: 2px solid #C05621; padding-bottom: 3px; margin-bottom: 10px; text-transform: uppercase;">Formação & Certificações</h2>
          <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 8px;">
            ${edu.map(ed => `
              <div style="background: #F8FAFC; border: 1px solid #E2E8F0; padding: 8px 10px; border-radius: 4px;">
                <div style="font-weight: bold; color: #1A365D; font-size: 12px;">${ed.curso}</div>
                <div style="font-family: 'Segoe UI', sans-serif; color: #C05621; font-weight: bold; font-size: 10.5px;">${ed.periodo}</div>
                <div style="font-family: 'Segoe UI', sans-serif; font-size: 11px; color: #718096;">${ed.instituicao}</div>
              </div>
            `).join('')}
            ${cert.map(cr => `
              <div style="background: #F8FAFC; border: 1px solid #E2E8F0; padding: 8px 10px; border-radius: 4px;">
                <div style="font-weight: bold; color: #1A365D; font-size: 12px;">${cr.titulo}</div>
                <div style="font-family: 'Segoe UI', sans-serif; color: #C05621; font-weight: bold; font-size: 10.5px;">${cr.periodo}</div>
                <div style="font-family: 'Segoe UI', sans-serif; font-size: 11px; color: #718096;">${cr.instituicao}</div>
              </div>
            `).join('')}
          </div>
        </div>

        ${hab.length ? `
          <div>
            <h2 style="font-family: 'Segoe UI', sans-serif; font-size: 13px; font-weight: bold; color: #1A365D; border-bottom: 2px solid #C05621; padding-bottom: 3px; margin-bottom: 8px; text-transform: uppercase;">Competências</h2>
            <div style="font-family: 'Segoe UI', sans-serif; font-size: 12px; font-weight: 600; color: #1A365D;">
              ${hab.join(' &nbsp;&nbsp;|&nbsp;&nbsp; ')}
            </div>
          </div>
        ` : ''}
      </div>
    `;
  },

  /**
   * MODELO 03: MINIMALISTA CLEAN (Charcoal & Forest Green)
   */
  renderMinimalista(dadosCV) {
    const c = dadosCV.candidato || {};
    const exp = (dadosCV.experiencias || []).slice(0, 3);
    const semExpTxt = dadosCV.sem_experiencia_texto || 'Em busca da primeira oportunidade profissional para aplicar conhecimentos, demonstrar dedicação e aprender novas funções com agilidade e responsabilidade.';
    const edu = dadosCV.educacao || [];
    const cert = dadosCV.cursos_certificados || [];
    const hab = dadosCV.habilidades || [];
    const obj = dadosCV.objetivo || '';
    const sobreMim = dadosCV.sobre_mim || '';

    return `
      <div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; color: #111827; line-height: 1.5; font-size: 12.5px;">
        <div style="border-bottom: 1px solid #E5E7EB; padding-bottom: 14px; margin-bottom: 18px;">
          <h1 style="font-size: 26px; font-weight: 800; color: #111827; margin: 0 0 2px 0;">${c.nome || ''}</h1>
          <div style="font-size: 11px; font-weight: 700; color: #059669; text-transform: uppercase; margin-bottom: 6px;">Auxiliar de Produção & Operações</div>
          <div style="font-size: 11.5px; color: #6B7280;">
            ${[c.email, c.telefone, c.localidade, c.nacionalidade].filter(Boolean).join(' &nbsp;/&nbsp; ')}
          </div>
        </div>

        ${sobreMim ? `
          <div style="display: flex; margin-bottom: 16px;">
            <div style="width: 120px; font-size: 11px; font-weight: 700; color: #9CA3AF; text-transform: uppercase; flex-shrink: 0;">Sobre Mim</div>
            <div style="flex: 1; font-size: 12px; color: #374151;">${sobreMim}</div>
          </div>
        ` : ''}

        ${obj ? `
          <div style="display: flex; margin-bottom: 16px;">
            <div style="width: 120px; font-size: 11px; font-weight: 700; color: #9CA3AF; text-transform: uppercase; flex-shrink: 0;">Objetivo</div>
            <div style="flex: 1; font-size: 12px; color: #374151;">${obj}</div>
          </div>
        ` : ''}

        <div style="display: flex; margin-bottom: 16px;">
          <div style="width: 120px; font-size: 11px; font-weight: 700; color: #9CA3AF; text-transform: uppercase; flex-shrink: 0;">Experiência</div>
          <div style="flex: 1;">
            ${exp.length ? exp.map(e => `
              <div style="margin-bottom: 12px;">
                <div style="font-weight: 700; font-size: 12.5px; color: #111827;">${e.cargo} <span style="font-weight: 400; color: #6B7280; font-size: 11px;">– ${e.periodo}</span></div>
                <div style="font-size: 11.5px; color: #059669; margin-bottom: 3px;">${e.empresa}</div>
                ${e.descricao ? `<p style="font-size: 11.5px; color: #4B5563; margin: 0 0 4px 0;">${e.descricao}</p>` : ''}
                ${(e.atividades || []).map(a => `<div style="font-size: 11px; color: #6B7280;">– ${a}</div>`).join('')}
              </div>
            `).join('') : `
              <div style="font-style: italic; font-size: 12px; color: #4B5563;">
                ${semExpTxt}
              </div>
            `}
          </div>
        </div>

        <div style="display: flex; margin-bottom: 16px;">
          <div style="width: 120px; font-size: 11px; font-weight: 700; color: #9CA3AF; text-transform: uppercase; flex-shrink: 0;">Educação</div>
          <div style="flex: 1;">
            ${edu.map(ed => `
              <div style="margin-bottom: 6px;">
                <span style="font-weight: 700; color: #111827;">${ed.curso}</span> <span style="color: #6B7280; font-size: 11px;">(${ed.periodo})</span>
                <div style="color: #059669; font-size: 11.5px;">${ed.instituicao}</div>
              </div>
            `).join('')}
            ${cert.map(cr => `
              <div style="margin-top: 8px;">
                <span style="font-weight: 700; color: #111827;">${cr.titulo}</span> <span style="color: #6B7280; font-size: 11px;">– ${cr.periodo}</span>
                <div style="color: #059669; font-size: 11.5px;">${cr.instituicao}</div>
              </div>
            `).join('')}
          </div>
        </div>

        ${hab.length ? `
          <div style="display: flex;">
            <div style="width: 120px; font-size: 11px; font-weight: 700; color: #9CA3AF; text-transform: uppercase; flex-shrink: 0;">Competências</div>
            <div style="flex: 1; font-size: 11.5px; color: #374151;">
              ${hab.join(' &nbsp;•&nbsp; ')}
            </div>
          </div>
        ` : ''}
      </div>
    `;
  },

  /**
   * MODELO 04: SIDEBAR DUAS COLUNAS (Dark Slate Sidebar)
   */
  renderSidebar(dadosCV) {
    const c = dadosCV.candidato || {};
    const exp = (dadosCV.experiencias || []).slice(0, 3);
    const semExpTxt = dadosCV.sem_experiencia_texto || 'Em busca da primeira oportunidade profissional para aplicar conhecimentos, demonstrar dedicação e aprender novas funções com agilidade e responsabilidade.';
    const edu = dadosCV.educacao || [];
    const cert = dadosCV.cursos_certificados || [];
    const hab = dadosCV.habilidades || [];
    const obj = dadosCV.objetivo || '';
    const sobreMim = dadosCV.sobre_mim || '';

    return `
      <div style="display: flex; min-height: 270mm; font-family: 'Segoe UI', sans-serif; font-size: 12px; margin: -32px; border-radius: 4px; overflow: hidden;">
        <!-- SIDEBAR ESQUERDA -->
        <div style="width: 35%; background: #1E293B; color: #F8FAFC; padding: 26px 20px;">
          <div style="text-align: center; margin-bottom: 20px;">
            <div style="font-size: 18px; font-weight: bold; color: #38BDF8; margin-bottom: 4px;">● CS ●</div>
            <div style="font-size: 10px; color: #94A3B8; text-transform: uppercase; letter-spacing: 1px;">Perfil Profissional</div>
          </div>

          <div style="margin-bottom: 20px;">
            <div style="font-size: 10.5px; font-weight: bold; color: #38BDF8; text-transform: uppercase; border-bottom: 1px solid #334155; padding-bottom: 4px; margin-bottom: 10px;">Contato</div>
            ${c.email ? `<div style="font-size: 9px; color: #94A3B8; font-weight: bold;">E-MAIL</div><div style="font-size: 11px; color: white; margin-bottom: 6px;">${c.email}</div>` : ''}
            ${c.telefone ? `<div style="font-size: 9px; color: #94A3B8; font-weight: bold;">TELEFONE</div><div style="font-size: 11px; color: white; margin-bottom: 6px;">${c.telefone}</div>` : ''}
            ${c.localidade ? `<div style="font-size: 9px; color: #94A3B8; font-weight: bold;">LOCALIZAÇÃO</div><div style="font-size: 11px; color: white; margin-bottom: 6px;">${c.localidade}</div>` : ''}
            ${c.nacionalidade ? `<div style="font-size: 9px; color: #94A3B8; font-weight: bold;">NACIONALIDADE</div><div style="font-size: 11px; color: white;">${c.nacionalidade}</div>` : ''}
          </div>

          ${hab.length ? `
            <div style="margin-bottom: 20px;">
              <div style="font-size: 10.5px; font-weight: bold; color: #38BDF8; text-transform: uppercase; border-bottom: 1px solid #334155; padding-bottom: 4px; margin-bottom: 8px;">Habilidades</div>
              ${hab.map(h => `<div style="font-size: 10.5px; color: #CBD5E1; margin-bottom: 4px;">▸ ${h}</div>`).join('')}
            </div>
          ` : ''}

          ${edu.length ? `
            <div style="margin-bottom: 16px;">
              <div style="font-size: 10.5px; font-weight: bold; color: #38BDF8; text-transform: uppercase; border-bottom: 1px solid #334155; padding-bottom: 4px; margin-bottom: 8px;">Educação</div>
              ${edu.map(ed => `
                <div style="margin-bottom: 6px;">
                  <div style="font-weight: bold; color: white; font-size: 10.5px;">${ed.curso}</div>
                  <div style="font-size: 9.5px; color: #94A3B8;">${ed.instituicao}</div>
                </div>
              `).join('')}
            </div>
          ` : ''}
        </div>

        <!-- CONTEÚDO DIREITA -->
        <div style="width: 65%; background: white; padding: 26px 26px; color: #0F172A;">
          <div style="border-bottom: 2px solid #E2E8F0; padding-bottom: 12px; margin-bottom: 16px;">
            <h1 style="font-size: 22px; font-weight: bold; color: #0F172A; margin: 0 0 4px 0;">${c.nome || ''}</h1>
            <div style="font-size: 11px; font-weight: 700; color: #0284C7; text-transform: uppercase;">Operações Industriais & Produção</div>
          </div>

          ${sobreMim ? `
            <div style="margin-bottom: 16px;">
              <div style="font-size: 11.5px; font-weight: bold; color: #0F172A; text-transform: uppercase; border-bottom: 1px solid #E2E8F0; padding-bottom: 3px; margin-bottom: 6px;">Sobre Mim</div>
              <p style="font-size: 11.5px; color: #475569; margin: 0; line-height: 1.5;">${sobreMim}</p>
            </div>
          ` : ''}

          ${obj ? `
            <div style="margin-bottom: 16px;">
              <div style="font-size: 11.5px; font-weight: bold; color: #0F172A; text-transform: uppercase; border-bottom: 1px solid #E2E8F0; padding-bottom: 3px; margin-bottom: 6px;">Objetivo</div>
              <p style="font-size: 11.5px; color: #475569; margin: 0;">${obj}</p>
            </div>
          ` : ''}

          <div style="margin-bottom: 16px;">
            <div style="font-size: 11.5px; font-weight: bold; color: #0F172A; text-transform: uppercase; border-bottom: 1px solid #E2E8F0; padding-bottom: 3px; margin-bottom: 8px;">Experiência Profissional</div>
            ${exp.length ? exp.map(e => `
              <div style="margin-bottom: 12px;">
                <div style="display: flex; justify-content: space-between;">
                  <span style="font-weight: bold; color: #0F172A; font-size: 12px;">${e.cargo}</span>
                  <span style="color: #0284C7; font-weight: 600; font-size: 10.5px;">${e.periodo}</span>
                </div>
                <div style="font-size: 11px; color: #64748B; margin-bottom: 3px;">${e.empresa}</div>
                ${e.descricao ? `<p style="font-size: 11px; color: #334155; margin: 0 0 3px 0;">${e.descricao}</p>` : ''}
                ${(e.atividades || []).map(a => `<div style="font-size: 10.5px; color: #475569; margin-left: 10px;">• ${a}</div>`).join('')}
              </div>
            `).join('') : `
              <p style="font-size: 11.5px; font-style: italic; color: #475569; margin: 0;">
                ${semExpTxt}
              </p>
            `}
          </div>

          ${cert.length ? `
            <div>
              <div style="font-size: 11.5px; font-weight: bold; color: #0F172A; text-transform: uppercase; border-bottom: 1px solid #E2E8F0; padding-bottom: 3px; margin-bottom: 8px;">Certificações</div>
              ${cert.map(cr => `
                <div style="margin-bottom: 8px;">
                  <div style="font-weight: bold; color: #0F172A; font-size: 11.5px;">${cr.titulo} <span style="font-size: 10px; color: #0284C7;">[${cr.periodo}]</span></div>
                  <div style="font-size: 10.5px; color: #64748B;">${cr.instituicao}</div>
                  ${cr.descricao ? `<div style="font-size: 10px; color: #475569; margin-top: 2px;">${cr.descricao}</div>` : ''}
                </div>
              `).join('')}
            </div>
          ` : ''}
        </div>
      </div>
    `;
  },

  /**
   * MODELO 05: TECH & INOVAÇÃO (Modern Indigo)
   */
  renderTech(dadosCV) {
    const c = dadosCV.candidato || {};
    const exp = (dadosCV.experiencias || []).slice(0, 3);
    const semExpTxt = dadosCV.sem_experiencia_texto || 'Em busca da primeira oportunidade profissional para aplicar conhecimentos, demonstrar dedicação e aprender novas funções com agilidade e responsabilidade.';
    const edu = dadosCV.educacao || [];
    const cert = dadosCV.cursos_certificados || [];
    const hab = dadosCV.habilidades || [];
    const obj = dadosCV.objetivo || '';
    const sobreMim = dadosCV.sobre_mim || '';

    return `
      <div style="font-family: 'Inter', system-ui, sans-serif; color: #0F172A; line-height: 1.5; font-size: 12.5px;">
        <div style="background: linear-gradient(135deg, #4F46E5, #7C3AED); color: white; padding: 22px; border-radius: 10px; margin-bottom: 18px; box-shadow: 0 4px 6px -1px rgba(79, 70, 229, 0.2);">
          <h1 style="font-size: 24px; font-weight: 800; margin: 0 0 4px 0; letter-spacing: -0.5px;">${c.nome || ''}</h1>
          <div style="font-size: 11px; font-weight: 600; color: #E0E7FF; margin-bottom: 8px; text-transform: uppercase; letter-spacing: 0.5px;">AUXILIAR DE PRODUÇÃO • OPERAÇÕES & LOGÍSTICA</div>
          <div style="font-size: 11px; color: white; font-weight: 500;">
            ${[c.email ? '📧 ' + c.email : null, c.telefone ? '📱 ' + c.telefone : null, c.localidade ? '📍 ' + c.localidade : null, c.nacionalidade ? '🌐 ' + c.nacionalidade : null].filter(Boolean).join(' &nbsp;&nbsp; ')}
          </div>
        </div>

        ${sobreMim ? `
          <div style="margin-bottom: 16px;">
            <div style="font-size: 12px; font-weight: 800; color: #4F46E5; margin-bottom: 6px; text-transform: uppercase; letter-spacing: 0.5px;">👤 Sobre Mim</div>
            <div style="background: #F8FAFC; border: 1px solid #E2E8F0; border-left: 4px solid #4F46E5; padding: 10px 14px; border-radius: 6px; font-size: 12px; color: #475569;">${sobreMim}</div>
          </div>
        ` : ''}

        ${obj ? `
          <div style="margin-bottom: 16px;">
            <div style="font-size: 12px; font-weight: 800; color: #4F46E5; margin-bottom: 6px; text-transform: uppercase; letter-spacing: 0.5px;">🎯 Objetivo Profissional</div>
            <div style="background: #F8FAFC; border: 1px solid #E2E8F0; border-left: 4px solid #4F46E5; padding: 10px 14px; border-radius: 6px; font-size: 12px; color: #475569;">${obj}</div>
          </div>
        ` : ''}

        <div style="margin-bottom: 16px;">
          <div style="font-size: 12px; font-weight: 800; color: #4F46E5; margin-bottom: 8px; text-transform: uppercase; letter-spacing: 0.5px;">💼 Experiência Profissional</div>
          ${exp.length ? exp.map(e => `
            <div style="background: white; border: 1px solid #E2E8F0; border-radius: 8px; padding: 12px; margin-bottom: 8px;">
              <div style="display: flex; justify-content: space-between; align-items: baseline;">
                <span style="font-weight: 700; color: #0F172A; font-size: 12.5px;">${e.cargo}</span>
                <span style="background: #EEF2FF; color: #4F46E5; font-weight: 700; font-size: 10px; padding: 2px 8px; border-radius: 12px;">${e.periodo}</span>
              </div>
              <div style="font-size: 11.5px; color: #64748B; margin: 2px 0 4px 0;">${e.empresa}</div>
              ${e.descricao ? `<p style="font-size: 11.5px; color: #475569; margin: 0 0 6px 0;">${e.descricao}</p>` : ''}
              ${(e.atividades || []).map(a => `<div style="font-size: 11px; color: #334155; margin-left: 8px;">✓ ${a}</div>`).join('')}
            </div>
          `).join('') : `
            <div style="background: #F8FAFC; border: 1px solid #E2E8F0; border-left: 4px solid #4F46E5; padding: 10px 14px; border-radius: 6px; font-style: italic; font-size: 12px; color: #475569;">
              ${semExpTxt}
            </div>
          `}
        </div>

        <div style="margin-bottom: 16px;">
          <div style="font-size: 12px; font-weight: 800; color: #4F46E5; margin-bottom: 8px; text-transform: uppercase; letter-spacing: 0.5px;">🎓 Formação & Certificações</div>
          <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 8px;">
            ${edu.map(ed => `
              <div style="background: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 6px; padding: 8px 10px;">
                <div style="font-weight: 700; color: #0F172A; font-size: 11.5px;">${ed.curso}</div>
                <div style="font-size: 10px; font-weight: 700; color: #4F46E5;">${ed.periodo}</div>
                <div style="font-size: 10.5px; color: #64748B;">${ed.instituicao}</div>
              </div>
            `).join('')}
            ${cert.map(cr => `
              <div style="background: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 6px; padding: 8px 10px;">
                <div style="font-weight: 700; color: #0F172A; font-size: 11.5px;">${cr.titulo}</div>
                <div style="font-size: 10px; font-weight: 700; color: #4F46E5;">${cr.periodo}</div>
                <div style="font-size: 10.5px; color: #64748B;">${cr.instituicao}</div>
              </div>
            `).join('')}
          </div>
        </div>

        ${hab.length ? `
          <div>
            <div style="font-size: 12px; font-weight: 800; color: #4F46E5; margin-bottom: 8px; text-transform: uppercase; letter-spacing: 0.5px;">⚡ Habilidades & Competências</div>
            <div style="display: flex; flex-wrap: wrap; gap: 6px;">
              ${hab.map((h, i) => {
                const emojis = ['✨', '🚀', '💡', '🤝', '🔍', '🛡️'];
                return `<span style="background: #EEF2FF; border: 1px solid #C7D2FE; color: #4338CA; font-weight: 600; font-size: 11px; padding: 4px 10px; border-radius: 16px;">${emojis[i % emojis.length]} ${h}</span>`;
              }).join('')}
            </div>
          </div>
        ` : ''}
      </div>
    `;
  },

  /**
   * Ponto de entrada para renderizar qualquer modelo pelo ID
   */
  render(modeloId, dadosCV) {
    if (!dadosCV) return '';
    const key = String(modeloId).trim();
    switch (key) {
      case '1':
      case 'classico':
        return this.renderClassico(dadosCV);
      case '2':
      case 'executivo':
        return this.renderExecutivo(dadosCV);
      case '3':
      case 'minimalista':
        return this.renderMinimalista(dadosCV);
      case '4':
      case 'sidebar':
        return this.renderSidebar(dadosCV);
      case '5':
      case 'tech':
        return this.renderTech(dadosCV);
      default:
        return this.renderClassico(dadosCV);
    }
  }
};

// Exportação global para uso via script tag ou modular
if (typeof window !== 'undefined') {
  window.CurriculoPreviews = CurriculoPreviews;
}
if (typeof module !== 'undefined' && module.exports) {
  module.exports = CurriculoPreviews;
}

