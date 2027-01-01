"""
Audio Copilot

Official Driver Plugin
Midas

Parameter mapper.
"""

from dataclasses import dataclass, field


@dataclass(slots=True)
class MidasParameterMapper:
    """
    Responsável pelo mapeamento entre os parâmetros
    genéricos do Audio Copilot e os parâmetros específicos
    das consoles Midas.

    Nesta implementação inicial o mapeador mantém apenas uma
    tabela de conversão em memória. Futuramente será
    integrado ao Console Driver Framework para suportar
    múltiplos modelos de console, aliases, conversões de
    tipos e mapeamentos dinâmicos.
    """

    mappings: dict[str, str] = field(
        default_factory=dict,
    )

    def register(
        self,
        source: str,
        target: str,
    ) -> None:
        """
        Registra um novo mapeamento.
        """

        self.mappings[source] = target

    def unregister(
        self,
        source: str,
    ) -> None:
        """
        Remove um mapeamento.
        """

        self.mappings.pop(source, None)

    def map(
        self,
        source: str,
    ) -> str:
        """
        Retorna o parâmetro correspondente.

        Caso não exista um mapeamento registrado, retorna o
        próprio parâmetro informado.
        """

        return self.mappings.get(
            source,
            source,
        )

    def contains(
        self,
        source: str,
    ) -> bool:
        """
        Indica se existe um mapeamento registrado.
        """

        return source in self.mappings

    def clear(self) -> None:
        """
        Remove todos os mapeamentos registrados.
        """

        self.mappings.clear()

    @property
    def mapping_count(self) -> int:
        """
        Retorna a quantidade de mapeamentos registrados.
        """

        return len(self.mappings)

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"mappings={self.mapping_count})"
        )
