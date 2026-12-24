"""
Página Mixer.
"""

from frontend.components.page_template import PageTemplate
from frontend.components.placeholder import Placeholder


class MixerPage(PageTemplate):
    """Página Mixer."""

    def __init__(self):
        super().__init__(
            title="Mixer",
            subtitle=(
                "Controle em tempo real da mesa "
                "Soundcraft Ui24R."
            ),
            show_toolbar=False,
        )

        self.add_content_widget(
            Placeholder(
                "O módulo Mixer ainda não foi implementado.\n\n"
                "Nesta área serão exibidos:\n\n"
                "• Canais\n"
                "• Faders\n"
                "• Ganho\n"
                "• Equalizador (EQ)\n"
                "• Dinâmica\n"
                "• Auxiliares (AUX)\n"
                "• Efeitos (FX)\n"
                "• Mute\n"
                "• Solo\n"
                "• Cenas\n"
                "• Snapshots\n"
                "• Monitoramento em tempo real da mesa."
            )
        )
