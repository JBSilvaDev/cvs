"""
Gerenciador / Orquestrador (Facade Pattern) para geração de currículos.
"""

import os
from typing import List, Union

from src.models import Curriculo, CurriculoLoadError
from src.factory import CurriculoGeneratorFactory


class CurriculoManager:
    """Gerenciador central responsável por orquestrar o carregamento dos dados e a geração dos arquivos."""

    def __init__(self, caminho_json: str, diretorio_saida: str):
        self.caminho_json = caminho_json
        self.diretorio_saida = diretorio_saida
        try:
            self.curriculo = Curriculo.from_json(caminho_json)
        except CurriculoLoadError as e:
            raise CurriculoLoadError(str(e)) from e

    def gerar_modelo(self, modelo_id: Union[str, int]) -> str:
        """Gera um modelo específico de currículo."""
        meta = CurriculoGeneratorFactory.get_metadata(modelo_id)
        caminho_saida = os.path.join(self.diretorio_saida, meta["arquivo"])

        generator = CurriculoGeneratorFactory.get_generator(modelo_id, self.curriculo)
        generator.generate(caminho_saida)
        return caminho_saida

    def gerar_todos(self) -> List[str]:
        """Gera todos os 5 modelos disponíveis."""
        print("\n🚀 Gerando todos os modelos de currículo via POO (Strategy & Factory)...\n")
        saidas = []
        for modelo_id in CurriculoGeneratorFactory.listar_modelos().keys():
            caminho = self.gerar_modelo(modelo_id)
            saidas.append(caminho)
        print("\n🎉 Todos os 5 modelos foram gerados com sucesso na pasta de saída!\n")
        return saidas

