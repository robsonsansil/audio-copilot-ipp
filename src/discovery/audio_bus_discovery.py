"""
Audio Copilot 

Descoberta dos
barramentos de
áudio.
"""

from dataclasses import (
    dataclass,
    field,
)


@dataclass
class AudioBusDiscovery:
    """
    Representa o
    resultado da
    descoberta dos
    barramentos de
    áudio disponíveis
    no console.

    Esta estrutura será
    utilizada pela
    Discovery Engine
    para popular o
    ConsoleModel.
    """

    main: list = field(
        default_factory=list,
    )

    aux: list = field(
        default_factory=list,
    )

    matrix: list = field(
        default_factory=list,
    )

    fx: list = field(
        default_factory=list,
    )

    broadcast: list = field(
        default_factory=list,
    )

    recording: list = field(
        default_factory=list,
    )

    hardware_outputs: list = field(
        default_factory=list,
    )

    headphones: list = field(
        default_factory=list,
    )

    def total_buses(
        self,
    ) -> int:
        """
        Retorna a
        quantidade total
        de barramentos
        descobertos.
        """

        return (
            len(
                self.main,
            )
            + len(
                self.aux,
            )
            + len(
                self.matrix,
            )
            + len(
                self.fx,
            )
            + len(
                self.broadcast,
            )
            + len(
                self.recording,
            )
            + len(
                self.hardware_outputs,
            )
            + len(
                self.headphones,
            )
        )

    def is_empty(
        self,
    ) -> bool:
        """
        Informa se
        nenhum
        barramento foi
        descoberto.
        """

        return (
            self.total_buses()
            == 0
        )

