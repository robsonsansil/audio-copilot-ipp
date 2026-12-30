"""
Audio Copilot

Official Driver Plugin
Yamaha

Device identifier.
"""

from dataclasses import dataclass

from src.official_drivers.yamaha.discovery.discovery_result import (
    DiscoveryResult,
)


@dataclass(slots=True, frozen=True)
class DeviceIdentifier:
    """
    ResponsÃ¡vel por identificar consoles Yamaha.

    Nesta implementaÃ§Ã£o inicial, a identificaÃ§Ã£o Ã© baseada
    apenas nas informaÃ§Ãµes jÃ¡ presentes em um
    DiscoveryResult.

    Futuramente este componente serÃ¡ responsÃ¡vel por:

    - identificar automaticamente o modelo;
    - validar assinatura do fabricante;
    - interpretar respostas do protocolo;
    - detectar famÃ­lia da console;
    - obter firmware;
    - integrar-se ao Device Discovery Engine.
    """

    def identify(self, result: DiscoveryResult) -> DiscoveryResult:
        """
        Retorna o resultado identificado.

        Nesta implementaÃ§Ã£o inicial nenhuma modificaÃ§Ã£o Ã©
        realizada.
        """

        return result

    def manufacturer(self, result: DiscoveryResult) -> str:
        """
        Retorna o fabricante identificado.
        """

        return result.manufacturer

    def model(self, result: DiscoveryResult) -> str:
        """
        Retorna o modelo identificado.
        """

        return result.model

    def is_identified(self, result: DiscoveryResult) -> bool:
        """
        Indica se o equipamento foi identificado.
        """

        return result.discovered

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}"
            "()"
        )


