"""
Módulo de geradores de currículo por estratégia de design.
"""

from src.generators.base import AbstractCurriculoGenerator
from src.generators.classico import CurriculoClassicoGenerator
from src.generators.executivo import CurriculoExecutivoGenerator
from src.generators.minimalista import CurriculoMinimalistaGenerator
from src.generators.sidebar import CurriculoSidebarGenerator
from src.generators.tech import CurriculoTechGenerator

__all__ = [
    "AbstractCurriculoGenerator",
    "CurriculoClassicoGenerator",
    "CurriculoExecutivoGenerator",
    "CurriculoMinimalistaGenerator",
    "CurriculoSidebarGenerator",
    "CurriculoTechGenerator",
]

