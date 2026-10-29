from typing import Dict, Any, List, Optional

try:
    from google import genai
    from google.genai import types as genai_types
except ImportError:
    genai = None
    genai_types = None


class AIEnhancer:
    """Orquestrador de aprimoramento textual de currículos com o SDK google-genai."""

    MODELS = [
        "gemini-3.6-flash",
        "gemini-3.5-flash-lite",
        "gemini-3.1-flash-lite",
        "gemini-3.1-pro-preview",
        "gemini-3-flash-preview"
    ]

    @classmethod
    def _call_gemini_api(cls, api_key: str, prompt: str, model_name: Optional[str] = None) -> str:
        """Executa a chamada usando a biblioteca oficial google.genai."""
        if genai is None:
            raise RuntimeError(
                "A biblioteca 'google-genai' não está instalada no ambiente Python. "
                "Execute: pip install google-genai"
            )

        if not api_key or not api_key.strip():
            raise ValueError("Chave de API do Gemini não informada.")

        key = api_key.strip()
        models_to_try = [model_name] if model_name else cls.MODELS
        last_error = None

        client = genai.Client(api_key=key)

        for model in models_to_try:
            try:
                response = client.models.generate_content(
                    model=model,
                    contents=prompt
                )
                if response and response.text:
                    return response.text.strip()
            except Exception as e:
                last_error = e
                continue

        if last_error:
            raise RuntimeError(f"Erro ao comunicar com o Google GenAI: {str(last_error)}")
        raise RuntimeError("Não foi possível obter resposta dos modelos Gemini 3.x.")

    @classmethod
    def _call_gemini_api_list(cls, api_key: str, prompt: str, model_name: Optional[str] = None) -> List[str]:
        """
        Executa chamada ao Gemini solicitando resposta estruturada como lista de strings.
        Usa response_schema quando disponível; caso contrário, faz fallback para parse de texto.
        """
        if genai is None:
            raise RuntimeError(
                "A biblioteca 'google-genai' não está instalada no ambiente Python. "
                "Execute: pip install google-genai"
            )

        if not api_key or not api_key.strip():
            raise ValueError("Chave de API do Gemini não informada.")

        key = api_key.strip()
        models_to_try = [model_name] if model_name else cls.MODELS
        last_error = None

        client = genai.Client(api_key=key)

        for model in models_to_try:
            try:
                # Tenta structured output com response_schema
                if genai_types is not None:
                    config = genai_types.GenerateContentConfig(
                        response_mime_type="application/json",
                        response_schema=list[str],
                    )
                    response = client.models.generate_content(
                        model=model,
                        contents=prompt,
                        config=config,
                    )
                else:
                    response = client.models.generate_content(
                        model=model,
                        contents=prompt,
                    )

                if response and response.text:
                    raw = response.text.strip()
                    # Tenta parsear como JSON se vier nesse formato
                    try:
                        import json as _json
                        parsed = _json.loads(raw)
                        if isinstance(parsed, list):
                            return [str(item).strip() for item in parsed if str(item).strip()]
                    except Exception:
                        pass
                    # Fallback: split linha a linha
                    items = [
                        line.strip().lstrip("-•▸▪*").strip()
                        for line in raw.splitlines()
                        if line.strip()
                    ]
                    return [item for item in items if item]
            except Exception as e:
                last_error = e
                continue

        if last_error:
            raise RuntimeError(f"Erro ao comunicar com o Google GenAI: {str(last_error)}")
        raise RuntimeError("Não foi possível obter resposta dos modelos Gemini 3.x.")

    @classmethod
    def test_api_key(cls, api_key: str) -> bool:
        """Testa se a API Key informada é válida."""
        try:
            res = cls._call_gemini_api(api_key, "Responda apenas a palavra: OK")
            return bool(res and len(res.strip()) > 0)
        except Exception:
            return False

    @classmethod
    def enhance(cls, api_key: str, tipo: str, texto_atual: str, contexto: Optional[Dict[str, Any]] = None) -> str:
        """
        Aprimora o texto de acordo com a seção do currículo.
        
        Tipos suportados:
        - 'sobre_mim'
        - 'objetivo'
        - 'resumo_experiencia'
        - 'atividades_experiencia'
        - 'curso_descricao'
        - 'habilidades'
        """
        ctx = contexto or {}
        tipo = (tipo or "").strip().lower()

        system_instruction = (
            "Você é um especialista sênior em recrutamento, RH corporativo e otimização de currículos para sistemas ATS e recrutadores humanos.\n"
            "REGRA FUNDAMENTAL: O candidato redigiu o texto com base nas suas experiências, atividades e intenções REAIS. "
            "Você DEVE ler com atenção o que ele escreveu, entender as tarefas, o cargo, a empresa e o objetivo, e MELHORAR o texto preservando a essência e os fatos informados. "
            "NÃO descarte o que o usuário escreveu e NÃO invente uma história ou experiência fictícia aleatória do zero. "
            "Sua missão é aperfeiçoar o vocabulário, aplicar verbos de ação fortes, eliminar repetições, corrigir pontuação/gramática e estruturar o texto para um padrão executivo de alto impacto.\n"
            "Retorne APENAS o texto aprimorado final, sem introduções, sem aspas, sem títulos ou notas adicionais."
        )

        texto_limpo = (texto_atual or "").strip()
        cargo = ctx.get("cargo", "")
        empresa = ctx.get("empresa", "")
        objetivo = ctx.get("objetivo", "")
        instituicao = ctx.get("instituicao", "")
        curso = ctx.get("curso", "")

        if tipo == "sobre_mim":
            if texto_limpo:
                prompt = (
                    f"{system_instruction}\n\n"
                    f"Aprimore o texto 'Sobre Mim' redigido pelo candidato, interpretando o que ele escreveu sobre sua trajetória e postura:\n\n"
                    f"TEXTO DIGITADO PELO CANDIDATO:\n\"{texto_limpo}\"\n\n"
                    f"CONTEXTO DO CANDIDATO:\n"
                    f"- Objetivo: {objetivo or 'Não informado'}\n"
                    f"- Cargo/Área: {cargo or 'Não informado'}\n\n"
                    f"INSTRUÇÕES:\n"
                    f"1. Mantenha os diferenciais, experiências e características reais descritos pelo candidato.\n"
                    f"2. Reescreva em 1 ou 2 parágrafos concisos e fluidos (3 a 5 linhas), com tom profissional, confiante e colaborativo."
                )
            else:
                prompt = (
                    f"{system_instruction}\n\n"
                    f"Crie um resumo profissional 'Sobre Mim' atrativo (1 a 2 parágrafos curtos) para o perfil:\n"
                    f"- Objetivo: {objetivo or 'Geral'}\n- Cargo: {cargo or 'Geral'}"
                )
        elif tipo == "objetivo":
            if texto_limpo:
                prompt = (
                    f"{system_instruction}\n\n"
                    f"Aprimore o 'Objetivo Profissional' redigido pelo candidato:\n\n"
                    f"TEXTO DIGITADO PELO CANDIDATO:\n\"{texto_limpo}\"\n\n"
                    f"CONTEXTO:\n- Cargo pretendido / Área: {cargo or 'Geral'}\n\n"
                    f"INSTRUÇÕES:\n"
                    f"1. Mantenha o cargo/área que o candidato especificou.\n"
                    f"2. Reescreva em 1 parágrafo conciso (2 a 3 frases) com foco na contribuição para a empresa."
                )
            else:
                prompt = (
                    f"{system_instruction}\n\n"
                    f"Elabore um Objetivo Profissional direto e atrativo (1 parágrafo conciso, 2 a 3 frases) focado no cargo: {cargo or 'área de atuação'}."
                )
        elif tipo == "resumo_experiencia":
            if texto_limpo:
                prompt = (
                    f"{system_instruction}\n\n"
                    f"Aprimore a síntese/resumo das responsabilidades da experiência profissional:\n\n"
                    f"CARGO: {cargo or 'Profissional'}\n"
                    f"EMPRESA: {empresa or 'Empresa'}\n"
                    f"TEXTO DIGITADO PELO CANDIDATO:\n\"{texto_limpo}\"\n\n"
                    f"INSTRUÇÕES:\n"
                    f"1. Analise exatamente o que o candidato escreveu que fazia nesta empresa.\n"
                    f"2. Reescreva em 1 frase formal, técnica e concisa destacando o escopo e relevância da atuação, sem desvirtuar o que ele informou."
                )
            else:
                prompt = (
                    f"{system_instruction}\n\n"
                    f"Gere 1 frase formal e objetiva que sintetize as principais responsabilidades para a função de '{cargo}' na empresa '{empresa}'."
                )
        elif tipo == "atividades_experiencia":
            resumo_func = ctx.get("descricao", "")
            if texto_limpo:
                prompt = (
                    f"{system_instruction}\n\n"
                    f"Aprimore a lista de atividades e conquistas profissionais para a seguinte experiência:\n\n"
                    f"CARGO: {cargo or 'Função'}\n"
                    f"EMPRESA: {empresa or 'Empresa'}\n"
                    f"RESUMO DA FUNÇÃO: {resumo_func or 'Atuação no setor'}\n\n"
                    f"ATIVIDADES DIGITADAS PELO CANDIDATO:\n{texto_limpo}\n\n"
                    f"INSTRUÇÕES OBRIGATÓRIAS:\n"
                    f"1. Leia atentamente CADA atividade que o usuário digitou.\n"
                    f"2. Transforme e reescreva CADA item em um tópico de alto impacto, PRESERVANDO o que ele realmente executava.\n"
                    f"3. Inicie cada item com verbos de ação fortes no infinitivo ou pretérito.\n"
                    f"4. Retorne APENAS as frases aprimoradas como uma lista JSON de strings."
                )
            else:
                prompt = (
                    f"{system_instruction}\n\n"
                    f"Gere de 3 a 5 principais atividades e conquistas para a função de '{cargo}' na empresa '{empresa}'. "
                    f"Retorne como uma lista JSON de strings."
                )
            itens = cls._call_gemini_api_list(api_key, prompt)
            return "\n".join(itens)
        elif tipo == "curso_descricao":
            if texto_limpo:
                prompt = (
                    f"{system_instruction}\n\n"
                    f"Aprimore a descrição das competências e aprendizados do curso:\n\n"
                    f"CURSO: {curso or 'Curso'}\n"
                    f"INSTITUIÇÃO: {instituicao or 'Instituição'}\n"
                    f"TEXTO DIGITADO PELO CANDIDATO:\n\"{texto_limpo}\"\n\n"
                    f"INSTRUÇÕES:\n"
                    f"1. Entenda os tópicos que o candidato relatou ter aprendido.\n"
                    f"2. Reescreva em 1 ou 2 frases profissionais enfatizando a aplicação prática no trabalho."
                )
            else:
                prompt = (
                    f"{system_instruction}\n\n"
                    f"Descreva em 1 ou 2 frases profissionais as principais competências desenvolvidas no curso '{curso}' ({instituicao})."
                )
        elif tipo == "habilidades":
            if texto_limpo:
                prompt = (
                    f"{system_instruction}\n\n"
                    f"Aprimore e padronize a lista de competências do candidato:\n\n"
                    f"HABILIDADES DIGITADAS: \"{texto_limpo}\"\n"
                    f"PERFIL: {cargo or objetivo or 'Geral'}\n\n"
                    f"INSTRUÇÕES:\n"
                    f"1. Mantenha as habilidades informadas, padronizando nomenclaturas para termos técnicos e comportamentais valorizados.\n"
                    f"2. Retorne APENAS os nomes das habilidades como uma lista JSON de strings."
                )
            else:
                prompt = (
                    f"{system_instruction}\n\n"
                    f"Sugira de 4 a 6 habilidades técnicas e comportamentais para o perfil de {cargo or 'profissional qualificado'}. "
                    f"Retorne como uma lista JSON de strings."
                )
            itens = cls._call_gemini_api_list(api_key, prompt)
            return ", ".join(itens)
        else:
            prompt = f"{system_instruction}\n\nAprimore o texto a seguir para currículo:\n{texto_limpo}"

        return cls._call_gemini_api(api_key, prompt)
