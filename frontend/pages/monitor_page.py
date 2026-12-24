"""
Página Monitor.
"""

from frontend.components.page_template import PageTemplate
from frontend.components.placeholder import Placeholder


class MonitorPage(PageTemplate):
    """Página Monitor."""

    def __init__(self):
        super().__init__(
            title="Monitor",
            subtitle=(
                "Acompanhe o funcionamento do sistema "
                "e da Soundcraft Ui24R em tempo real."
            ),
            show_toolbar=False,
        )

        self.add_content_widget(
            Placeholder(
                "O módulo Monitor ainda não foi implementado.\n\n"
                "Nesta área serão exibidos:\n\n"
                "• Status da conexão com a Ui24R\n"
                "• Consumo de CPU e memória\n"
                "• Latência de comunicação\n"
                "• Nível de sinal dos canais\n"
                "• Clipping\n"
                "• Picos de áudio\n"
                "• Logs do sistema\n"
                "• Alertas\n"
                "• Eventos em tempo real\n"
                "• Diagnóstico geral da aplicação."
            )
        )
