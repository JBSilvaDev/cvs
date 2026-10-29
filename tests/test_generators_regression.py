"""
Teste automatizado de regressão para validação das classes geradoras de currículo (.docx).
Garante que nenhuma classe concreta viole a interface abstrata AbstractCurriculoGenerator.
"""

import unittest
from unittest.mock import MagicMock
from src.models import Curriculo, Candidato, Experiencia, Educacao, CursoCertificado
from src.factory import CurriculoGeneratorFactory
from src.generators.base import AbstractCurriculoGenerator


class TestGeneratorsRegression(unittest.TestCase):
    """Suíte de regressão para validar instanciação e métodos dos geradores de currículo."""

    def setUp(self):
        """Prepara instâncias de dados para os testes."""
        self.curriculo_completo = Curriculo(
            candidato=Candidato(
                nome="Candidato Teste",
                email="teste@email.com",
                telefone="(11) 99999-9999",
                localidade="São Paulo - SP",
                nacionalidade="Brasileiro",
            ),
            sobre_mim="Resumo profissional de teste para validação de regressão.",
            objetivo="Objetivo profissional de teste.",
            experiencias=[
                Experiencia(
                    cargo="Desenvolvedor",
                    empresa="Empresa X",
                    periodo="2022 - 2024",
                    descricao="Atuação em desenvolvimento.",
                    atividades=["Atividade 1", "Atividade 2"],
                )
            ],
            educacao=[
                Educacao(
                    curso="Ciência da Computação",
                    instituicao="Universidade Y",
                    periodo="2018 - 2022",
                )
            ],
            cursos_certificados=[
                CursoCertificado(
                    titulo="Certificação Python",
                    instituicao="Instituto Z",
                    periodo="2023",
                    descricao="Especialização.",
                )
            ],
            habilidades=["Python", "SQL", "Git"],
        )
        self.curriculo_vazio = Curriculo()

    def test_todos_os_modelos_podem_ser_instanciados_sem_typeerror(self):
        """
        Cenário de regressão:
        Garante que nenhum modelo (1 a 10) lance TypeError por falta de implementação
        de métodos abstratos como '_build_educacao_certificados'.
        """
        modelos = CurriculoGeneratorFactory.listar_modelos()
        self.assertEqual(len(modelos), 10, "A factory deve listar exatamente 10 modelos.")

        for modelo_id, meta in modelos.items():
            with self.subTest(modelo_id=modelo_id, nome=meta["nome"]):
                # Tenta instanciar com currículo completo
                generator = CurriculoGeneratorFactory.get_generator(
                    modelo_id, self.curriculo_completo
                )
                self.assertIsInstance(
                    generator,
                    AbstractCurriculoGenerator,
                    f"O gerador do Modelo {modelo_id} deve ser subclasse de AbstractCurriculoGenerator.",
                )

                # Verifica se o método _build_educacao_certificados existe e é invocável
                self.assertTrue(
                    callable(getattr(generator, "_build_educacao_certificados", None)),
                    f"O modelo {modelo_id} deve implementar o método '_build_educacao_certificados'.",
                )

    def test_todos_os_modelos_instanciam_com_curriculo_vazio(self):
        """Valida que todos os geradores aceitam um currículo sem dados sem falhar na inicialização."""
        modelos = CurriculoGeneratorFactory.listar_modelos()
        for modelo_id in modelos.keys():
            with self.subTest(modelo_id=modelo_id):
                generator = CurriculoGeneratorFactory.get_generator(
                    modelo_id, self.curriculo_vazio
                )
                self.assertIsNotNone(generator)


if __name__ == "__main__":
    unittest.main()

