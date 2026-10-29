"""
Modelos de domínio (Dataclasses) para estruturação dos dados de currículo.
"""

from dataclasses import dataclass, field
import json
from typing import List


class CurriculoLoadError(Exception):
    """Exceção lançada quando os dados do currículo não podem ser carregados."""
    pass


@dataclass
class Candidato:
    """Entidade que representa as informações de contato do candidato."""
    nome: str = ""
    email: str = ""
    telefone: str = ""
    localidade: str = ""
    nacionalidade: str = ""

    def obter_contato_formatado(self, separador: str = " | ") -> str:
        """Retorna as informações de contato unidas pelo separador especificado."""
        campos = [self.email, self.telefone, self.localidade, self.nacionalidade]
        return separador.join(filter(None, campos))


@dataclass
class Experiencia:
    """Entidade para histórico de experiências profissionais."""
    cargo: str = ""
    periodo: str = ""
    empresa: str = ""
    descricao: str = ""
    atividades: List[str] = field(default_factory=list)


@dataclass
class Educacao:
    """Entidade para formação acadêmica."""
    curso: str = ""
    periodo: str = ""
    instituicao: str = ""


@dataclass
class CursoCertificado:
    """Entidade para cursos livres, certificações e especializações."""
    titulo: str = ""
    periodo: str = ""
    instituicao: str = ""
    descricao: str = ""


@dataclass
class Curriculo:
    """Agregador raiz que centraliza todas as seções do currículo."""
    candidato: Candidato = field(default_factory=Candidato)
    objetivo: str = ""
    sobre_mim: str = ""
    sem_experiencia_texto: str = "Em busca da primeira oportunidade profissional para aplicar conhecimentos, demonstrar dedicação e aprender novas funções com agilidade e responsabilidade."
    experiencias: List[Experiencia] = field(default_factory=list)
    educacao: List[Educacao] = field(default_factory=list)
    cursos_certificados: List[CursoCertificado] = field(default_factory=list)
    habilidades: List[str] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict) -> "Curriculo":
        """Constrói uma instância de Curriculo a partir de um dicionário."""
        cand_data = data.get("candidato", {})
        candidato = Candidato(
            nome=cand_data.get("nome", ""),
            email=cand_data.get("email", ""),
            telefone=cand_data.get("telefone", ""),
            localidade=cand_data.get("localidade", ""),
            nacionalidade=cand_data.get("nacionalidade", ""),
        )

        experiencias = [
            Experiencia(
                cargo=e.get("cargo", ""),
                periodo=e.get("periodo", ""),
                empresa=e.get("empresa", ""),
                descricao=e.get("descricao", ""),
                atividades=e.get("atividades", []),
            )
            for e in data.get("experiencias", [])
        ]

        educacao = [
            Educacao(
                curso=ed.get("curso", ""),
                periodo=ed.get("periodo", ""),
                instituicao=ed.get("instituicao", ""),
            )
            for ed in data.get("educacao", [])
        ]

        cursos_certificados = [
            CursoCertificado(
                titulo=c.get("titulo", ""),
                periodo=c.get("periodo", ""),
                instituicao=c.get("instituicao", ""),
                descricao=c.get("descricao", ""),
            )
            for c in data.get("cursos_certificados", [])
        ]

        sem_exp_padrao = "Em busca da primeira oportunidade profissional para aplicar conhecimentos, demonstrar dedicação e aprender novas funções com agilidade e responsabilidade."

        return cls(
            candidato=candidato,
            objetivo=data.get("objetivo", ""),
            sobre_mim=data.get("sobre_mim", ""),
            sem_experiencia_texto=data.get("sem_experiencia_texto", sem_exp_padrao) or sem_exp_padrao,
            experiencias=experiencias,
            educacao=educacao,
            cursos_certificados=cursos_certificados,
            habilidades=data.get("habilidades", []),
        )

    @classmethod
    def from_json(cls, caminho_json: str) -> "Curriculo":
        """Carrega e valida os dados de um arquivo JSON."""
        try:
            with open(caminho_json, "r", encoding="utf-8") as f:
                data = json.load(f)
            return cls.from_dict(data)
        except FileNotFoundError as exc:
            raise CurriculoLoadError(
                f"Arquivo JSON não encontrado em '{caminho_json}'"
            ) from exc
        except json.JSONDecodeError as exc:
            raise CurriculoLoadError(
                f"Erro ao decodificar JSON '{caminho_json}': {exc}"
            ) from exc

