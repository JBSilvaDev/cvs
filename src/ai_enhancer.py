from typing import Dict, Any, Optional

try:
    from google import genai
except ImportError:
    genai = None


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

        if tipo == "sobre_mim":
            prompt = (
                "Você é um especialista sênior em recrutamento e redação profissional de currículos. "
                "Aprimore e reescreva o texto do perfil profissional ('Sobre Mim') abaixo para torná-lo fluido, "
                "atrativo, profissional, destacando atitudes positivas, compromisso e responsabilidade. "
                "Mantenha a veracidade e adapte a linguagem para um tom corporativo de alto nível. "
                "Retorne APENAS o texto aprimorado final (1 ou 2 parágrafos curtos, 3 a 5 linhas no total), "
                "sem saudações, sem aspas, sem títulos ou notas adicionais.\n\n"
                f"Texto original:\n{texto_atual}"
            )
        elif tipo == "objetivo":
            cargo_interesse = ctx.get("cargo", "")
            prompt = (
                "Você é um especialista em RH e contratações. "
                "Aprimore e reescreva o 'Objetivo Profissional' abaixo para torná-lo claro, direto, confiante e alinhado "
                "ao mercado de trabalho atual, focando na contribuição que o candidato pode trazer à empresa. "
                f"Cargo ou área de interesse: {cargo_interesse if cargo_interesse else 'Não especificado'}.\n"
                "Retorne APENAS o texto do objetivo em um único parágrafo conciso (2 a 3 linhas), "
                "sem títulos, sem aspas, sem tópicos e sem comentários.\n\n"
                f"Texto original:\n{texto_atual}"
            )
        elif tipo == "resumo_experiencia":
            cargo = ctx.get("cargo", "")
            empresa = ctx.get("empresa", "")
            prompt = (
                "Você é um especialista em redação técnica de currículos. "
                f"Aprimore o resumo das responsabilidades para a experiência no cargo '{cargo}' na empresa '{empresa}'. "
                "Torne o texto conciso, formal e focado no escopo de atuação e impacto profissional. "
                "Retorne APENAS o texto do resumo aprimorado (1 ou 2 frases objetivas), sem títulos e sem aspas.\n\n"
                f"Texto original:\n{texto_atual}"
            )
        elif tipo == "atividades_experiencia":
            cargo = ctx.get("cargo", "")
            empresa = ctx.get("empresa", "")
            prompt = (
                "Você é um consultor especialista em currículos de alto impacto. "
                f"Aprimore e reescreva a lista de atividades e conquistas para o cargo '{cargo}' ({empresa}). "
                "Diretrizes: inicie cada item com verbos de ação fortes no particípio/infinitivo, destaque organização, qualidade e produtividade. "
                "Retorne APENAS as frases das atividades, uma por linha (sem marcadores de hífen, números, letras ou asteriscos, apenas uma frase por linha).\n\n"
                f"Atividades atuais:\n{texto_atual}"
            )
        elif tipo == "curso_descricao":
            curso = ctx.get("curso", "")
            instituicao = ctx.get("instituicao", "")
            prompt = (
                "Você é um especialista em capacitação e desenvolvimento profissional. "
                f"Aprimore a descrição dos aprendizados e competências desenvolvidas no curso '{curso}' ({instituicao}). "
                "Destaque a aplicação prática dos conhecimentos adquiridos. "
                "Retorne APENAS 1 ou 2 frases concisas com a descrição aprimorada, sem títulos, sem aspas e sem explicações.\n\n"
                f"Descrição atual:\n{texto_atual}"
            )
        elif tipo == "habilidades":
            cargo = ctx.get("cargo", "")
            prompt = (
                "Você é um especialista em triagem de currículos e sistemas ATS. "
                f"Com base na lista de habilidades a seguir e no perfil do candidato (área/cargo: {cargo if cargo else 'Geral'}), "
                "refine e complemente com as 3 a 5 habilidades técnicas e comportamentais mais valorizadas e profissionais. "
                "Retorne APENAS os nomes das habilidades separados por vírgula (ex: Trabalho em Equipe, Organização, Comunicação Assertiva, Atenção aos Detalhes), "
                "sem numeração, sem marcadores e sem comentários.\n\n"
                f"Habilidades atuais:\n{texto_atual}"
            )
        else:
            prompt = f"Aprimore profissionalmente o texto a seguir para uso em currículo:\n{texto_atual}"

        return cls._call_gemini_api(api_key, prompt)

