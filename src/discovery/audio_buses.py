"""
Audio Copilot 

Barramentos de
áudio do
console.
"""

from dataclasses import (
    dataclass,
    field,
)


@dataclass
class AudioBuses:
    """
    Representa todos os
    barramentos de
    áudio disponíveis
    no console após a
    Discovery.

    Esta estrutura faz
    parte do
    ConsoleModel e é
    utilizada por toda
    a IA do sistema.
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
        disponíveis no
        console.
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
        Informa se o
        console ainda
        não possui
        barramentos
        registrados.
        """

        return (
            self.total_buses()
            == 0
        )

