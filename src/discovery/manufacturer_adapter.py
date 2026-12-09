"""
Audio Copilot IPP

Interface para
adaptadores de
fabricantes.
"""

from abc import (
    ABC,
    abstractmethod,
)

from discovery.console_info import (
    ConsoleInfo,
)

from discovery.console_model import (
    ConsoleModel,
)


class ManufacturerAdapter(
    ABC,
):
    """
    Interface base para
    adaptadores de
    fabricantes.

    Cada fabricante é
    responsável por
    estabelecer a
    comunicação com o
    console, descobrir
    suas informações e
    construir um modelo
    padronizado.

    A IA nunca conversa
    diretamente com o
    fabricante.
    """

    @abstractmethod
    def connect(
        self,
    ) -> None:
        """
        Estabelece a
        comunicação com
        o console.
        """

        raise (
            NotImplementedError
        )

    @abstractmethod
    def disconnect(
        self,
    ) -> None:
        """
        Encerra a
        comunicação com
        o console.
        """

        raise (
            NotImplementedError
        )

    @abstractmethod
    def is_connected(
        self,
    ) -> bool:
        """
        Informa se existe
        comunicação ativa
        com o console.
        """

        raise (
            NotImplementedError
        )

    @abstractmethod
    def discover_info(
        self,
    ) -> ConsoleInfo:
        """
        Descobre as
        informações
        básicas do
        console.

        Retorna um
        ConsoleInfo
        preenchido.
        """

        raise (
            NotImplementedError
        )

    @abstractmethod
    def discover(
        self,
    ) -> ConsoleModel:
        """
        Executa a
        descoberta
        completa do
        console.

        Retorna um
        ConsoleModel
        totalmente
        preenchido.
        """

        raise (
            NotImplementedError
        )