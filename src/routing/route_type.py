"""
Audio Copilot 

Tipos de
nós do
roteamento.
"""


class RouteType:
    """
    Define todos os tipos de
    nós existentes no grafo
    de roteamento.

    Cada RouteNode possui um
    RouteType que identifica
    sua função dentro do fluxo
    de áudio.

    Estes tipos representam
    entradas, barramentos,
    processadores, efeitos e
    saídas do console.

    Novos tipos poderão ser
    adicionados conforme novos
    equipamentos forem
    suportados.
    """

    # ==========================
    # Entradas
    # ==========================

    CHANNEL = "channel"

    PLAYER = "player"

    USB_INPUT = (
        "usb_input"
    )

    NETWORK_INPUT = (
        "network_input"
    )

    # ==========================
    # Barramentos
    # ==========================

    AUX = "aux"

    MAIN_LR = (
        "main_lr"
    )

    MATRIX = "matrix"

    SUBGROUP = (
        "subgroup"
    )

    DCA = "dca"

    # ==========================
    # Processamento
    # ==========================

    FX = "fx"

    INSERT = (
        "insert"
    )

    PROCESSOR = (
        "processor"
    )

    # ==========================
    # Saídas
    # ==========================

    HARDWARE_OUTPUT = (
        "hardware_output"
    )

    USB_OUTPUT = (
        "usb_output"
    )

    BROADCAST = (
        "broadcast"
    )

    RECORDING = (
        "recording"
    )

    HEADPHONES = (
        "headphones"
    )

    MONITOR = (
        "monitor"
    )

    SPEAKER = (
        "speaker"
    )

    @classmethod
    def values(
        cls,
    ) -> list[str]:
        """
        Retorna todos os
        tipos definidos.
        """

        return [
            value
            for name, value in vars(
                cls,
            ).items()
            if (
                name.isupper()
                and isinstance(
                    value,
                    str,
                )
            )
        ]

    @classmethod
    def exists(
        cls,
        value: str,
    ) -> bool:
        """
        Informa se um tipo
        existe.
        """

        return (
            value
            in cls.values()
        )

