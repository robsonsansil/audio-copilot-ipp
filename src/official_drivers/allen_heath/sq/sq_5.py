"""

Audio Copilot



Official Driver Plugin

Allen & Heath



SQ-5 console.

"""



from dataclasses import dataclass, field



from src.official_drivers.allen_heath.common.sq_base import (

    SQBase,

)

from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)





@dataclass(slots=True)

class SQ5(SQBase):

    """

    Representa a console Allen & Heath SQ-5.



    Esta implementação inicial fornece apenas a

    identificação do equipamento. Futuramente concentrará

    todos os recursos específicos da SQ-5, incluindo

    mapeamento de canais, processamento, automação,

    descoberta, sincronização de estado e integração com

    o Console Driver Framework.

    """



    console: ConsoleInfo = field(

        default_factory=lambda: ConsoleInfo(

            manufacturer="Allen & Heath",

            family="SQ Series",

            model="SQ-5",

            protocol="SQ",

            firmware="1.0.0",

            description="Allen & Heath SQ-5",

        )

    )



    def input_channels(self) -> int:

        """

        Retorna a quantidade de canais de entrada.

        """



        return 48



    def output_channels(self) -> int:

        """

        Retorna a quantidade de canais de saída.

        """



        return 36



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




