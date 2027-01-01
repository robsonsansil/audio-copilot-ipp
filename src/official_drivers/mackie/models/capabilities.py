"""

Audio Copilot



Official Driver Plugin

Mackie



Capabilities model.

"""



from dataclasses import dataclass





@dataclass(slots=True)

class Capabilities:

    """

    Representa as capacidades suportadas por uma console

    Mackie.



    Nesta implementação inicial a classe fornece apenas uma

    estrutura institucional para futuras expansões.



    Futuramente poderá armazenar informações como:



    - quantidade de canais;

    - quantidade de buses;

    - quantidade de matrizes;

    - quantidade de DCAs;

    - suporte a snapshots;

    - suporte a gravação;

    - protocolos suportados;

    - recursos específicos do modelo.

    """



    supports_snapshots: bool = False

    supports_dca: bool = False

    supports_recording: bool = False

    supports_remote_control: bool = False



    def has_snapshots(self) -> bool:

        """

        Indica suporte a snapshots.

        """



        return self.supports_snapshots



    def has_dca(self) -> bool:

        """

        Indica suporte a DCAs.

        """



        return self.supports_dca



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

            f"supports_snapshots={self.supports_snapshots}, "

            f"supports_dca={self.supports_dca}, "

            f"supports_recording={self.supports_recording}, "

            f"supports_remote_control={self.supports_remote_control})"

        )




