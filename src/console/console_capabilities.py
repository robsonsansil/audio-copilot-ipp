"""
Audio Copilot 

Define as capacidades
funcionais de um console
de áudio.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class ConsoleCapabilities:
    """
    Representa os recursos
    suportados por um
    console de áudio.
    """

    supports_snapshot: bool = False

    supports_scenes: bool = False

    supports_websocket: bool = False

    supports_midi: bool = False

    supports_usb_audio: bool = False

    supports_multitrack: bool = False

    supports_dca: bool = False

    supports_matrix: bool = False

    supports_mute_groups: bool = False

    supports_fca: bool = False

    supports_auto_mixer: bool = False

    supports_rta: bool = False

    supports_spectrum_analyzer: bool = False

    supports_remote_control: bool = False

    supports_offline_editor: bool = False

    supports_show_files: bool = False

    def supports_routing(
        self,
    ) -> bool:
        """
        Indica se o console
        possui roteamento
        configurável.
        """

        return (
            self.supports_matrix
            or self.supports_dca
            or self.supports_usb_audio
        )

    def supports_network(
        self,
    ) -> bool:
        """
        Indica se o console
        permite controle
        via rede.
        """

        return (
            self.supports_websocket
            or self.supports_remote_control
        )

