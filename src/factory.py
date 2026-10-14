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
    }

    @classmethod
    def normalizar_chave(cls, modelo_id: Union[str, int]) -> str:
        """Converte o ID para uma chave padronizada ('1' a '5')."""
        chave = str(modelo_id).strip().lower()
        if chave in cls._METADATA:
            return chave
        for num, meta in cls._METADATA.items():
            if chave == meta["slug"] or chave == f"modelo_{num.zfill(2)}":
                return num
        raise ValueError(
            f"❌ Modelo '{modelo_id}' inválido. Escolha de 1 a 5 ou os nomes: classico, executivo, minimalista, sidebar, tech."
        )

    @classmethod
    def get_generator(cls, modelo_id: Union[str, int], curriculo: Curriculo) -> AbstractCurriculoGenerator:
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

