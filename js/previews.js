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
          <div style="font-family: 'Segoe UI', sans-serif; font-size: 11px; font-weight: bold; color: #C05621; margin-bottom: 8px; letter-spacing: 1px;">${hab.length ? hab.slice(0, 2).join(' & ').toUpperCase() : 'PROFISSIONAL DE OPERAÇÕES & PRODUÇÃO'}</div>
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
          <div style="font-size: 11px; font-weight: 700; color: #059669; text-transform: uppercase; margin-bottom: 6px;">${hab.length ? hab.slice(0, 2).join(' & ').toUpperCase() : 'Auxiliar de Produção & Operações'}</div>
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
            <div style="font-size: 11px; font-weight: 700; color: #0284C7; text-transform: uppercase;">${hab.length ? hab.slice(0, 2).join(' & ').toUpperCase() : 'Operações Industriais & Produção'}</div>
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
          ${hab.length ? `
            <div style="font-size: 11px; font-weight: 600; color: #C7D2FE; margin: 4px 0 6px 0; letter-spacing: 0.5px;">
              ${hab.slice(0, 2).join(' &nbsp;•&nbsp; ')}
            </div>
          ` : ''}
          <div style="font-size: 11px; color: white; font-weight: 500; margin-top: 6px;">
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
   * MODELO 06: MODERNO ESMERALDA (Emerald & Slate)
   */
  renderModerno(dadosCV) {
    const c = dadosCV.candidato || {};
    const exp = (dadosCV.experiencias || []).slice(0, 3);
    const semExpTxt = dadosCV.sem_experiencia_texto || 'Em busca da primeira oportunidade profissional para aplicar conhecimentos, demonstrar dedicação e aprender novas funções com agilidade e responsabilidade.';
    const edu = dadosCV.educacao || [];
    const cert = dadosCV.cursos_certificados || [];
    const hab = dadosCV.habilidades || [];
    const obj = dadosCV.objetivo || '';
    const sobreMim = dadosCV.sobre_mim || '';

    return `
      <div style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; color: #334155; line-height: 1.5; font-size: 13px;">
        <div style="background-color: #064E3B; color: white; padding: 22px; text-align: center; border-radius: 6px; border-bottom: 4px solid #10B981; margin-bottom: 18px;">
          <h1 style="font-size: 24px; font-weight: bold; margin: 0 0 6px 0; letter-spacing: 0.5px;">${c.nome || ''}</h1>
          <p style="font-size: 11.5px; color: #D1FAE5; margin: 0;">
            ${[c.email, c.telefone, c.localidade, c.nacionalidade].filter(Boolean).join(' &nbsp;•&nbsp; ')}
          </p>
        </div>

        ${sobreMim ? `
          <div style="margin-bottom: 16px;">
            <h2 style="font-size: 13px; font-weight: bold; color: #047857; border-bottom: 2px solid #047857; padding-bottom: 4px; margin-bottom: 8px; text-transform: uppercase;">❖ Sobre Mim</h2>
            <div style="background: #F0FDF4; border-left: 3px solid #047857; padding: 8px 12px; font-size: 12px; color: #1E293B;">${sobreMim}</div>
          </div>
        ` : ''}

        ${obj ? `
          <div style="margin-bottom: 16px;">
            <h2 style="font-size: 13px; font-weight: bold; color: #047857; border-bottom: 2px solid #047857; padding-bottom: 4px; margin-bottom: 8px; text-transform: uppercase;">❖ Objetivo Profissional</h2>
            <div style="background: #F8FAFC; border-left: 3px solid #10B981; padding: 8px 12px; font-style: italic; font-size: 12px; color: #334155;">${obj}</div>
          </div>
        ` : ''}

        <div style="margin-bottom: 16px;">
          <h2 style="font-size: 13px; font-weight: bold; color: #047857; border-bottom: 2px solid #047857; padding-bottom: 4px; margin-bottom: 10px; text-transform: uppercase;">❖ Experiência Profissional</h2>
          ${exp.length ? exp.map(e => `
            <div style="margin-bottom: 12px;">
              <div style="display: flex; justify-content: space-between; align-items: baseline;">
                <span style="font-weight: bold; font-size: 13px; color: #1E293B;">${e.cargo}</span>
                <span style="font-weight: bold; font-size: 11px; color: #047857;">${e.periodo}</span>
              </div>
              <div style="font-size: 11.5px; color: #64748B; margin-bottom: 4px;">• ${e.empresa}</div>
              ${e.descricao ? `<p style="font-size: 12px; margin: 0 0 4px 0; color: #334155;">${e.descricao}</p>` : ''}
              ${(e.atividades || []).map(a => `<div style="font-size: 11.5px; color: #475569; margin-left: 12px;">▸ ${a}</div>`).join('')}
            </div>
          `).join('') : `
            <div style="background: #F8FAFC; padding: 10px 14px; border-left: 3px solid #047857; font-style: italic; font-size: 12px; color: #64748B;">
              ${semExpTxt}
            </div>
          `}
        </div>

        <div style="margin-bottom: 16px;">
          <h2 style="font-size: 13px; font-weight: bold; color: #047857; border-bottom: 2px solid #047857; padding-bottom: 4px; margin-bottom: 10px; text-transform: uppercase;">❖ Formação & Cursos</h2>
          ${edu.map(ed => `
            <div style="margin-bottom: 8px;">
              <div style="font-weight: bold; color: #1E293B; font-size: 12.5px;">${ed.curso} <span style="color: #047857; font-size: 11px;">(${ed.periodo})</span></div>
              <div style="font-size: 11.5px; color: #64748B;">${ed.instituicao}</div>
            </div>
          `).join('')}
          ${cert.map(cr => `
            <div style="margin-bottom: 8px;">
              <div style="font-weight: bold; color: #1E293B; font-size: 12.5px;">${cr.titulo} <span style="color: #047857; font-size: 11px;">[${cr.periodo}]</span></div>
              <div style="font-size: 11.5px; color: #64748B;">${cr.instituicao}</div>
              ${cr.descricao ? `<div style="font-size: 11px; color: #475569; margin-top: 2px;">${cr.descricao}</div>` : ''}
            </div>
          `).join('')}
        </div>

        ${hab.length ? `
          <div>
            <h2 style="font-size: 13px; font-weight: bold; color: #047857; border-bottom: 2px solid #047857; padding-bottom: 4px; margin-bottom: 10px; text-transform: uppercase;">❖ Principais Habilidades</h2>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 6px;">
              ${hab.map(h => `
                <div style="background: #F0FDF4; border: 1px solid #BBF7D0; padding: 6px 10px; border-radius: 4px; font-size: 11.5px; font-weight: 600; color: #065F46;">❖ ${h}</div>
              `).join('')}
            </div>
          </div>
        ` : ''}
      </div>
    `;
  },

  /**
   * MODELO 07: CRIATIVO CRIMSON (Bordeaux & Rose Gold)
   */
  renderCriativo(dadosCV) {
    const c = dadosCV.candidato || {};
    const exp = (dadosCV.experiencias || []).slice(0, 3);
    const semExpTxt = dadosCV.sem_experiencia_texto || 'Em busca da primeira oportunidade profissional para aplicar conhecimentos, demonstrar dedicação e aprender novas funções com agilidade e responsabilidade.';
    const edu = dadosCV.educacao || [];
    const cert = dadosCV.cursos_certificados || [];
    const hab = dadosCV.habilidades || [];
    const obj = dadosCV.objetivo || '';
    const sobreMim = dadosCV.sobre_mim || '';

    return `
      <div style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; color: #27272A; line-height: 1.5; font-size: 13px;">
        <div style="border-top: 5px solid #881337; padding-top: 14px; margin-bottom: 18px; border-bottom: 1px solid #E4E4E7; padding-bottom: 14px;">
          <h1 style="font-family: Georgia, serif; font-size: 26px; font-weight: bold; color: #881337; margin: 0 0 6px 0;">${c.nome || ''}</h1>
          <p style="font-size: 12px; color: #71717A; margin: 0;">
            ${[c.email, c.telefone, c.localidade, c.nacionalidade].filter(Boolean).join(' &nbsp;•&nbsp; ')}
          </p>
        </div>

        ${sobreMim ? `
          <div style="margin-bottom: 16px;">
            <h2 style="font-family: Georgia, serif; font-size: 13.5px; font-weight: bold; color: #881337; border-bottom: 2px solid #881337; padding-bottom: 4px; margin-bottom: 8px; text-transform: uppercase;">Perfil & Apresentação</h2>
            <div style="background: #FFF1F2; border-left: 3px solid #BE123C; padding: 8px 12px; font-size: 12px; color: #27272A;">${sobreMim}</div>
          </div>
        ` : ''}

        ${obj ? `
          <div style="margin-bottom: 16px;">
            <h2 style="font-family: Georgia, serif; font-size: 13.5px; font-weight: bold; color: #881337; border-bottom: 2px solid #881337; padding-bottom: 4px; margin-bottom: 8px; text-transform: uppercase;">Objetivo de Carreira</h2>
            <div style="font-style: italic; font-size: 12px; color: #881337; padding: 4px 0;">❝ ${obj} ❞</div>
          </div>
        ` : ''}

        <div style="margin-bottom: 16px;">
          <h2 style="font-family: Georgia, serif; font-size: 13.5px; font-weight: bold; color: #881337; border-bottom: 2px solid #881337; padding-bottom: 4px; margin-bottom: 10px; text-transform: uppercase;">Trajetória Profissional</h2>
          ${exp.length ? exp.map(e => `
            <div style="margin-bottom: 12px;">
              <div style="display: flex; justify-content: space-between; align-items: baseline;">
                <span style="font-family: Georgia, serif; font-weight: bold; font-size: 13.5px; color: #27272A;">${e.cargo}</span>
                <span style="font-weight: bold; font-size: 11px; color: #BE123C;">${e.periodo}</span>
              </div>
              <div style="font-size: 12px; font-weight: 600; color: #881337; margin-bottom: 4px;">${e.empresa}</div>
              ${e.descricao ? `<p style="font-size: 12px; margin: 0 0 4px 0; color: #3F3F46;">${e.descricao}</p>` : ''}
              ${(e.atividades || []).map(a => `<div style="font-size: 11.5px; color: #52525B; margin-left: 12px;">♦ ${a}</div>`).join('')}
            </div>
          `).join('') : `
            <div style="background: #FDF2F8; padding: 10px 14px; border-left: 3px solid #881337; font-style: italic; font-size: 12px; color: #71717A;">
              ${semExpTxt}
            </div>
          `}
        </div>

        <div style="margin-bottom: 16px;">
          <h2 style="font-family: Georgia, serif; font-size: 13.5px; font-weight: bold; color: #881337; border-bottom: 2px solid #881337; padding-bottom: 4px; margin-bottom: 10px; text-transform: uppercase;">Formação & Qualificações</h2>
          ${edu.map(ed => `
            <div style="margin-bottom: 8px;">
              <div style="font-family: Georgia, serif; font-weight: bold; color: #27272A; font-size: 12.5px;">${ed.curso} <span style="color: #BE123C; font-size: 11px;">• ${ed.periodo}</span></div>
              <div style="font-size: 11.5px; color: #71717A;">${ed.instituicao}</div>
            </div>
          `).join('')}
          ${cert.map(cr => `
            <div style="margin-bottom: 8px;">
              <div style="font-family: Georgia, serif; font-weight: bold; color: #27272A; font-size: 12.5px;">${cr.titulo} <span style="color: #BE123C; font-size: 11px;">[${cr.periodo}]</span></div>
              <div style="font-size: 11.5px; color: #71717A;">${cr.instituicao}</div>
            </div>
          `).join('')}
        </div>

        ${hab.length ? `
          <div>
            <h2 style="font-family: Georgia, serif; font-size: 13.5px; font-weight: bold; color: #881337; border-bottom: 2px solid #881337; padding-bottom: 4px; margin-bottom: 10px; text-transform: uppercase;">Habilidades & Competências</h2>
            <div style="background: #FAFAFA; border-left: 3px solid #881337; padding: 10px 14px; font-size: 12px; color: #27272A; font-weight: 500;">
              ${hab.join(' &nbsp; ♦ &nbsp; ')}
            </div>
          </div>
        ` : ''}
      </div>
    `;
  },

  /**
   * MODELO 08: ENGENHARIA & OPERAÇÕES (Graphite & High-Vis Orange)
   */
  renderOperacoes(dadosCV) {
    const c = dadosCV.candidato || {};
    const exp = (dadosCV.experiencias || []).slice(0, 3);
    const semExpTxt = dadosCV.sem_experiencia_texto || 'Em busca da primeira oportunidade profissional para aplicar conhecimentos, demonstrar dedicação e aprender novas funções com agilidade e responsabilidade.';
    const edu = dadosCV.educacao || [];
    const cert = dadosCV.cursos_certificados || [];
    const hab = dadosCV.habilidades || [];
    const obj = dadosCV.objetivo || '';
    const sobreMim = dadosCV.sobre_mim || '';

    return `
      <div style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; color: #1E293B; line-height: 1.5; font-size: 13px;">
        <div style="background-color: #0F172A; color: white; padding: 20px; border-left: 6px solid #EA580C; margin-bottom: 18px; border-radius: 4px;">
          <h1 style="font-size: 22px; font-weight: 800; margin: 0 0 4px 0; letter-spacing: 1px;">${(c.nome || '').toUpperCase()}</h1>
          <p style="font-size: 11.5px; color: #E2E8F0; margin: 0;">
            ${[c.email, c.telefone, c.localidade, c.nacionalidade].filter(Boolean).join(' &nbsp;|&nbsp; ')}
          </p>
        </div>

        ${sobreMim ? `
          <div style="margin-bottom: 16px;">
            <div style="font-size: 12px; font-weight: 800; color: #0F172A; border-bottom: 2px solid #EA580C; padding-bottom: 3px; margin-bottom: 8px;"><span style="color: #EA580C;">[01]</span> RESUMO OPERACIONAL & PERFIL</div>
            <div style="background: #F8FAFC; border-left: 3px solid #0F172A; padding: 8px 12px; font-size: 12px; color: #334155;">${sobreMim}</div>
          </div>
        ` : ''}

        ${obj ? `
          <div style="margin-bottom: 16px;">
            <div style="font-size: 12px; font-weight: 800; color: #0F172A; border-bottom: 2px solid #EA580C; padding-bottom: 3px; margin-bottom: 8px;"><span style="color: #EA580C;">[02]</span> OBJETIVO & ÁREA DE ATUAÇÃO</div>
            <div style="background: #FFF7ED; border-left: 3px solid #EA580C; padding: 8px 12px; font-size: 12px; color: #334155;">${obj}</div>
          </div>
        ` : ''}

        <div style="margin-bottom: 16px;">
          <div style="font-size: 12px; font-weight: 800; color: #0F172A; border-bottom: 2px solid #EA580C; padding-bottom: 3px; margin-bottom: 10px;"><span style="color: #EA580C;">[03]</span> HISTÓRICO OPERACIONAL & EXPERIÊNCIA</div>
          ${exp.length ? exp.map(e => `
            <div style="margin-bottom: 12px;">
              <div style="display: flex; justify-content: space-between; align-items: baseline;">
                <span style="font-weight: 800; font-size: 13px; color: #0F172A;">${e.cargo}</span>
                <span style="font-weight: 800; font-size: 11px; color: #EA580C;">[${e.periodo}]</span>
              </div>
              <div style="font-size: 11px; font-weight: 700; color: #64748B; margin-bottom: 4px;">UNIDADE / EMPRESA: ${(e.empresa || '').toUpperCase()}</div>
              ${e.descricao ? `<p style="font-size: 12px; margin: 0 0 4px 0; color: #334155;">${e.descricao}</p>` : ''}
              ${(e.atividades || []).map(a => `<div style="font-size: 11.5px; color: #475569; margin-left: 10px;">■ ${a}</div>`).join('')}
            </div>
          `).join('') : `
            <div style="background: #F8FAFC; padding: 10px 14px; border-left: 3px solid #EA580C; font-style: italic; font-size: 12px; color: #64748B;">
              ${semExpTxt}
            </div>
          `}
        </div>

        <div style="margin-bottom: 16px;">
          <div style="font-size: 12px; font-weight: 800; color: #0F172A; border-bottom: 2px solid #EA580C; padding-bottom: 3px; margin-bottom: 10px;"><span style="color: #EA580C;">[04]</span> FORMAÇÃO & TREINAMENTOS</div>
          ${edu.map(ed => `
            <div style="margin-bottom: 8px;">
              <div style="font-weight: 700; color: #0F172A; font-size: 12px;">${ed.curso} <span style="color: #EA580C; font-size: 11px;">// ${ed.periodo}</span></div>
              <div style="font-size: 11px; color: #64748B;">${ed.instituicao}</div>
            </div>
          `).join('')}
          ${cert.map(cr => `
            <div style="margin-bottom: 8px;">
              <div style="font-weight: 700; color: #0F172A; font-size: 12px;">${cr.titulo} <span style="color: #EA580C; font-size: 11px;">[${cr.periodo}]</span></div>
              <div style="font-size: 11px; color: #64748B;">${cr.instituicao}</div>
            </div>
          `).join('')}
        </div>

        ${hab.length ? `
          <div>
            <div style="font-size: 12px; font-weight: 800; color: #0F172A; border-bottom: 2px solid #EA580C; padding-bottom: 3px; margin-bottom: 10px;"><span style="color: #EA580C;">[05]</span> COMPETÊNCIAS OPERACIONAIS</div>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 6px;">
              ${hab.map(h => `
                <div style="background: #F8FAFC; border: 1px solid #CBD5E1; padding: 6px 10px; border-radius: 4px; font-size: 11px; font-weight: 700; color: #0F172A;">⚙️ ${h}</div>
              `).join('')}
            </div>
          </div>
        ` : ''}
      </div>
    `;
  },

  /**
   * MODELO 09: LINHA DO TEMPO / TIMELINE (Teal & Ocean Blue)
   */
  renderTimeline(dadosCV) {
    const c = dadosCV.candidato || {};
    const exp = (dadosCV.experiencias || []).slice(0, 3);
    const semExpTxt = dadosCV.sem_experiencia_texto || 'Em busca da primeira oportunidade profissional para aplicar conhecimentos, demonstrar dedicação e aprender novas funções com agilidade e responsabilidade.';
    const edu = dadosCV.educacao || [];
    const cert = dadosCV.cursos_certificados || [];
    const hab = dadosCV.habilidades || [];
    const obj = dadosCV.objetivo || '';
    const sobreMim = dadosCV.sobre_mim || '';

    return `
      <div style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; color: #0F172A; line-height: 1.5; font-size: 13px;">
        <div style="background-color: #083344; color: white; padding: 22px; text-align: center; border-radius: 6px; border-bottom: 4px solid #06B6D4; margin-bottom: 18px;">
          <h1 style="font-size: 24px; font-weight: bold; margin: 0 0 6px 0; letter-spacing: 0.5px;">${(c.nome || '').toUpperCase()}</h1>
          <p style="font-size: 11.5px; color: #CFFAFE; margin: 0;">
            ${[c.email, c.telefone, c.localidade, c.nacionalidade].filter(Boolean).join(' &nbsp;•&nbsp; ')}
          </p>
        </div>

        ${sobreMim ? `
          <div style="margin-bottom: 16px;">
            <h2 style="font-size: 13px; font-weight: bold; color: #0E7490; border-bottom: 2px solid #0E7490; padding-bottom: 4px; margin-bottom: 8px; text-transform: uppercase;">● Perfil Profissional</h2>
            <div style="background: #ECFEFF; border-left: 3px solid #0E7490; padding: 8px 12px; font-size: 12px; color: #0F172A;">${sobreMim}</div>
          </div>
        ` : ''}

        ${obj ? `
          <div style="margin-bottom: 16px;">
            <h2 style="font-size: 13px; font-weight: bold; color: #0E7490; border-bottom: 2px solid #0E7490; padding-bottom: 4px; margin-bottom: 8px; text-transform: uppercase;">● Objetivo de Carreira</h2>
            <div style="background: #F0F9FF; border-left: 3px solid #0284C7; padding: 8px 12px; font-style: italic; font-size: 12px; color: #0F172A;">${obj}</div>
          </div>
        ` : ''}

        <div style="margin-bottom: 16px;">
          <h2 style="font-size: 13px; font-weight: bold; color: #0E7490; border-bottom: 2px solid #0E7490; padding-bottom: 4px; margin-bottom: 10px; text-transform: uppercase;">● Linha do Tempo Profissional</h2>
          ${exp.length ? exp.map(e => `
            <div style="display: flex; gap: 14px; margin-bottom: 12px; border-left: 2px solid #06B6D4; padding-left: 12px; position: relative;">
              <div style="min-width: 95px; font-weight: bold; font-size: 11px; color: #0E7490; padding-top: 1px;">
                ┃ ${e.periodo}
              </div>
              <div style="flex: 1;">
                <div style="font-weight: bold; font-size: 13px; color: #0F172A;">${e.cargo}</div>
                <div style="font-size: 11.5px; color: #64748B; margin-bottom: 3px;">• ${e.empresa}</div>
                ${e.descricao ? `<p style="font-size: 11.5px; margin: 0 0 3px 0; color: #334155;">${e.descricao}</p>` : ''}
                ${(e.atividades || []).map(a => `<div style="font-size: 11px; color: #475569;">▸ ${a}</div>`).join('')}
              </div>
            </div>
          `).join('') : `
            <div style="background: #F8FAFC; padding: 10px 14px; border-left: 3px solid #0E7490; font-style: italic; font-size: 12px; color: #64748B;">
              ${semExpTxt}
            </div>
          `}
        </div>

        <div style="margin-bottom: 16px;">
          <h2 style="font-size: 13px; font-weight: bold; color: #0E7490; border-bottom: 2px solid #0E7490; padding-bottom: 4px; margin-bottom: 10px; text-transform: uppercase;">● Formação & Certificações</h2>
          ${edu.map(ed => `
            <div style="margin-bottom: 8px;">
              <div style="font-weight: bold; color: #0F172A; font-size: 12px;">${ed.curso} <span style="color: #0E7490; font-size: 11px;">(${ed.periodo})</span></div>
              <div style="font-size: 11.5px; color: #64748B;">${ed.instituicao}</div>
            </div>
          `).join('')}
          ${cert.map(cr => `
            <div style="margin-bottom: 8px;">
              <div style="font-weight: bold; color: #0F172A; font-size: 12px;">${cr.titulo} <span style="color: #0E7490; font-size: 11px;">[${cr.periodo}]</span></div>
              <div style="font-size: 11.5px; color: #64748B;">${cr.instituicao}</div>
            </div>
          `).join('')}
        </div>

        ${hab.length ? `
          <div>
            <h2 style="font-size: 13px; font-weight: bold; color: #0E7490; border-bottom: 2px solid #0E7490; padding-bottom: 4px; margin-bottom: 10px; text-transform: uppercase;">● Habilidades-Chave</h2>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 6px;">
              ${hab.map(h => `
                <div style="background: #ECFEFF; border: 1px solid #A5F3FC; padding: 5px 10px; border-radius: 4px; font-size: 11.5px; font-weight: 600; color: #0E7490;">● ${h}</div>
              `).join('')}
            </div>
          </div>
        ` : ''}
      </div>
    `;
  },

  /**
   * MODELO 10: COMPACTO ATS FRIENDLY (Black & White Monocromático)
   */
  renderCompacto(dadosCV) {
    const c = dadosCV.candidato || {};
    const exp = (dadosCV.experiencias || []).slice(0, 3);
    const semExpTxt = dadosCV.sem_experiencia_texto || 'Em busca da primeira oportunidade profissional para aplicar conhecimentos, demonstrar dedicação e aprender novas funções com agilidade e responsabilidade.';
    const edu = dadosCV.educacao || [];
    const cert = dadosCV.cursos_certificados || [];
    const hab = dadosCV.habilidades || [];
    const obj = dadosCV.objetivo || '';
    const sobreMim = dadosCV.sobre_mim || '';

    return `
      <div style="font-family: Arial, Helvetica, sans-serif; color: #18181B; line-height: 1.45; font-size: 12.5px;">
        <div style="text-align: left; border-bottom: 2px solid #18181B; padding-bottom: 8px; margin-bottom: 14px;">
          <h1 style="font-size: 22px; font-weight: bold; margin: 0 0 4px 0; letter-spacing: 0.5px;">${(c.nome || '').toUpperCase()}</h1>
          <p style="font-size: 11.5px; color: #3F3F46; margin: 0;">
            ${[c.email, c.telefone, c.localidade, c.nacionalidade].filter(Boolean).join(' | ')}
          </p>
        </div>

        ${sobreMim ? `
          <div style="margin-bottom: 14px;">
            <h2 style="font-size: 12px; font-weight: bold; color: #18181B; border-bottom: 1px solid #18181B; padding-bottom: 2px; margin-bottom: 6px; text-transform: uppercase;">Resumo Profissional</h2>
            <p style="font-size: 12px; color: #3F3F46; margin: 0;">${sobreMim}</p>
          </div>
        ` : ''}

        ${obj ? `
          <div style="margin-bottom: 14px;">
            <h2 style="font-size: 12px; font-weight: bold; color: #18181B; border-bottom: 1px solid #18181B; padding-bottom: 2px; margin-bottom: 6px; text-transform: uppercase;">Objetivo</h2>
            <p style="font-size: 12px; color: #3F3F46; margin: 0;">${obj}</p>
          </div>
        ` : ''}

        <div style="margin-bottom: 14px;">
          <h2 style="font-size: 12px; font-weight: bold; color: #18181B; border-bottom: 1px solid #18181B; padding-bottom: 2px; margin-bottom: 8px; text-transform: uppercase;">Experiência Profissional</h2>
          ${exp.length ? exp.map(e => `
            <div style="margin-bottom: 10px;">
              <div style="display: flex; justify-content: space-between; align-items: baseline;">
                <span style="font-weight: bold; font-size: 12.5px; color: #18181B;">${e.cargo}</span>
                <span style="font-weight: bold; font-size: 11px; color: #3F3F46;">${e.periodo}</span>
              </div>
              <div style="font-size: 11.5px; font-weight: bold; color: #52525B; margin-bottom: 3px;">${e.empresa}</div>
              ${e.descricao ? `<p style="font-size: 11.5px; margin: 0 0 3px 0; color: #3F3F46;">${e.descricao}</p>` : ''}
              ${(e.atividades || []).map(a => `<div style="font-size: 11px; color: #3F3F46; margin-left: 12px;">- ${a}</div>`).join('')}
            </div>
          `).join('') : `
            <div style="font-style: italic; font-size: 11.5px; color: #71717A;">
              ${semExpTxt}
            </div>
          `}
        </div>

        <div style="margin-bottom: 14px;">
          <h2 style="font-size: 12px; font-weight: bold; color: #18181B; border-bottom: 1px solid #18181B; padding-bottom: 2px; margin-bottom: 8px; text-transform: uppercase;">Formação Acadêmica & Cursos</h2>
          ${edu.map(ed => `
            <div style="margin-bottom: 6px;">
              <div style="font-weight: bold; color: #18181B; font-size: 12px;">${ed.curso} <span style="font-weight: normal; color: #52525B;">| ${ed.periodo}</span></div>
              <div style="font-size: 11px; color: #71717A;">${ed.instituicao}</div>
            </div>
          `).join('')}
          ${cert.map(cr => `
            <div style="margin-bottom: 6px;">
              <div style="font-weight: bold; color: #18181B; font-size: 12px;">${cr.titulo} <span style="font-weight: normal; color: #52525B;">| ${cr.periodo}</span></div>
              <div style="font-size: 11px; color: #71717A;">${cr.instituicao}</div>
            </div>
          `).join('')}
        </div>

        ${hab.length ? `
          <div>
            <h2 style="font-size: 12px; font-weight: bold; color: #18181B; border-bottom: 1px solid #18181B; padding-bottom: 2px; margin-bottom: 6px; text-transform: uppercase;">Habilidades & Conhecimentos</h2>
            <div style="font-size: 11.5px; color: #3F3F46;">
              ${hab.join(' • ')}
            </div>
          </div>
        ` : ''}
      </div>
    `;
  },

  /**
   * MODELO 07: TECH MIDNIGHT (Midnight & Indigo)
   * Header escuro marcante (#1A1A2E), barra lateral de apoio clara (#F4F4F5),
   * habilidades no cabeçalho e QR Code de contato rápido (#6366F1).
   */
  renderTechMidnight(dadosCV) {
    const c = dadosCV.candidato || {};
    const exp = (dadosCV.experiencias || []).slice(0, 3);
    const semExpTxt = dadosCV.sem_experiencia_texto || 'Em busca da primeira oportunidade profissional para aplicar conhecimentos, demonstrar dedicação e aprender novas funções com agilidade e responsabilidade.';
    const edu = dadosCV.educacao || [];
    const cert = dadosCV.cursos_certificados || [];
    const hab = dadosCV.habilidades || [];
    const topSkills = hab.slice(0, 3);
    const obj = dadosCV.objetivo || '';
    const sobreMim = dadosCV.sobre_mim || '';
    const qrData = c.telefone ? `https://wa.me/55${c.telefone.replace(/\D/g, '')}` : (c.email ? `mailto:${c.email}` : 'https://github.com/JBSilvaDev');

    return `
      <div style="font-family: Arial, sans-serif; color: #1E293B; line-height: 1.4; font-size: 11.5px; box-sizing: border-box;">
        <!-- Header Moderno Escuro -->
        <div style="background: #1A1A2E; color: #FFFFFF; padding: 16px 20px; text-align: center; border-radius: 6px; margin-bottom: 14px;">
          <h1 style="margin: 0; font-size: 22px; font-weight: bold; text-transform: uppercase; letter-spacing: 1.5px;">${c.nome || ''}</h1>
          ${topSkills.length ? `
            <div style="font-size: 11px; font-weight: 600; color: #C7D2FE; margin: 5px 0 7px 0; letter-spacing: 0.5px;">
              ${topSkills.join(' &nbsp;•&nbsp; ')}
            </div>
          ` : ''}
          <div style="font-size: 10px; color: #E2E8F0; letter-spacing: 0.5px;">
            ${[c.email, c.telefone, c.localidade, c.nacionalidade].filter(Boolean).join(' &nbsp;|&nbsp; ')}
          </div>
        </div>

        <!-- Grade de 2 Colunas -->
        <div style="display: flex; gap: 14px;">
          <!-- Coluna Principal (Esquerda - 63%) -->
          <div style="flex: 1.7; min-width: 0;">
            <!-- Sobre Mim -->
            ${sobreMim ? `
              <div style="margin-bottom: 12px;">
                <h3 style="border-bottom: 2px solid #6366F1; padding-bottom: 3px; margin: 0 0 6px 0; font-size: 11.5px; color: #1A1A2E; text-transform: uppercase; font-weight: bold; letter-spacing: 0.8px;">👤 Sobre Mim</h3>
                <p style="margin: 0; font-size: 10.5px; line-height: 1.35; text-align: justify; color: #334155;">${sobreMim}</p>
              </div>
            ` : ''}

            <!-- Objetivo Profissional -->
            ${obj ? `
              <div style="margin-bottom: 12px;">
                <h3 style="border-bottom: 2px solid #6366F1; padding-bottom: 3px; margin: 0 0 6px 0; font-size: 11.5px; color: #1A1A2E; text-transform: uppercase; font-weight: bold; letter-spacing: 0.8px;">🎯 Objetivo Profissional</h3>
                <p style="margin: 0; font-size: 10.5px; line-height: 1.35; text-align: justify; color: #334155;">${obj}</p>
              </div>
            ` : ''}

            <div style="margin-bottom: 14px;">
              <h3 style="border-bottom: 2px solid #6366F1; padding-bottom: 4px; margin-bottom: 8px; font-size: 12px; color: #1A1A2E; text-transform: uppercase; font-weight: bold; letter-spacing: 0.8px;">Experiência Profissional</h3>
              ${exp.length ? exp.map(e => `
                <div style="margin-bottom: 10px;">
                  <div style="display: flex; justify-content: space-between; align-items: baseline;">
                    <h4 style="margin: 0 0 2px 0; font-size: 12px; font-weight: bold; color: #0F172A;">${e.cargo}</h4>
                    <span style="font-size: 10px; color: #64748B; font-style: italic;">${e.periodo}</span>
                  </div>
                  <div style="font-size: 11px; color: #6366F1; font-weight: 600; margin-bottom: 3px;">${e.empresa}</div>
                  ${e.descricao ? `<p style="margin: 0 0 3px 0; font-size: 10.5px; line-height: 1.35; text-align: justify; color: #334155;">${e.descricao}</p>` : ''}
                  ${(e.atividades || []).map(a => `
                    <div style="font-size: 10.5px; color: #334155; margin-left: 10px; line-height: 1.35;">▸ ${a}</div>
                  `).join('')}
                </div>
              `).join('') : `
                <div style="background: #F8FAFC; padding: 8px 12px; border-left: 3px solid #6366F1; font-style: italic; font-size: 11px; color: #64748B;">
                  ${semExpTxt}
                </div>
              `}
            </div>
          </div>

          <!-- Coluna Lateral (Direita - 37%) -->
          <div style="flex: 1; background: #F4F4F5; padding: 12px; border-radius: 6px; min-width: 0; display: flex; flex-direction: column; justify-content: space-between;">
            <div>
              ${edu.length ? `
                <div style="margin-bottom: 12px;">
                  <h3 style="border-bottom: 2px solid #6366F1; padding-bottom: 3px; margin-bottom: 8px; font-size: 11.5px; color: #1A1A2E; text-transform: uppercase; font-weight: bold; letter-spacing: 0.8px;">Educação</h3>
                  ${edu.map(ed => `
                    <div style="margin-bottom: 8px;">
                      <div style="font-size: 11px; font-weight: bold; color: #0F172A;">${ed.instituicao}</div>
                      <div style="font-size: 9.5px; color: #64748B; font-style: italic;">${ed.periodo}</div>
                      <div style="font-size: 10.5px; color: #334155;">${ed.curso}</div>
                    </div>
                  `).join('')}
                </div>
              ` : ''}

              ${cert.length ? `
                <div style="margin-bottom: 12px;">
                  <h3 style="border-bottom: 2px solid #6366F1; padding-bottom: 3px; margin-bottom: 8px; font-size: 11.5px; color: #1A1A2E; text-transform: uppercase; font-weight: bold; letter-spacing: 0.8px;">Certificações</h3>
                  ${cert.map(ct => `
                    <div style="margin-bottom: 6px;">
                      <div style="font-size: 10.5px; font-weight: bold; color: #0F172A;">${ct.titulo}</div>
                      <div style="font-size: 9.5px; color: #64748B;">${ct.instituicao}${ct.periodo ? ` (${ct.periodo})` : ''}</div>
                      ${ct.descricao ? `<div style="font-size: 9.5px; color: #475569;">${ct.descricao}</div>` : ''}
                    </div>
                  `).join('')}
                </div>
              ` : ''}

              ${hab.length ? `
                <div style="margin-bottom: 8px;">
                  <h3 style="border-bottom: 2px solid #6366F1; padding-bottom: 3px; margin-bottom: 8px; font-size: 11.5px; color: #1A1A2E; text-transform: uppercase; font-weight: bold; letter-spacing: 0.8px;">Habilidades</h3>
                  <div style="display: flex; flex-wrap: wrap; gap: 4px;">
                    ${hab.map(h => `
                      <span style="display: inline-block; background: #6366F1; color: #FFFFFF; padding: 2.5px 6px; border-radius: 4px; font-size: 9.5px; font-weight: bold; letter-spacing: 0.3px;">${h}</span>
                    `).join('')}
                  </div>
                </div>
              ` : ''}
            </div>

            <!-- QR Code de Contato Rápido -->
            <div style="margin-top: 12px; padding-top: 10px; border-top: 1px dashed #CBD5E1; text-align: center;">
              <div style="font-size: 9px; font-weight: bold; color: #64748B; text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 5px;">📱 Contato / QR Code</div>
              <div style="display: inline-block; background: #FFFFFF; padding: 4px; border: 1px solid #E2E8F0; border-radius: 6px; box-shadow: 0 1px 2px rgba(0,0,0,0.05);">
                <img src="https://api.qrserver.com/v1/create-qr-code/?size=80x80&data=${encodeURIComponent(qrData)}" alt="QR Code Contato" style="width: 68px; height: 68px; display: block;" />
              </div>
              <div style="font-size: 8px; color: #94A3B8; margin-top: 3px;">Aponte para contato</div>
            </div>
          </div>
        </div>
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
      case '6':
      case 'moderno':
        return this.renderModerno(dadosCV);
      case '7':
      case 'tech_midnight':
      case 'midnight':
      case 'portfolio':
      case 'dev':
      case 'criativo':
        return this.renderTechMidnight(dadosCV);
      case '8':
      case 'operacoes':
      case 'engenharia':
        return this.renderOperacoes(dadosCV);
      case '9':
      case 'timeline':
        return this.renderTimeline(dadosCV);
      case '10':
      case 'compacto':
      case 'ats':
        return this.renderCompacto(dadosCV);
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


