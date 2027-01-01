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
    Responsável por identificar consoles Yamaha.

    Nesta implementação inicial, a identificação é baseada
    apenas nas informações já presentes em um
    DiscoveryResult.

    Futuramente este componente será responsável por:

    - identificar automaticamente o modelo;
    - validar assinatura do fabricante;
    - interpretar respostas do protocolo;
    - detectar família da console;
    - obter firmware;
    - integrar-se ao Device Discovery Engine.
    """

    def identify(self, result: DiscoveryResult) -> DiscoveryResult:
        """
        Retorna o resultado identificado.

        Nesta implementação inicial nenhuma modificação é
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



