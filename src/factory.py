"""
Fábrica de Instanciação dos Geradores de Currículo (Factory Pattern).
"""

from typing import Dict, Optional, Type, Union
from src.models import Curriculo
from src.generators.base import AbstractCurriculoGenerator
from src.generators.classico import CurriculoClassicoGenerator
from src.generators.executivo import CurriculoExecutivoGenerator
from src.generators.minimalista import CurriculoMinimalistaGenerator
from src.generators.sidebar import CurriculoSidebarGenerator
from src.generators.tech import CurriculoTechGenerator
from src.generators.moderno import CurriculoModernoGenerator
from src.generators.criativo import CurriculoCriativoGenerator
from src.generators.operacoes import CurriculoOperacoesGenerator
from src.generators.timeline import CurriculoTimelineGenerator
from src.generators.compacto import CurriculoCompactoGenerator
from src.generators.tech_midnight import CurriculoTechMidnightGenerator, CurriculoPortfolioGenerator


class CurriculoGeneratorFactory:
    """Fábrica para mapear e instanciar os geradores de currículo."""

    _GENERATORS: Dict[str, Type[AbstractCurriculoGenerator]] = {
        "1": CurriculoClassicoGenerator,
        "classico": CurriculoClassicoGenerator,
        "modelo_01": CurriculoClassicoGenerator,
        "2": CurriculoExecutivoGenerator,
        "executivo": CurriculoExecutivoGenerator,
        "modelo_02": CurriculoExecutivoGenerator,
        "3": CurriculoMinimalistaGenerator,
        "minimalista": CurriculoMinimalistaGenerator,
        "modelo_03": CurriculoMinimalistaGenerator,
        "4": CurriculoSidebarGenerator,
        "sidebar": CurriculoSidebarGenerator,
        "modelo_04": CurriculoSidebarGenerator,
        "5": CurriculoTechGenerator,
        "tech": CurriculoTechGenerator,
        "modelo_05": CurriculoTechGenerator,
        "6": CurriculoModernoGenerator,
        "moderno": CurriculoModernoGenerator,
        "modelo_06": CurriculoModernoGenerator,
        "7": CurriculoTechMidnightGenerator,
        "tech_midnight": CurriculoTechMidnightGenerator,
        "midnight": CurriculoTechMidnightGenerator,
        "portfolio": CurriculoTechMidnightGenerator,
        "dev": CurriculoTechMidnightGenerator,
        "modelo_07": CurriculoTechMidnightGenerator,
        "8": CurriculoOperacoesGenerator,
        "operacoes": CurriculoOperacoesGenerator,
        "engenharia": CurriculoOperacoesGenerator,
        "modelo_08": CurriculoOperacoesGenerator,
        "9": CurriculoTimelineGenerator,
        "timeline": CurriculoTimelineGenerator,
        "modelo_09": CurriculoTimelineGenerator,
        "10": CurriculoCompactoGenerator,
        "compacto": CurriculoCompactoGenerator,
        "ats": CurriculoCompactoGenerator,
        "modelo_10": CurriculoCompactoGenerator,
    }

    _METADATA: Dict[str, Dict[str, str]] = {
        "1": {
            "slug": "classico",
            "nome": "Modelo 01 - Clássico Corporativo (Navy & Coral Red)",
            "arquivo": "CV_Modelo_01_Classico.docx",
        },
        "2": {
            "slug": "executivo",
            "nome": "Modelo 02 - Executivo Elegante (Deep Blue & Amber)",
            "arquivo": "CV_Modelo_02_Executivo.docx",
        },
        "3": {
            "slug": "minimalista",
            "nome": "Modelo 03 - Minimalista Clean (Charcoal & Forest Green)",
            "arquivo": "CV_Modelo_03_Minimalista.docx",
        },
        "4": {
            "slug": "sidebar",
            "nome": "Modelo 04 - Sidebar Duas Colunas (Dark Slate Sidebar)",
            "arquivo": "CV_Modelo_04_Sidebar.docx",
        },
        "5": {
            "slug": "tech",
            "nome": "Modelo 05 - Tech & Inovação (Índigo & Violeta)",
            "arquivo": "CV_Modelo_05_Tech.docx",
        },
        "6": {
            "slug": "moderno",
            "nome": "Modelo 06 - Moderno Esmeralda (Emerald & Slate)",
            "arquivo": "CV_Modelo_06_Moderno.docx",
        },
        "7": {
            "slug": "tech_midnight",
            "nome": "Modelo 07 - Tech Midnight (Midnight & Indigo)",
            "arquivo": "CV_Modelo_07_Tech_Midnight.docx",
        },
        "8": {
            "slug": "operacoes",
            "nome": "Modelo 08 - Engenharia & Operações (Graphite & High-Vis Orange)",
            "arquivo": "CV_Modelo_08_Operacoes.docx",
        },
        "9": {
            "slug": "timeline",
            "nome": "Modelo 09 - Linha do Tempo / Timeline (Teal & Ocean Blue)",
            "arquivo": "CV_Modelo_09_Timeline.docx",
        },
        "10": {
            "slug": "compacto",
            "nome": "Modelo 10 - Compacto ATS Friendly (Black & White Monocromático)",
            "arquivo": "CV_Modelo_10_Compacto.docx",
        },
    }

    @classmethod
    def normalizar_chave(cls, modelo_id: Union[str, int]) -> str:
        """Converte o ID para uma chave padronizada ('1' a '10')."""
        chave = str(modelo_id).strip().lower()
        if chave in cls._METADATA:
            return chave
        for num, meta in cls._METADATA.items():
            if (
                chave == meta["slug"]
                or chave == f"modelo_{num.zfill(2)}"
                or chave == f"modelo_{num}"
            ):
                return num
        if chave in ["dev", "midnight", "portfolio", "tech_midnight"]:
            return "7"
        if chave == "engenharia":
            return "8"
        if chave == "ats":
            return "10"
        raise ValueError(
            f"❌ Modelo '{modelo_id}' inválido. Escolha de 1 a 10 ou os nomes: classico, executivo, minimalista, sidebar, tech, moderno, tech_midnight, operacoes, timeline, compacto."
        )

    @classmethod
    def get_generator(
        cls, modelo_id: Union[str, int], curriculo: Curriculo
    ) -> AbstractCurriculoGenerator:
        """Instancia o gerador correspondente ao ID informado."""
        chave_normalizada = cls.normalizar_chave(modelo_id)
        generator_cls = cls._GENERATORS[chave_normalizada]
        return generator_cls(curriculo)

    @classmethod
    def get_metadata(cls, modelo_id: Union[str, int]) -> Dict[str, str]:
        """Retorna os metadados do modelo (nome, arquivo, slug)."""
        chave_normalizada = cls.normalizar_chave(modelo_id)
        return cls._METADATA[chave_normalizada]

    @classmethod
    def listar_modelos(cls) -> Dict[str, Dict[str, str]]:
        """Lista todos os modelos disponíveis com suas descrições."""
        return cls._METADATA
