"""

Audio Copilot



Official Driver Plugin

Waves



Capabilities model.

"""



from dataclasses import dataclass





@dataclass(slots=True)

class Capabilities:

    """

    Representa as capacidades suportadas por uma console

    Waves.



    Nesta implementação inicial a classe fornece apenas uma

    estrutura institucional para futuras expansões.



    Futuramente poderá armazenar informações como:



    - quantidade de canais;

    - quantidade de buses;

    - quantidade de matrizes;

    - quantidade de grupos;

    - suporte a snapshots;

    - suporte a gravação;

    - protocolos suportados;

    - recursos específicos do modelo.

    """



    supports_snapshots: bool = False

    supports_groups: bool = False

    supports_recording: bool = False

    supports_remote_control: bool = False



    def has_snapshots(self) -> bool:

        """

        Indica suporte a snapshots.

        """



        return self.supports_snapshots



    def has_groups(self) -> bool:

        """

        Indica suporte a grupos.

        """



        return self.supports_groups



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

            f"supports_groups={self.supports_groups}, "

            f"supports_recording={self.supports_recording}, "

            f"supports_remote_control={self.supports_remote_control})"

        )




