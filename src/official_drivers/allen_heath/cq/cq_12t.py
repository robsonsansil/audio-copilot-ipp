"""

Audio Copilot



Official Driver Plugin

Allen & Heath



CQ-12T console.

"""



from dataclasses import dataclass, field



from src.official_drivers.allen_heath.common.cq_base import (

    CQBase,

)

from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)





@dataclass(slots=True)

class CQ12T(CQBase):

    """

    Representa a console Allen & Heath CQ-12T.



    Esta implementação inicial fornece apenas a

    identificação do equipamento. Futuramente concentrará

    todos os recursos específicos da CQ-12T, incluindo

    mapeamento de canais, processamento, automação,

    descoberta, sincronização de estado e integração com

    o Console Driver Framework.

    """



    console: ConsoleInfo = field(

        default_factory=lambda: ConsoleInfo(

            manufacturer="Allen & Heath",

            family="CQ Series",

            model="CQ-12T",

            protocol="CQ",

            firmware="1.0.0",

            description="Allen & Heath CQ-12T",

        )

    )



    def input_channels(self) -> int:

        """

        Retorna a quantidade de canais de entrada.

        """



        return 12



    def output_channels(self) -> int:

        """

        Retorna a quantidade de canais de saída.

        """



        return 8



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




