"""
Audio Copilot

Official Driver Plugin
Soundcraft

State Synchronization.
"""

from copy import deepcopy
from typing import Any


class StateSynchronization:
    """
    Mantém uma cópia local do estado conhecido da console.

    Nesta primeira implementação, o estado é armazenado
    apenas em memória.
    """

    def __init__(self) -> None:
        self._state: dict[str, Any] = {}

    @property
    def state(self) -> dict[str, Any]:
        """
        Retorna uma cópia do estado atual.
        """
        return deepcopy(self._state)

    def clear(self) -> None:
        """
        Remove todo o estado armazenado.
        """
        self._state.clear()

    def update(self, key: str, value: Any) -> None:
        """
        Atualiza um parâmetro do estado.
        """
        self._state[key] = value

    def get(self, key: str, default: Any = None) -> Any:
        """
        Retorna um parâmetro do estado.
        """
        return self._state.get(key, default)

    def remove(self, key: str) -> None:
        """
        Remove um parâmetro do estado.
        """
        self._state.pop(key, None)

    def exists(self, key: str) -> bool:
        """
        Verifica se um parâmetro existe.
        """
        return key in self._state

    def synchronize(self, state: dict[str, Any]) -> None:
        """
        Substitui completamente o estado conhecido
        pelo estado informado.
        """
        self._state = deepcopy(state)

    def __len__(self) -> int:
        return len(self._state)

    def __contains__(self, key: str) -> bool:
        return key in self._state
