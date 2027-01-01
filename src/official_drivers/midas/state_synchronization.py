"""
Audio Copilot

Official Driver Plugin
Midas

State synchronization.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass(slots=True)
class MidasStateSynchronization:
    """
    Responsável por sincronizar o estado entre o
    Audio Copilot e uma console Midas.

    Nesta implementação inicial o sincronizador mantém
    apenas um espelho dos parâmetros conhecidos em memória.
    Futuramente será integrado ao Console Driver Framework
    para sincronização bidirecional em tempo real.
    """

    state: dict[str, Any] = field(
        default_factory=dict,
    )

    synchronized: bool = False

    last_sync: datetime | None = None

    def synchronize(
        self,
        parameters: dict[str, Any],
    ) -> None:
        """
        Atualiza o estado sincronizado.
        """

        self.state.update(parameters)
        self.synchronized = True
        self.last_sync = datetime.now()

    def update(
        self,
        parameter: str,
        value: Any,
    ) -> None:
        """
        Atualiza um único parâmetro.
        """

        self.state[parameter] = value
        self.last_sync = datetime.now()

    def get(
        self,
        parameter: str,
        default: Any = None,
    ) -> Any:
        """
        Retorna o valor de um parâmetro.
        """

        return self.state.get(
            parameter,
            default,
        )

    def contains(
        self,
        parameter: str,
    ) -> bool:
        """
        Verifica se um parâmetro existe.
        """

        return parameter in self.state

    def clear(self) -> None:
        """
        Remove todos os parâmetros sincronizados.
        """

        self.state.clear()
        self.synchronized = False
        self.last_sync = None

    @property
    def parameter_count(self) -> int:
        """
        Retorna a quantidade de parâmetros
        sincronizados.
        """

        return len(self.state)

    @property
    def is_synchronized(self) -> bool:
        """
        Indica se existe um estado sincronizado.
        """

        return self.synchronized

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"synchronized={self.synchronized}, "
            f"parameters={self.parameter_count})"
        )
