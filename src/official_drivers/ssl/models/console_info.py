"""

Audio Copilot



Official Driver Plugin

Solid State Logic



Console information model.

"""



from dataclasses import dataclass





@dataclass(slots=True)

class ConsoleInfo:

    """

    Representa as informações de uma console

    Solid State Logic.



    Nesta implementação inicial a classe fornece apenas uma

    estrutura institucional para futuras expansões.



    Futuramente poderá armazenar informações como:



    - fabricante;

    - família;

    - modelo;

    - versão de firmware;

    - número de série;

    - endereço IP;

    - protocolo utilizado;

    - capacidades da console.

    """



    manufacturer: str = ""

    family: str = ""

    model: str = ""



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

            f"manufacturer='{self.manufacturer}', "

            f"family='{self.family}', "

            f"model='{self.model}')"

        )




