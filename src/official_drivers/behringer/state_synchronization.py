"""
Audio Copilot

Official Driver Plugin
Behringer

State synchronization.
"""

from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class BehringerStateSynchronization:
    """
    Responsável por manter uma cópia local do estado da console
    Behringer sincronizada com o equipamento.
    """

    connected: bool = False

    synchronized: bool = False

    last_sequence: int = 0

    parameters: dict[str, Any] = field(default_factory=dict)

    def connect(self) -> None:
        """
        Marca a console como conectada.
        """

        self.connected = True

    def disconnect(self) -> None:
        """
        Marca a console como desconectada e encerra a sincronização.
        """

        self.connected = False
        self.synchronized = False

    def start(self) -> None:
        """
        Inicia a sincronização.
        """

        if self.connected:
            self.synchronized = True

    def stop(self) -> None:
        """
        Interrompe a sincronização.
        """

        self.synchronized = False

    def update_parameter(
        self,
        parameter: str,
        value: Any,
    ) -> None:
        """
        Atualiza um parâmetro local.
        """

        self.parameters[parameter] = value
        self.last_sequence += 1

    def get_parameter(
        self,
        parameter: str,
        default: Any = None,
    ) -> Any:
        """
        Retorna o valor de um parâmetro.
        """

        return self.parameters.get(parameter, default)

    def clear(self) -> None:
        """
        Limpa o estado sincronizado.
        """

        self.parameters.clear()
        self.last_sequence = 0
        self.synchronized = False
