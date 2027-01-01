"""

Audio Copilot



Official Driver Plugin

Allen & Heath



Console information model.

"""



from dataclasses import dataclass





@dataclass(slots=True, frozen=True)

class ConsoleInfo:

    """

    Representa uma console Allen & Heath suportada pelo

    Plugin Oficial.



    Esta classe reúne as informações básicas de

    identificação de cada console suportada pelo

    Console Driver Framework.



    Futuramente poderá ser expandida para incluir

    recursos específicos, capacidades da console,

    protocolos suportados, versão mínima de firmware,

    quantidade de canais, buses, matrizes e demais

    características técnicas.

    """



    manufacturer: str



    family: str



    model: str



    protocol: str



    firmware: str = ""



    description: str = ""



    def identifier(self) -> str:

        """

        Retorna um identificador amigável da console.

        """



        return (

            f"{self.manufacturer} "

            f"{self.family} "

            f"{self.model}"

        )



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"manufacturer='{self.manufacturer}', "

            f"family='{self.family}', "

            f"model='{self.model}')"

        )




