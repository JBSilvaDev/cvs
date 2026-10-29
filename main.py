"""
Ponto de Entrada Principal (CLI) para Geração de Currículos Word (.docx).
Permite selecionar interativamente ou via linha de comando qual modelo gerar.
"""

import argparse
import os
import sys

# Adiciona o diretório raiz ao path caso executado diretamente
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.models import Curriculo, CurriculoLoadError
from src.factory import CurriculoGeneratorFactory
from src.manager import CurriculoManager


def exibir_menu() -> str:
    """Exibe o menu interativo com os modelos disponíveis."""
    print("=" * 65)
    print(" 📄 GERADOR MULTI-MODELO DE CURRÍCULOS (WORD / .DOCX)")
    print("=" * 65)
    print("Escolha o modelo que deseja gerar:")
    print()

    modelos = CurriculoGeneratorFactory.listar_modelos()
    for num, meta in modelos.items():
        print(f"  [{num}] {meta['nome']}")
        print(f"      ↳ Arquivo: {meta['arquivo']}")

    print("\n  [0] 🌟 Gerar TODOS os 10 modelos simultaneamente")
    print("  [Q] Sair")
    print("=" * 65)
    escolha = input("\n👉 Digite sua opção (0-10 ou Q): ").strip()
    return escolha


def executar_interativo(manager: CurriculoManager) -> None:
    """Modo interativo no terminal."""
    while True:
        opcao = exibir_menu()
        if opcao.lower() in ["q", "sair", "exit"]:
            print("👋 Encerrando gerador.")
            break

        if opcao == "0":
            manager.gerar_todos()
            break

        try:
            chave = CurriculoGeneratorFactory.normalizar_chave(opcao)
            meta = CurriculoGeneratorFactory.get_metadata(chave)
            print(f"\n⏳ Gerando {meta['nome']}...")
            caminho = manager.gerar_modelo(chave)
            print(f"✨ Concluído com sucesso! Arquivo gerado em: {caminho}\n")
            break
        except ValueError as e:
            print(f"\n⚠️  Opção inválida! {e}\n")


def main():
    parser = argparse.ArgumentParser(
        description="Gerador Multi-Modelo de Currículos Word (.docx) a partir de JSON."
    )
    parser.add_argument(
        "-m", "--model",
        type=str,
        help="ID ou nome do modelo a gerar (1-10, classico, executivo, minimalista, sidebar, tech, moderno, tech_midnight, operacoes, timeline, compacto).",
        default=None
    )
    parser.add_argument(
        "-a", "--all",
        action="store_true",
        help="Gera todos os 10 modelos de uma vez."
    )
    parser.add_argument(
        "-d", "--data",
        type=str,
        help="Caminho do arquivo JSON de dados (padrão: dados_cv.json).",
        default="dados_cv.json"
    )
    parser.add_argument(
        "-o", "--outdir",
        type=str,
        help="Diretório de saída para os arquivos .docx gerados.",
        default="."
    )

    args = parser.parse_args()

    diretorio_base = os.path.dirname(os.path.abspath(__file__))
    caminho_json = os.path.join(diretorio_base, args.data) if not os.path.isabs(args.data) else args.data
    diretorio_saida = os.path.join(diretorio_base, args.outdir) if not os.path.isabs(args.outdir) else args.outdir

    if not os.path.exists(caminho_json):
        print(f"❌ Erro: Arquivo de dados não encontrado em '{caminho_json}'")
        sys.exit(1)

    try:
        manager = CurriculoManager(
            caminho_json=caminho_json,
            diretorio_saida=diretorio_saida
        )
    except CurriculoLoadError as e:
        print(f"❌ {e}")
        sys.exit(1)

    if args.all:
        manager.gerar_todos()
    elif args.model:
        try:
            chave = CurriculoGeneratorFactory.normalizar_chave(args.model)
            meta = CurriculoGeneratorFactory.get_metadata(chave)
            print(f"\n⏳ Gerando {meta['nome']}...")
            caminho = manager.gerar_modelo(chave)
            print(f"✨ Concluído! Arquivo: {caminho}\n")
        except ValueError as e:
            print(e)
            sys.exit(1)
    else:
        executar_interativo(manager)


if __name__ == "__main__":
    main()

