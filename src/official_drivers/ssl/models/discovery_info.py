"""

Audio Copilot



Official Driver Plugin

Solid State Logic



Discovery information model.

"""



from dataclasses import dataclass





@dataclass(slots=True)

class DiscoveryInfo:

    """

    Representa as informações de descoberta de uma console

    Solid State Logic.



    Nesta implementação inicial a classe fornece apenas uma

    estrutura institucional para futuras expansões.



    Futuramente poderá armazenar informações como:



    - endereço IP;

    - porta;

    - fabricante;

    - família;

    - modelo;

    - versão de firmware;

    - número de série;

    - protocolo de descoberta utilizado.

    """



    ip_address: str = ""

    port: int = 0

    manufacturer: str = ""

    family: str = ""

    model: str = ""



    def address(self) -> str:

        """

        Retorna o endereço IP.

        """



        return self.ip_address



    def discovery_port(self) -> int:

        """

        Retorna a porta utilizada na descoberta.

        """



        return self.port



    def manufacturer_name(self) -> str:

        """

        Retorna o fabricante.

        """



        return self.manufacturer



    def family_name(self) -> str:

        """

        Retorna a família.

        """



        return self.family



    def model_name(self) -> str:

        """

        Retorna o modelo.

        """



        return self.model



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"ip_address='{self.ip_address}', "

            f"port={self.port}, "

            f"manufacturer='{self.manufacturer}', "

            f"family='{self.family}', "

            f"model='{self.model}')"

        )




