"""
Página inicial do Audio Copilot .
"""

from frontend.components.page_template import PageTemplate
from frontend.components.placeholder import Placeholder


class HomePage(PageTemplate):
    """Página inicial."""

    def __init__(self):
        super().__init__(
            title="Home",
            subtitle=(
                "Bem-vindo ao Audio Copilot ."
            ),
            show_toolbar=False,
        )

        self.add_content_widget(
            Placeholder(
                "Nesta área serão exibidos o painel principal, "
                "os atalhos rápidos, os eventos recentes, o "
                "status da Soundcraft Ui24R e outras "
                "informações importantes do sistema."
            )
        )
