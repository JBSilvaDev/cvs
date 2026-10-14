"""
Pacote src para geração modular e orientada a objetos de currículos em formato Word (.docx).
"""

from src.models import Candidato, Experiencia, Educacao, CursoCertificado, Curriculo
from src.helpers import DocxStyleHelper
from src.generators.base import AbstractCurriculoGenerator
from src.factory import CurriculoGeneratorFactory
from src.manager import CurriculoManager
from src.ai_enhancer import AIEnhancer

__all__ = [
    "Candidato",
    "Experiencia",
    "Educacao",
    "CursoCertificado",
    "Curriculo",
    "DocxStyleHelper",
    "AbstractCurriculoGenerator",
    "CurriculoGeneratorFactory",
    "CurriculoManager",
    "AIEnhancer",
]

