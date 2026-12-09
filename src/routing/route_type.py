"""
Audio Copilot IPP

Tipos de
roteamento.
"""


class RouteType:
    """
    Define os tipos
    conhecidos de
    roteamento do
    sistema.

    Estes tipos
    representam os
    principais destinos
    e caminhos do fluxo
    de Ã¡udio.

    A lista poderÃ¡ ser
    expandida conforme
    novos consoles
    forem suportados.
    """

    MAIN_LR = "main_lr"

    AUX = "aux"

    MATRIX = "matrix"

    FX = "fx"

    USB = "usb"

    BROADCAST = (
        "broadcast"
    )

    RECORDING = (
        "recording"
    )

    HEADPHONES = (
        "headphones"
    )

    HARDWARE_OUTPUT = (
        "hardware_output"
    )
