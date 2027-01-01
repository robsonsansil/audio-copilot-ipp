"""

Audio Copilot



Official Driver Plugin

Solid State Logic



Connection information model.

"""



from dataclasses import dataclass





@dataclass(slots=True)

class ConnectionInfo:

    """

    Representa as informações de conexão de uma console

    Solid State Logic.



    Nesta implementação inicial a classe fornece apenas uma

    estrutura institucional para futuras expansões.



    Futuramente poderá armazenar informações como:



    - endereço IP;

    - porta de comunicação;

    - protocolo utilizado;

    - estado da conexão;

    - tempo de resposta;

    - versão do protocolo;

    - identificadores da sessão.

    """



    ip_address: str = ""

    port: int = 0

    protocol: str = ""



    def address(self) -> str:

        """

        Retorna o endereço IP.

        """



        return self.ip_address



    def connection_port(self) -> int:

        """

        Retorna a porta de comunicação.

        """



        return self.port



    def protocol_name(self) -> str:

        """

        Retorna o protocolo utilizado.

        """



        return self.protocol



    def __repr__(self) -> str:

        return (

            f"{self.__class__.__name__}("

            f"ip_address='{self.ip_address}', "

            f"port={self.port}, "

            f"protocol='{self.protocol}')"

        )




