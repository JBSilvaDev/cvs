"""
Módulo de geradores de currículo por estratégia de design.
"""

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

__all__ = [
    "AbstractCurriculoGenerator",
    "CurriculoClassicoGenerator",
    "CurriculoExecutivoGenerator",
    "CurriculoMinimalistaGenerator",
    "CurriculoSidebarGenerator",
    "CurriculoTechGenerator",
    "CurriculoModernoGenerator",
    "CurriculoCriativoGenerator",
    "CurriculoOperacoesGenerator",
    "CurriculoTimelineGenerator",
    "CurriculoCompactoGenerator",
    "CurriculoTechMidnightGenerator",
    "CurriculoPortfolioGenerator",
]
