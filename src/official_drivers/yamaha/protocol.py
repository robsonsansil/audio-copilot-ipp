"""
Audio Copilot

Official Driver Plugin
Yamaha

Console protocol.
"""

from dataclasses import dataclass

from src.official_drivers.yamaha.constants import (
    DEFAULT_PROTOCOL,
    MANUFACTURER,
)


@dataclass(slots=True, frozen=True)
class YamahaProtocol:
    """
    Representa o protocolo oficial utilizado pelas consoles Yamaha.

    Nesta implementação inicial a classe fornece apenas informações
    institucionais do protocolo.

    Futuramente será responsável por:

    - serialização de mensagens;
    - desserialização de respostas;
    - gerenciamento de comandos;
    - validação de pacotes;
    - versionamento do protocolo;
    - integração com a camada de transporte.
    """

    manufacturer: str = MANUFACTURER
    name: str = DEFAULT_PROTOCOL
    version: str = "1.0"

    def protocol_name(self) -> str:
        """
        Retorna o nome do protocolo.
        """

        return self.name

    def protocol_version(self) -> str:
        """
        Retorna a versão do protocolo.
        """

        return self.version

    def is_supported(self) -> bool:
        """
        Indica que o protocolo é suportado pelo plugin.
        """

        return True

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"manufacturer='{self.manufacturer}', "
            f"protocol='{self.name}', "
            f"version='{self.version}')"
        )



