"""

Audio Copilot



Official Driver Plugin

Allen & Heath



Base class for all dLive consoles.

"""



from dataclasses import dataclass



from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)





@dataclass(slots=True)

class DLiveBase:

    """

    Classe base para toda a família Allen & Heath dLive.



    Centraliza as informações comuns utilizadas pelas

    superfícies dLive suportadas pelo Audio Copilot.



    Esta implementação inicial fornece apenas a

    identificação da família e acesso às informações da

    console. Futuramente concentrará toda a lógica comum,

    incluindo conexão, sincronização de estado,

    descoberta, gerenciamento de sessões, capabilities,

    transporte e recursos específicos da plataforma

    dLive.

    """



    console: ConsoleInfo



    @property

    def manufacturer(self) -> str:

        """

        Retorna o fabricante.

        """



        return self.console.manufacturer



    @property

    def family(self) -> str:

        """

        Retorna a família.

        """



        return self.console.family



    @property

    def model(self) -> str:

        """

        Retorna o modelo.

        """



        return self.console.model



    @property

    def protocol(self) -> str:

        """

        Retorna o protocolo utilizado.

        """



        return self.console.protocol



    @property

    def firmware(self) -> str:

        """

        Retorna a versão de firmware.

        """



        return self.console.firmware



    @property

    def description(self) -> str:

        """

        Retorna a descrição da console.

        """



        return self.console.description



    def console_info(self) -> ConsoleInfo:

        """

        Retorna as informações da console.

        """



        return self.console



    def supports_model(self, model: str) -> bool:

        """

        Verifica se o modelo corresponde à console.

        """



        return self.model == model



    def identifier(self) -> str:

        """

        Retorna um identificador amigável da console.

        """



        return self.console.identifier()



    def console_name(self) -> str:

        """

        Retorna uma descrição amigável da console.

        """



        return f"{self.manufacturer} {self.model}"



    def supports_scene_management(self) -> bool:

        """

        Indica suporte ao gerenciamento de cenas.

        """



        return True



    def supports_multitrack_recording(self) -> bool:

        """

        Indica suporte à gravação multipista.

        """



        return True



    def supports_network_audio(self) -> bool:

        """

        Indica suporte a áudio em rede.

        """



        return True



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"model='{self.model}', "

            f"firmware='{self.firmware}')"

        )




