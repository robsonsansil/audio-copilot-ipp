"""
Audio Copilot

Official Driver Plugin
Soundcraft

Parameter Mapper.
"""

from typing import Any


class ParameterMapper:
    """
    Responsável por mapear parâmetros genéricos do
    Audio Copilot para os parâmetros utilizados
    pelo Plugin Oficial da Soundcraft.

    Nesta primeira implementação o mapeamento é
    mantido apenas em memória.
    """

    def __init__(self) -> None:
        self._parameters: dict[str, str] = {}

    @property
    def parameters(self) -> dict[str, str]:
        """
        Retorna uma cópia do mapeamento atual.
        """
        return dict(self._parameters)

    def register(
        self,
        generic_parameter: str,
        soundcraft_parameter: str,
    ) -> None:
        """
        Registra um novo mapeamento.
        """
        self._parameters[generic_parameter] = soundcraft_parameter

    def unregister(self, generic_parameter: str) -> None:
        """
        Remove um mapeamento.
        """
        self._parameters.pop(generic_parameter, None)

    def get(
        self,
        generic_parameter: str,
        default: Any = None,
    ) -> str | Any:
        """
        Retorna o parâmetro correspondente.
        """
        return self._parameters.get(
            generic_parameter,
            default,
        )

    def exists(self, generic_parameter: str) -> bool:
        """
        Verifica se um parâmetro está registrado.
        """
        return generic_parameter in self._parameters

    def clear(self) -> None:
        """
        Remove todos os mapeamentos.
        """
        self._parameters.clear()

    def count(self) -> int:
        """
        Retorna a quantidade de mapeamentos.
        """
        return len(self._parameters)

    def all(self) -> tuple[tuple[str, str], ...]:
        """
        Retorna todos os mapeamentos registrados.
        """
        return tuple(self._parameters.items())

    def __len__(self) -> int:
        return len(self._parameters)

    def __contains__(self, generic_parameter: str) -> bool:
        return generic_parameter in self._parameters

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}"
            f"(parameters={self.count()})"
        )
