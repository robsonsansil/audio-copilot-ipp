"""
Audio Copilot 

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

from processors.processor_repository import (
    ProcessorRepository,
)

from routing.route_repository import (
    RouteRepository,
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
    def discover_routes(
        self,
    ) -> RouteRepository:
        """
        Descobre o
        roteamento do
        console.

        Retorna um
        RouteRepository
        preenchido.
        """

        raise (
            NotImplementedError
        )

    @abstractmethod
    def discover_processors(
        self,
    ) -> ProcessorRepository:
        """
        Descobre todos os
        processadores do
        console.

        Retorna um
        ProcessorRepository
        preenchido.
        """

        raise (
            NotImplementedError
        )

    @abstractmethod
    def discover_manufacturer_features(
        self,
        model: ConsoleModel,
    ) -> None:
        """
        Descobre os
        recursos
        específicos do
        fabricante e os
        adiciona ao
        ConsoleModel.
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

