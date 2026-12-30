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

    Nesta implementaÃ§Ã£o inicial a classe fornece apenas informaÃ§Ãµes
    institucionais do protocolo.

    Futuramente serÃ¡ responsÃ¡vel por:

    - serializaÃ§Ã£o de mensagens;
    - desserializaÃ§Ã£o de respostas;
    - gerenciamento de comandos;
    - validaÃ§Ã£o de pacotes;
    - versionamento do protocolo;
    - integraÃ§Ã£o com a camada de transporte.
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
        Retorna a versÃ£o do protocolo.
        """

        return self.version

    def is_supported(self) -> bool:
        """
        Indica que o protocolo Ã© suportado pelo plugin.
        """

        return True

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"manufacturer='{self.manufacturer}', "
            f"protocol='{self.name}', "
            f"version='{self.version}')"
        )


