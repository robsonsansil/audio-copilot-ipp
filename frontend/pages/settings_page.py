"""
Página Configurações.
"""

from frontend.components.page_template import PageTemplate
from frontend.components.placeholder import Placeholder


class SettingsPage(PageTemplate):
    """Página Configurações."""

    def __init__(self):
        super().__init__(
            title="Configurações",
            subtitle=(
                "Gerencie as preferências e parâmetros "
                "do Audio Copilot IPP."
            ),
            show_toolbar=False,
        )

        self.add_content_widget(
            Placeholder(
                "O módulo Configurações ainda não foi implementado.\n\n"
                "Nesta área serão exibidos:\n\n"
                "• Configurações gerais da aplicação\n"
                "• Preferências do usuário\n"
                "• Configurações da Soundcraft Ui24R\n"
                "• Rede e comunicação\n"
                "• Banco de dados\n"
                "• Backup e restauração\n"
                "• Logs\n"
                "• Atualizações\n"
                "• Idioma\n"
                "• Tema da interface."
            )
        )