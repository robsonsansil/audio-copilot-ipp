"""

Audio Copilot



Official Driver Plugin

Allen & Heath



Qu-16 console.

"""



from dataclasses import dataclass, field



from src.official_drivers.allen_heath.common.qu_base import (

    QuBase,

)

from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)





@dataclass(slots=True)

class Qu16(QuBase):

    """

    Representa a console Allen & Heath Qu-16.



    Esta implementação inicial fornece apenas a

    identificação do equipamento. Futuramente concentrará

    todos os recursos específicos da Qu-16, incluindo

    mapeamento de canais, processamento, automação,

    descoberta, sincronização de estado e integração com

    o Console Driver Framework.

    """



    console: ConsoleInfo = field(

        default_factory=lambda: ConsoleInfo(

            manufacturer="Allen & Heath",

            family="Qu Series",

            model="Qu-16",

            protocol="Qu",

            firmware="1.0.0",

            description="Allen & Heath Qu-16",

        )

    )



    def input_channels(self) -> int:

        """

        Retorna a quantidade de canais de entrada.

        """



        return 16



    def output_channels(self) -> int:

        """

        Retorna a quantidade de canais de saída.

        """



        return 12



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




