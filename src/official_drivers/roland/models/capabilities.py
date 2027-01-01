"""

Audio Copilot



Official Driver Plugin

Roland



Capabilities model.

"""



from dataclasses import dataclass





@dataclass(slots=True)

class Capabilities:

    """

    Representa as capacidades suportadas por uma console Roland.



    Nesta implementação inicial a classe fornece apenas uma

    estrutura institucional para futuras expansões.



    Futuramente poderá armazenar informações como:



    - quantidade de canais;

    - quantidade de buses;

    - quantidade de matrizes;

    - quantidade de DCAs;

    - suporte a cenas;

    - suporte a gravação;

    - protocolos suportados;

    - recursos específicos do modelo.

    """



    supports_scenes: bool = False

    supports_dca: bool = False

    supports_usb_recording: bool = False

    supports_remote_control: bool = False



    def has_scenes(self) -> bool:

        """

        Indica suporte a gerenciamento de cenas.

        """



        return self.supports_scenes



    def has_dca(self) -> bool:

        """

        Indica suporte a DCAs.

        """



        return self.supports_dca



    def has_usb_recording(self) -> bool:

        """

        Indica suporte à gravação USB.

        """



        return self.supports_usb_recording



    def has_remote_control(self) -> bool:

        """

        Indica suporte ao controle remoto.

        """



        return self.supports_remote_control



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"supports_scenes={self.supports_scenes}, "

            f"supports_dca={self.supports_dca}, "

            f"supports_usb_recording={self.supports_usb_recording}, "

            f"supports_remote_control={self.supports_remote_control})"

        )




