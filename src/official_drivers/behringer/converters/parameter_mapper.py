"""
Audio Copilot

Official Driver Plugin
Behringer

Parameter mapper.
"""

from dataclasses import dataclass, field


@dataclass(slots=True)
class BehringerParameterMapper:
    """
    Responsável pelo mapeamento entre os parâmetros
    padronizados do Audio Copilot e os parâmetros nativos
    utilizados pelas consoles Behringer.

    Nesta implementação inicial o mapeamento é mantido
    apenas em memória.
    """

    mappings: dict[str, str] = field(default_factory=dict)

    def register(
        self,
        parameter: str,
        native_parameter: str,
    ) -> None:
        """
        Registra um mapeamento.
        """

        self.mappings[parameter] = native_parameter

    def unregister(
        self,
        parameter: str,
    ) -> None:
        """
        Remove um mapeamento.
        """

        self.mappings.pop(parameter, None)

    def get(
        self,
        parameter: str,
    ) -> str | None:
        """
        Retorna o parâmetro nativo correspondente.
        """

        return self.mappings.get(parameter)

    def contains(
        self,
        parameter: str,
    ) -> bool:
        """
        Verifica se existe um mapeamento registrado.
        """

        return parameter in self.mappings

    def clear(self) -> None:
        """
        Remove todos os mapeamentos.
        """

        self.mappings.clear()

    @property
    def count(self) -> int:
        """
        Quantidade de mapeamentos registrados.
        """

        return len(self.mappings)
