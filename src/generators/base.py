"""
Classe Base Abstrata para os geradores de currículo (Template Method Pattern).
"""

from abc import ABC, abstractmethod
from docx import Document
from src.models import Curriculo


class AbstractCurriculoGenerator(ABC):
    """Classe base abstrata para renderização de currículos no Word (.docx)."""

    def __init__(self, curriculo: Curriculo):
        self.curriculo = curriculo
        self.doc = Document()

    def generate(self, output_path: str) -> None:
        """Executa o pipeline padrão de montagem do documento."""
        self._setup_page()
        self._build_header()
        if self.curriculo.sobre_mim:
            self._build_sobre_mim()
        if self.curriculo.objetivo:
            self._build_objetivo()
        if self.curriculo.experiencias or self.curriculo.sem_experiencia_texto:
            self._build_experiencias()
        if self.curriculo.educacao or self.curriculo.cursos_certificados:
            self._build_educacao_certificados()
        if self.curriculo.habilidades:
            self._build_habilidades()
        self._save(output_path)

    @abstractmethod
    def _setup_page(self) -> None:
        """Configura margens da página."""
        pass

    @abstractmethod
    def _build_header(self) -> None:
        """Renderiza o cabeçalho e contatos."""
        pass

    def _build_sobre_mim(self) -> None:
        """Renderiza a seção opcional Sobre Mim (pode ser sobrescrito)."""
        pass

    @abstractmethod
    def _build_objetivo(self) -> None:
        """Renderiza o objetivo profissional."""
        pass

    @abstractmethod
    def _build_experiencias(self) -> None:
        """Renderiza as experiências profissionais."""
        pass

    def _build_educacao_certificados(self) -> None:
        """Renderiza educação e certificados (chama _build_educacao e _build_cursos caso implementados separadamente)."""
        if hasattr(self, "_build_educacao") and self.curriculo.educacao:
            self._build_educacao()
        if hasattr(self, "_build_cursos") and self.curriculo.cursos_certificados:
            self._build_cursos()

    @abstractmethod
    def _build_habilidades(self) -> None:
        """Renderiza as habilidades e competências."""
        pass

    def _save(self, output_path: str) -> None:
        """Salva o documento gerado em disco."""
        self.doc.save(output_path)
        print(f"  ✅ [{self.__class__.__name__}] salvo em: {output_path}")

