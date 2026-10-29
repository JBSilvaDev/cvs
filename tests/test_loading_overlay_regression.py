"""
Teste automatizado de regressão para validação dos elementos de loading visual:
- Existência e integridade do ícone animado SVG (image/load_icon.svg).
- Presença e configuração do overlay de carregamento inicial do site (#site-loading-overlay).
- Presença e configuração do overlay de carregamento da IA (#ia-loading-overlay).
"""

import os
import unittest
import xml.etree.ElementTree as ET


class TestLoadingOverlayRegression(unittest.TestCase):
    """Suíte de regressão para validação dos componentes visuais de carregamento."""

    def setUp(self):
        """Define os caminhos base do projeto."""
        self.root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.svg_path = os.path.join(self.root_dir, "image", "load_icon.svg")
        self.html_path = os.path.join(self.root_dir, "index.html")

    def test_load_icon_svg_exists_and_is_valid_svg(self):
        """Valida que o arquivo image/load_icon.svg existe e é um XML/SVG sintaticamente válido."""
        self.assertTrue(os.path.isfile(self.svg_path), "O arquivo image/load_icon.svg deve existir.")

        with open(self.svg_path, "r", encoding="utf-8") as f:
            svg_content = f.read()

        # Valida parsing XML
        root = ET.fromstring(svg_content)
        self.assertTrue(
            root.tag.endswith("svg"),
            "O elemento raiz de image/load_icon.svg deve ser <svg>."
        )

        # Valida presença das classes e keyframes de animação
        self.assertIn("loader-ring", svg_content, "SVG deve conter a classe de anel rotativo 'loader-ring'.")
        self.assertIn("doc-pulse", svg_content, "SVG deve conter a classe de pulso do documento 'doc-pulse'.")
        self.assertIn("scan-line", svg_content, "SVG deve conter a classe de feixe de scanner 'scan-line'.")

    def test_index_html_contains_site_and_ia_loading_overlays(self):
        """Valida que index.html contém os overlays com a imagem load_icon.svg configurada."""
        self.assertTrue(os.path.isfile(self.html_path), "O arquivo index.html deve existir.")

        with open(self.html_path, "r", encoding="utf-8") as f:
            html_content = f.read()

        # Valida overlay do site
        self.assertIn('id="site-loading-overlay"', html_content, "index.html deve conter o elemento #site-loading-overlay.")
        self.assertIn('src="image/load_icon.svg"', html_content, "index.html deve referenciar image/load_icon.svg.")

        # Valida overlay da IA
        self.assertIn('id="ia-loading-overlay"', html_content, "index.html deve conter o elemento #ia-loading-overlay.")

        # Valida lógica de encerramento do loader inicial
        self.assertIn('esconderLoadingSite', html_content, "index.html deve implementar a função/lógica de esconder o loading do site.")


if __name__ == "__main__":
    unittest.main()

