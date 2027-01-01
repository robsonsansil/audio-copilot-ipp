"""

Audio Copilot



Official Driver Plugin

Allen & Heath



Avantis Series base class.

"""



from dataclasses import dataclass



from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)





@dataclass(slots=True)

class AvantisBase:

    """

    Classe base para todas as consoles da série Avantis.



    Esta classe reúne as características comuns da

    família Avantis da Allen & Heath.



    Futuramente concentrará toda a implementação

    compartilhada pelas consoles da série, incluindo

    comunicação, gerenciamento de canais, sincronização

    de estado, descoberta de dispositivos e integração

    com o Console Driver Framework.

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

        Retorna o protocolo.

        """



        return self.console.protocol



    @property

    def firmware(self) -> str:

        """

        Retorna a versão do firmware.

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



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"model='{self.model}', "

            f"family='{self.family}')"

        )




