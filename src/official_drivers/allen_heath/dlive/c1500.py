"""

Audio Copilot



Official Driver Plugin

Allen & Heath



dLive C1500 console.

"""



from dataclasses import dataclass, field



from src.official_drivers.allen_heath.common.dlive_base import (

    DLiveBase,

)

from src.official_drivers.allen_heath.models.console_info import (

    ConsoleInfo,

)





@dataclass(slots=True)

class C1500(DLiveBase):

    """

    Representa a superfície Allen & Heath dLive C1500.



    Esta implementação inicial fornece apenas a

    identificação do equipamento. Futuramente concentrará

    todos os recursos específicos da C1500, incluindo

    mapeamento de canais, processamento, automação,

    descoberta, sincronização de estado e integração com

    o Console Driver Framework.

    """



    console: ConsoleInfo = field(

        default_factory=lambda: ConsoleInfo(

            manufacturer="Allen & Heath",

            family="dLive Series",

            model="C1500",

            protocol="dLive",

            firmware="1.0.0",

            description="Allen & Heath dLive C1500",

        )

    )



    def input_channels(self) -> int:

        """

        Retorna a quantidade máxima de canais de entrada.

        """



        return 128



    def output_channels(self) -> int:

        """

        Retorna a quantidade máxima de canais de saída.

        """



        return 64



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




