"""
Audio Copilot 

Registro de
adaptadores de
fabricantes.
"""

from discovery.manufacturer_adapter import (
    ManufacturerAdapter,
)


class ManufacturerRegistry:
    """
    Mantém todos os
    adaptadores de
    fabricantes
    registrados no
    sistema.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa um
        registro vazio.
        """

        self._adapters = []

    def register(
        self,
        adapter: ManufacturerAdapter,
    ) -> None:
        """
        Registra um
        adaptador de
        fabricante.
        """

        self._adapters.append(
            adapter,
        )

    def adapters(
        self,
    ) -> list[
        ManufacturerAdapter
    ]:
        """
        Retorna todos os
        adaptadores
        registrados.
        """

        return (
            self._adapters
        )

    def first(
        self,
    ) -> (
        ManufacturerAdapter
        | None
    ):
        """
        Retorna o primeiro
        adaptador
        registrado.

        Utilizado nos
        testes e durante
        o desenvolvimento
        inicial.
        """

        if (
            not self._adapters
        ):

            return None

        return (
            self._adapters[0]
        )

