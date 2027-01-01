"""

Audio Copilot



Official Driver Plugin

Solid State Logic



Capabilities model.

"""



from dataclasses import dataclass





@dataclass(slots=True)

class Capabilities:

    """

    Representa as capacidades suportadas por uma console

    Solid State Logic.



    Nesta implementação inicial a classe fornece apenas uma

    estrutura institucional para futuras expansões.



    Futuramente poderá armazenar informações como:



    - quantidade de canais;

    - quantidade de buses;

    - quantidade de matrizes;

    - quantidade de VCAs;

    - suporte a cenas;

    - suporte a gravação;

    - protocolos suportados;

    - recursos específicos do modelo.

    """



    supports_scenes: bool = False

    supports_vca: bool = False

    supports_recording: bool = False

    supports_remote_control: bool = False



    def has_scenes(self) -> bool:

        """

        Indica suporte ao gerenciamento de cenas.

        """



        return self.supports_scenes



    def has_vca(self) -> bool:

        """

        Indica suporte a VCAs.

        """



        return self.supports_vca



    def has_recording(self) -> bool:

        """

        Indica suporte à gravação.

        """



        return self.supports_recording



    def has_remote_control(self) -> bool:

        """

        Indica suporte ao controle remoto.

        """



        return self.supports_remote_control



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"supports_scenes={self.supports_scenes}, "

            f"supports_vca={self.supports_vca}, "

            f"supports_recording={self.supports_recording}, "

            f"supports_remote_control={self.supports_remote_control})"

        )




