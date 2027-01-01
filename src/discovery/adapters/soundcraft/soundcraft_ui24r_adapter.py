"""
Audio Copilot 

Adaptador para o
console Soundcraft
Ui24R.
"""

from discovery.audio_buses import (
    AudioBuses,
)

from discovery.console_info import (
    ConsoleInfo,
)

from discovery.console_model import (
    ConsoleModel,
)

from discovery.manufacturer_adapter import (
    ManufacturerAdapter,
)

from processors.processor_repository import (
    ProcessorRepository,
)

from routing.route_repository import (
    RouteRepository,
)


class SoundcraftUi24RAdapter(
    ManufacturerAdapter,
):
    """
    Adaptador responsável
    pela comunicação com
    consoles Soundcraft
    Ui24R.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa o
        adaptador.
        """

        self._connected = (
            False
        )

    def connect(
        self,
    ) -> bool:
        """
        Estabelece conexão
        com o console.
        """

        self._connected = (
            True
        )

        return (
            self._connected
        )

    def disconnect(
        self,
    ) -> None:
        """
        Encerra a conexão
        com o console.
        """

        self._connected = (
            False
        )

    def is_connected(
        self,
    ) -> bool:
        """
        Informa se existe
        conexão ativa.
        """

        return (
            self._connected
        )

    def manufacturer(
        self,
    ) -> str:
        """
        Retorna o nome do
        fabricante.
        """

        return (
            "Soundcraft"
        )

    def model(
        self,
    ) -> str:
        """
        Retorna o modelo
        do console.
        """

        return (
            "Ui24R"
        )

    def firmware(
        self,
    ) -> str:
        """
        Retorna a versão
        do firmware.

        Ainda não consulta
        o equipamento.
        """

        return (
            "Unknown"
        )

    def discover_info(
        self,
    ) -> ConsoleInfo:
        """
        Obtém as
        informações do
        console.
        """

        return (
            ConsoleInfo(
                manufacturer=(
                    self.manufacturer()
                ),
                model=(
                    self.model()
                ),
                firmware=(
                    self.firmware()
                ),
            )
        )

    def discover_routes(
        self,
    ) -> RouteRepository:
        """
        Descobre o
        roteamento do
        console.

        Implementação
        provisória para
        a Sprint M4.
        """

        return (
            RouteRepository()
        )

    def discover_processors(
        self,
    ) -> ProcessorRepository:
        """
        Descobre todos os
        processadores do
        console.
        """

        return (
            self._discover_processors()
        )

    def _discover_audio_buses(
        self,
    ) -> AudioBuses:
        """
        Descobre os
        barramentos do
        console.

        Implementação será
        realizada no
        M3.
        """

        return (
            AudioBuses()
        )

    def _discover_processors(
        self,
    ) -> ProcessorRepository:
        """
        Descobre os
        processadores do
        console.

        Implementação será
        realizada no
        M5.
        """

        return (
            ProcessorRepository()
        )

    def discover_manufacturer_features(
        self,
        model: ConsoleModel,
    ) -> None:
        """
        Descobre recursos
        específicos do
        fabricante.

        Implementação será
        realizada no
        M6.
        """

        return

    def discover(
        self,
    ) -> ConsoleModel:
        """
        Executa a
        descoberta do
        console.
        """

        if (
            not self.is_connected()
        ):

            self.connect()

        model = (
            ConsoleModel()
        )

        model.info = (
            self.discover_info()
        )

        model.audio_buses = (
            self._discover_audio_buses()
        )

        model.routes = (
            self.discover_routes()
        )

        model.processors = (
            self.discover_processors()
        )

        self.discover_manufacturer_features(
            model,
        )

        return (
            model
        )

