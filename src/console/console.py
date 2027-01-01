"""
Audio Copilot 

Representa um console
de áudio conectado ao
Audio Copilot.
"""

from dataclasses import (
    dataclass,
)

from console.console_capabilities import (
    ConsoleCapabilities,
)
from console.console_model import (
    ConsoleModel,
)
from console.hardware_profile import (
    HardwareProfile,
)


@dataclass(
    slots=True,
)
class Console:
    """
    Representa um console
    de áudio detectado
    pelo sistema.
    """

    model: ConsoleModel

    hardware: HardwareProfile

    capabilities: ConsoleCapabilities

    ip_address: str | None = None

    firmware: str | None = None

    serial_number: str | None = None

    connected: bool = False

    def connect(
        self,
    ) -> None:
        """
        Marca o console
        como conectado.
        """

        self.connected = True

    def disconnect(
        self,
    ) -> None:
        """
        Marca o console
        como desconectado.
        """

        self.connected = False

    @property
    def manufacturer(
        self,
    ):
        """
        Retorna o fabricante.
        """

        return (
            self.model.manufacturer
        )

    @property
    def family(
        self,
    ):
        """
        Retorna a família
        do console.
        """

        return (
            self.model.family
        )

    @property
    def name(
        self,
    ) -> str:
        """
        Retorna o nome
        do modelo.
        """

        return (
            self.model.name
        )

    def __str__(
        self,
    ) -> str:
        """
        Retorna uma
        representação textual.
        """

        return (
            f"{self.name}"
        )

