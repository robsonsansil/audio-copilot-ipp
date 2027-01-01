"""

Audio Copilot



Official Driver Plugin

Allen & Heath



Avantis Solo console.

"""



from dataclasses import dataclass, field



from src.official_drivers.allen_heath.common.avantis_base import (

    AvantisBase,

)

from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)





@dataclass(slots=True)

class AvantisSolo(AvantisBase):

    """

    Representa a console Allen & Heath Avantis Solo.



    Esta implementação inicial fornece apenas a

    identificação do equipamento. Futuramente concentrará

    todos os recursos específicos da Avantis Solo,

    incluindo mapeamento de canais, processamento,

    automação, descoberta, sincronização de estado e

    integração com o Console Driver Framework.

    """



    console: ConsoleInfo = field(

        default_factory=lambda: ConsoleInfo(

            manufacturer="Allen & Heath",

            family="Avantis Series",

            model="Avantis Solo",

            protocol="Avantis",

            firmware="1.0.0",

            description="Allen & Heath Avantis Solo",

        )

    )



    def input_channels(self) -> int:

        """

        Retorna a quantidade de canais de entrada.

        """



        return 64



    def output_channels(self) -> int:

        """

        Retorna a quantidade de canais de saída.

        """



        return 42



    def supports_touchscreen(self) -> bool:

        """

        Indica suporte à tela touchscreen.

        """



        return True



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"model='{self.model}', "

            f"inputs={self.input_channels()}, "

            f"outputs={self.output_channels()})"

        )




