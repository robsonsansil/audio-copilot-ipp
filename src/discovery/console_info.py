"""
Audio Copilot 

Informações do
console descobertas
pela Discovery Engine.
"""

from dataclasses import dataclass


@dataclass
class ConsoleInfo:
    """
    Representa as
    informações básicas
    identificadas após
    a conexão com um
    console de áudio.

    Esta estrutura é
    independente do
    fabricante e será
    utilizada como base
    para a construção do
    Console Model.

    Exemplos

    Fabricante:
        Soundcraft

    Modelo:
        Ui24R

    Firmware:
        3.4.5

    Canais:
        24
    """

    manufacturer: str = ""

    model: str = ""

    firmware: str = ""

    channel_count: int = 0

    aux_count: int = 0

    matrix_count: int = 0

    fx_count: int = 0

    usb_channels: int = 0

    hardware_output_count: int = 0

    headphone_output_count: int = 0

    broadcast_supported: bool = False

    recording_supported: bool = False

    def is_identified(
        self,
    ) -> bool:
        """
        Informa se o
        console foi
        identificado.
        """

        return (
            bool(
                self.manufacturer
            )
            and bool(
                self.model
            )
        )

